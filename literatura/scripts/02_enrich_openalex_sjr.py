#!/usr/bin/env python3
"""
Paso 2 del pipeline Medallón (raw -> bronze):
Enriquece literatura/bronze/registros-deduplicados.csv consultando la API pública de OpenAlex
(por lotes de DOI y por título+año para los registros sin DOI) para completar:
  - DOI, venue oficial, ISSN, tipo de fuente (journal/repository/conference), tipo de documento
  - Estado Open Access (gold/green/hybrid/bronze/closed) y URL legal de PDF
  - Abstract reconstruido (especialmente para entradas BibTeX de NASA ADS)
  - Idioma y conteo de citas

Uso:
  python3 literatura/scripts/02_enrich_openalex_sjr.py
"""

from __future__ import annotations

import csv
import json
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_CSV = ROOT / "bronze" / "registros-deduplicados.csv"
OUTPUT_CSV = ROOT / "bronze" / "registros-enriquecidos.csv"
CACHE_PATH = Path("/tmp/tesis_openalex_cache.json")

USER_AGENT = "TesisUPAO-LiteraturePipeline/1.0 (mailto:tesis-upao@example.edu)"


def norm_title(text: str) -> str:
    if not text:
        return ""
    s = unicodedata.normalize("NFKD", text)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return s


def norm_doi(doi: str) -> str:
    if not doi:
        return ""
    d = doi.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.strip()


def reconstruct_abstract(inv_idx: dict | None) -> str:
    if not inv_idx or not isinstance(inv_idx, dict):
        return ""
    words = []
    for word, positions in inv_idx.items():
        for pos in positions:
            words.append((pos, word))
    words.sort(key=lambda x: x[0])
    return " ".join(w for _, w in words)


def http_get_json(url: str, retries: int = 3) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return None
        except Exception:
            if attempt < retries - 1:
                time.sleep(1.0 * (attempt + 1))
                continue
            raise
    return None


def extract_work_fields(work: dict) -> dict:
    doi = norm_doi(work.get("doi") or "")
    pl = work.get("primary_location") or {}
    src = pl.get("source") or {}
    best_oa = work.get("best_oa_location") or {}
    oa = work.get("open_access") or {}

    # Buscar PDF legal entre best_oa_location y todas las locations OA
    pdf_url = best_oa.get("pdf_url") or pl.get("pdf_url") or ""
    if not pdf_url:
        for loc in work.get("locations") or []:
            if loc.get("is_oa") and loc.get("pdf_url"):
                pdf_url = loc["pdf_url"]
                break

    # Si primary_location es un repositorio, verificar si alguna otra location es una revista publicada
    venue = src.get("display_name") or ""
    source_type = src.get("type") or ""
    issn_l = src.get("issn_l") or ""
    issns = src.get("issn") or []
    is_in_doaj = src.get("is_in_doaj") or False
    if source_type == "repository" or not venue:
        for loc in work.get("locations") or []:
            lsrc = loc.get("source") or {}
            if lsrc.get("type") in ("journal", "conference", "book series"):
                venue = lsrc.get("display_name") or venue
                source_type = lsrc.get("type") or source_type
                issn_l = lsrc.get("issn_l") or issn_l
                issns = lsrc.get("issn") or issns
                is_in_doaj = lsrc.get("is_in_doaj") or is_in_doaj
                break

    issn_joined = ";".join(dict.fromkeys([x for x in ([issn_l] + list(issns)) if x]))

    return {
        "oa_work_id": work.get("id") or "",
        "doi": doi,
        "title": work.get("display_name") or work.get("title") or "",
        "year": str(work.get("publication_year") or ""),
        "venue": venue,
        "source_type": source_type,
        "issn": issn_joined,
        "work_type": work.get("type") or "",
        "is_oa": bool(oa.get("is_oa")),
        "oa_status": oa.get("oa_status") or "",
        "pdf_url": pdf_url,
        "oa_url": oa.get("oa_url") or "",
        "language": work.get("language") or "",
        "cited_by_count": work.get("cited_by_count") or 0,
        "is_in_doaj": bool(is_in_doaj),
        "abstract": reconstruct_abstract(work.get("abstract_inverted_index")),
    }


