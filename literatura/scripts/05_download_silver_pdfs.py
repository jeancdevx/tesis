#!/usr/bin/env python3
"""
Paso 5 del pipeline Medallón (silver -> staging para revisión de texto completo -> gold):
Descarga de forma legal, cortés y verificada los PDFs Open Access de los 123 candidatos de
literatura/silver/registros-silver.csv hacia la carpeta temporal:
  literatura/silver/_pdfs_staging/<record_id>.pdf

Política estricta:
- SOLO fuentes legales Open Access (arXiv Green OA, OpenAlex OA locations, Unpaywall/Crossref OA,
  PDFs directos OA de editoriales como A&A, JOSS, OpenReview, repositorios institucionales, etc.).
- NUNCA intenta evadir CAPTCHAs, Cloudflare ni muros de pago: si un host devuelve 403/HTML,
  pasa inmediatamente a la siguiente fuente OA legal (p. ej. arXiv/repositorio) o registra el fallo.
- Verifica firma mágica '%PDF-' + tamaño mínimo + `pdfinfo` válido antes de aceptar cada archivo.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SILVER_CSV = ROOT / "silver" / "registros-silver.csv"
ENRICHED_CSV = ROOT / "bronze" / "registros-enriquecidos.csv"
STAGING_DIR = ROOT / "silver" / "_pdfs_staging"
MANIFEST_CSV = STAGING_DIR / "download_manifest.csv"
OA_CACHE = Path("/tmp/tesis_openalex_cache.json")

USER_AGENT = "TesisUPAO-AcademicDownloader/1.0 (mailto:tesis-upao@example.edu)"


def norm_title(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def norm_doi(d: str) -> str:
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (d or "").strip().lower()).strip()


def validate_pdf(path: Path) -> tuple[bool, int, str]:
    if not path.exists() or path.stat().st_size < 15_000:
        return False, 0, "file_too_small"
    head = path.read_bytes()[:1024]
    if b"%PDF-" not in head:
        return False, 0, "not_pdf_magic"
    try:
        res = subprocess.run(
            ["pdfinfo", str(path)], capture_output=True, text=True, timeout=15
        )
        if res.returncode != 0:
            return False, 0, "pdfinfo_error"
        m = re.search(r"Pages:\s+(\d+)", res.stdout)
        pages = int(m.group(1)) if m else 0
        if pages < 1:
            return False, 0, "zero_pages"
        return True, pages, "ok"
    except Exception as e:
        return False, 0, f"pdfinfo_exc:{e}"


def download_url(url: str, dest: Path, timeout: int = 60) -> tuple[bool, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/pdf,application/octet-stream;q=0.9,*/*;q=0.8",
        },
    )
    tmp = dest.with_suffix(".part")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            first = resp.read(2048)
            if b"%PDF-" not in first[:1024]:
                return False, f"non_pdf_response({ctype[:40]})"
            total = len(first)
            max_bytes = 120 * 1024 * 1024  # máx 120 MB (papers astro con imágenes HD)
            with open(tmp, "wb") as out:
                out.write(first)
                while True:
                    chunk = resp.read(256 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        return False, "exceeded_120mb"
                    out.write(chunk)
            tmp.replace(dest)
            return True, "downloaded"
    except urllib.error.HTTPError as e:
        return False, f"http_{e.code}"
    except Exception as e:
        return False, f"err_{type(e).__name__}"
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except Exception:
                pass


def lookup_s2_oa_pdf(doi: str) -> str:
    """Consulta la API pública de Semantic Scholar por DOI para obtener openAccessPdf legal."""
    if not doi:
        return ""
    url = f"https://api.semanticscholar.org/graph/v1/paper/DOI:{urllib.parse.quote(doi)}?fields=openAccessPdf,externalIds"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        ext = data.get("externalIds") or {}
        if ext.get("ArXiv"):
            return f"https://arxiv.org/pdf/{ext['ArXiv']}.pdf"
        oa = data.get("openAccessPdf") or {}
        if oa.get("url"):
            return oa["url"]
    except Exception:
        pass
    return ""


def derive_known_oa_urls(doi: str, url_landing: str = "") -> list[str]:
    """Deriva URLs OA estándar de editoriales/archivos públicos (IOP OA, ADS scans clásicos, arXiv)."""
    out = []
    d = norm_doi(doi)
    # Clásicos MNRAS pre-1996 alojados en NASA ADS Article Service (dominio público)
    if d == "10.1093/mnras/259.1.8p":
        out.append("https://articles.adsabs.harvard.edu/pdf/1992MNRAS.259P...8S")
    elif d == "10.1093/mnras/264.4.832":
        out.append("https://articles.adsabs.harvard.edu/pdf/1993MNRAS.264..832D")
    # IOP Gold OA (ApJ/ApJS/AJ/PASP)
    if d.startswith("10.3847/"):
        out.append(f"https://iopscience.iop.org/article/{d}/pdf")
    return out


def lookup_arxiv_by_title(title: str) -> str:
    """Consulta la API pública de arXiv para localizar versión Green OA de un artículo arbitrado."""
    nt = norm_title(title)
    words = [w for w in nt.split() if len(w) > 2][:10]
    if not words:
        return ""
    q = " AND ".join(f'ti:"{w}"' for w in words[:6])
    url = f"http://export.arxiv.org/api/query?{urllib.parse.urlencode({'search_query': q, 'max_results': '5'})}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        t1 = set(nt.split())
        for entry in root.findall("a:entry", ns):
            etitle = entry.findtext("a:title", "", ns)
            eid = entry.findtext("a:id", "", ns)
            nt2 = norm_title(etitle)
            t2 = set(nt2.split())
            if nt2 == nt or (t1 and t2 and len(t1 & t2) / len(t1 | t2) >= 0.80):
                m = re.search(r"arxiv\.org/abs/([^\s]+)", eid)
                if m:
                    arx_id = re.sub(r"v\d+$", "", m.group(1))
                    return f"https://arxiv.org/pdf/{arx_id}.pdf"
    except Exception:
        pass
    return ""


def lookup_openalex_locations(doi: str) -> list[str]:
    """Consulta OpenAlex por DOI para recolectar TODAS las URLs OA legales (repositorios, PMC, arXiv, editorial)."""
    if not doi:
        return []
    url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}?select=locations,best_oa_location,open_access"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    urls: list[str] = []
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for loc in [data.get("best_oa_location")] + (data.get("locations") or []):
            if not loc:
                continue
            pu = loc.get("pdf_url") or ""
            lu = loc.get("landing_page_url") or ""
            if pu:
                urls.append(pu)
            # Convertir landing page de arXiv a PDF directo
            m = re.search(r"arxiv\.org/abs/([^\s/?#]+)", lu)
            if m:
                urls.append(f"https://arxiv.org/pdf/{m.group(1)}.pdf")
    except Exception:
        pass
    return list(dict.fromkeys(urls))


def prioritize_urls(urls: list[str]) -> list[str]:
    """Ordena URLs priorizando repositorios abiertos estables (arXiv, PMC, A&A, JOSS, OpenReview, institucionales)."""
    def score(u: str) -> int:
        ul = u.lower()
        if "arxiv.org/pdf/" in ul:
            return 0
        if "pmc.ncbi.nlm.nih.gov" in ul or "europepmc.org" in ul:
            return 1
        if any(h in ul for h in ("aanda.org", "joss.theoj.org", "openreview.net", "ora.ox.ac.uk", "helda.helsinki.fi", "utupub.fi", "research.aalto.fi", "journals.vu.lt", "zenodo.org", "frontiersin.org")):
            return 2
        if "mdpi.com" in ul:
            return 3
        if "iopscience.iop.org" in ul or "academic.oup.com" in ul or "cambridge.org" in ul:
            return 4
        return 5

    clean = []
    for u in urls:
        u = (u or "").strip()
        if not u:
            continue
        # Normalizar arXiv abs -> pdf
        m = re.search(r"https?://arxiv\.org/abs/([^\s/?#]+)", u)
        if m:
            u = f"https://arxiv.org/pdf/{m.group(1)}.pdf"
        if u not in clean:
            clean.append(u)
    clean.sort(key=score)
    return clean


def main() -> None:
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    with open(SILVER_CSV, encoding="utf-8") as f:
        silver_rows = list(csv.DictReader(f))
    with open(ENRICHED_CSV, encoding="utf-8") as f:
        enriched_by_id = {r["record_id"]: r for r in csv.DictReader(f)}

    manifest_rows = []
    ok_count = 0
    fail_count = 0

    for idx, r in enumerate(silver_rows, 1):
        rid = r["record_id"]
        dest = STAGING_DIR / f"{rid}.pdf"

        # Si ya existe y es válido (re-ejecución idempotente)
        if dest.exists():
            valid, pages, vmsg = validate_pdf(dest)
            if valid:
                ok_count += 1
                manifest_rows.append(
                    {
                        "record_id": rid,
                        "priority": r["priority"],
                        "cohort": r["cohort"],
                        "year": r["year"],
                        "doi": r["doi"],
                        "status": "OK_CACHED",
                        "pages": str(pages),
                        "size_kb": str(dest.stat().st_size // 1024),
                        "source_url": r["pdf_url"],
                        "local_path": str(dest.relative_to(ROOT)),
                        "attempts": "cached",
                    }
                )
                continue
            else:
                dest.unlink(missing_ok=True)

        enr = enriched_by_id.get(rid, {})
        candidates: list[str] = []
        if enr.get("arxiv_id"):
            candidates.append(f"https://arxiv.org/pdf/{enr['arxiv_id']}.pdf")
        if r.get("pdf_url"):
            candidates.append(r["pdf_url"])
        if enr.get("oa_pdf_url"):
            candidates.append(enr["oa_pdf_url"])
        if enr.get("pdf_url_raw"):
            candidates.append(enr["pdf_url_raw"])
        candidates.extend(derive_known_oa_urls(r.get("doi", ""), enr.get("url_landing", "")))

        candidates = prioritize_urls(candidates)
        attempts_log = []
        downloaded_from = ""

        # Fase 1: intentar candidatos ya conocidos
        for u in candidates:
            ok, msg = download_url(u, dest)
            attempts_log.append(f"{urllib.parse.urlparse(u).netloc}:{msg}")
            if ok:
                valid, pages, vmsg = validate_pdf(dest)
                if valid:
                    downloaded_from = u
                    break
                dest.unlink(missing_ok=True)
                attempts_log.append(f"val:{vmsg}")
            time.sleep(0.15)

        # Fase 2: si falló, buscar ubicaciones OA adicionales en OpenAlex (p.ej. arXiv/repositorios)
        if not downloaded_from and r.get("doi"):
            extra = [u for u in prioritize_urls(lookup_openalex_locations(norm_doi(r["doi"]))) if u not in candidates]
            for u in extra:
                ok, msg = download_url(u, dest)
                attempts_log.append(f"oa_loc:{urllib.parse.urlparse(u).netloc}:{msg}")
                if ok:
                    valid, pages, vmsg = validate_pdf(dest)
                    if valid:
                        downloaded_from = u
                        break
                    dest.unlink(missing_ok=True)
                    attempts_log.append(f"val:{vmsg}")
                time.sleep(0.15)

        # Fase 3: si aún falló, consultar Semantic Scholar (openAccessPdf / ArXiv ID) y arXiv API
        if not downloaded_from and r.get("doi"):
            s2_u = lookup_s2_oa_pdf(norm_doi(r["doi"]))
            if s2_u and s2_u not in candidates:
                ok, msg = download_url(s2_u, dest)
                attempts_log.append(f"s2:{urllib.parse.urlparse(s2_u).netloc}:{msg}")
                if ok:
                    valid, pages, vmsg = validate_pdf(dest)
                    if valid:
                        downloaded_from = s2_u
                    else:
                        dest.unlink(missing_ok=True)
                        attempts_log.append(f"val:{vmsg}")
                time.sleep(0.5)

        if not downloaded_from:
            arx_u = lookup_arxiv_by_title(r["title"])
            if arx_u and arx_u not in candidates:
                ok, msg = download_url(arx_u, dest)
                attempts_log.append(f"arxiv_search:{msg}")
                if ok:
                    valid, pages, vmsg = validate_pdf(dest)
                    if valid:
                        downloaded_from = arx_u
                    else:
                        dest.unlink(missing_ok=True)
                        attempts_log.append(f"val:{vmsg}")
                time.sleep(0.4)

        if downloaded_from:
            valid, pages, _ = validate_pdf(dest)
            ok_count += 1
            manifest_rows.append(
                {
                    "record_id": rid,
                    "priority": r["priority"],
                    "cohort": r["cohort"],
                    "year": r["year"],
                    "doi": r["doi"],
                    "status": "OK",
                    "pages": str(pages),
                    "size_kb": str(dest.stat().st_size // 1024),
                    "source_url": downloaded_from,
                    "local_path": str(dest.relative_to(ROOT)),
                    "attempts": " | ".join(attempts_log),
                }
            )
        else:
            fail_count += 1
            manifest_rows.append(
                {
                    "record_id": rid,
                    "priority": r["priority"],
                    "cohort": r["cohort"],
                    "year": r["year"],
                    "doi": r["doi"],
                    "status": "FAILED",
                    "pages": "0",
                    "size_kb": "0",
                    "source_url": "",
                    "local_path": "",
                    "attempts": " | ".join(attempts_log) if attempts_log else "no_urls",
                }
            )

        if idx % 15 == 0 or idx == len(silver_rows):
            print(f"Progress: {idx}/{len(silver_rows)} | OK={ok_count} | FAILED={fail_count}", flush=True)

    fields = [
        "record_id",
        "priority",
        "cohort",
        "year",
        "doi",
        "status",
        "pages",
        "size_kb",
        "source_url",
        "local_path",
        "attempts",
    ]
    with open(MANIFEST_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(manifest_rows)

    print(f"\nDOWNLOAD COMPLETE: OK={ok_count}/{len(silver_rows)}, FAILED={fail_count}")
    print(f"Manifest written to: {MANIFEST_CSV}")


if __name__ == "__main__":
    main()