def main() -> None:
    with open(INPUT_CSV, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    cache: dict[str, dict] = {}
    if CACHE_PATH.exists():
        cache = json.loads(CACHE_PATH.read_text(encoding="utf-8"))

    # 1. Batch lookup by DOI (up to 40 DOIs per API call)
    dois_needed = sorted(
        {
            norm_doi(r["doi"])
            for r in rows
            if norm_doi(r["doi"]) and f"doi:{norm_doi(r['doi'])}" not in cache
        }
    )
    print(f"DOIs to query in OpenAlex: {len(dois_needed)}")

    select_fields = (
        "id,doi,display_name,publication_year,type,language,cited_by_count,"
        "open_access,primary_location,best_oa_location,locations,abstract_inverted_index"
    )

    batch_size = 40
    for i in range(0, len(dois_needed), batch_size):
        batch = dois_needed[i : i + batch_size]
        doi_filter = "|".join(f"https://doi.org/{d}" for d in batch)
        params = urllib.parse.urlencode(
            {"filter": f"doi:{doi_filter}", "per-page": "100", "select": select_fields}
        )
        url = f"https://api.openalex.org/works?{params}"
        data = http_get_json(url)
        found_dois = set()
        if data and "results" in data:
            for w in data["results"]:
                info = extract_work_fields(w)
                if info["doi"]:
                    cache[f"doi:{info['doi']}"] = info
                    found_dois.add(info["doi"])
        for d in batch:
            if d not in found_dois:
                cache[f"doi:{d}"] = {}
        time.sleep(0.12)

    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")

    # 2. Title + year lookup for records without DOI or where DOI returned empty
    title_queries = []
    for r in rows:
        d = norm_doi(r["doi"])
        if d and cache.get(f"doi:{d}"):
            continue
        tkey = f"title:{norm_title(r['title'])}|{r['year']}"
        if tkey not in cache:
            title_queries.append((tkey, r["title"], r["year"]))

    print(f"Title queries to resolve in OpenAlex: {len(title_queries)}")
    for idx, (tkey, title, year) in enumerate(title_queries, 1):
        clean_q = re.sub(r"[^\w\s\-]", " ", title).strip()
        clean_q = re.sub(r"\s+", " ", clean_q)[:220]
        params_dict = {"search": clean_q, "per-page": "5", "select": select_fields}
        if year.isdigit():
            params_dict["filter"] = f"publication_year:{int(year)-1}-{int(year)+1}"
        url = f"https://api.openalex.org/works?{urllib.parse.urlencode(params_dict)}"
        data = http_get_json(url)
        best_match = {}
        target_nt = norm_title(title)
        if data and "results" in data:
            for w in data["results"]:
                cand_nt = norm_title(w.get("display_name") or "")
                if cand_nt == target_nt:
                    best_match = extract_work_fields(w)
                    break
                # Match por prefijo largo o alta similitud de tokens si hay diferencias menores de subtítulo
                t1 = set(target_nt.split())
                t2 = set(cand_nt.split())
                if t1 and t2:
                    jacc = len(t1 & t2) / len(t1 | t2)
                    if jacc >= 0.85:
                        best_match = extract_work_fields(w)
                        break
        cache[tkey] = best_match
        if idx % 25 == 0:
            CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
            print(f"  Resolved {idx}/{len(title_queries)} title queries...")
        time.sleep(0.11)

    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")

    # 3. Merge enriched fields back into rows
    out_fields = list(rows[0].keys()) + [
        "openalex_id",
        "oa_venue",
        "oa_source_type",
        "oa_issn",
        "oa_work_type",
        "oa_is_oa",
        "oa_status_api",
        "oa_pdf_url",
        "oa_language_api",
        "oa_matched_by",
    ]

    matched = 0
    abstracts_filled = 0
    venues_filled = 0
    dois_filled = 0

    enriched_rows = []
    for r in rows:
        d = norm_doi(r["doi"])
        info = {}
        matched_by = ""
        if d and cache.get(f"doi:{d}"):
            info = cache[f"doi:{d}"]
            matched_by = "doi"
        else:
            tkey = f"title:{norm_title(r['title'])}|{r['year']}"
            if cache.get(tkey):
                info = cache[tkey]
                matched_by = "title_year"

        row_out = dict(r)
        if info:
            matched += 1
            if not row_out["doi"] and info.get("doi"):
                row_out["doi"] = info["doi"]
                dois_filled += 1
            if not row_out["venue"] and info.get("venue"):
                row_out["venue"] = info["venue"]
                venues_filled += 1
            if not row_out["issn"] and info.get("issn"):
                row_out["issn"] = info["issn"]
            if not row_out["abstract"] and info.get("abstract"):
                row_out["abstract"] = info["abstract"]
                abstracts_filled += 1
            if not row_out["language"] and info.get("language"):
                row_out["language"] = info["language"]
            if not row_out["citation_count"] and info.get("cited_by_count"):
                row_out["citation_count"] = str(info["cited_by_count"])

        row_out["openalex_id"] = info.get("oa_work_id", "")
        row_out["oa_venue"] = info.get("venue", "")
        row_out["oa_source_type"] = info.get("source_type", "")
        row_out["oa_issn"] = info.get("issn", "")
        row_out["oa_work_type"] = info.get("work_type", "")
        row_out["oa_is_oa"] = str(info.get("is_oa", "")) if info else ""
        row_out["oa_status_api"] = info.get("oa_status", "")
        row_out["oa_pdf_url"] = info.get("pdf_url", "")
        row_out["oa_language_api"] = info.get("language", "")
        row_out["oa_matched_by"] = matched_by
        enriched_rows.append(row_out)

    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out_fields)
        w.writeheader()
        w.writerows(enriched_rows)

    print(f"\nENRICHMENT SUMMARY (N={len(rows)}):")
    print(f"  Matched in OpenAlex API: {matched}/{len(rows)}")
    print(f"  DOIs filled:             +{dois_filled}")
    print(f"  Venues filled:           +{venues_filled}")
    print(f"  Abstracts filled:        +{abstracts_filled}")
    print(f"  Output written to:       {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
