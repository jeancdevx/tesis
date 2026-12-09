#!/usr/bin/env python3
"""
01_parse_and_dedup.py — Capa RAW -> BRONZE (Ingesta, Normalizacion y Deduplicacion)

Lee los 19 archivos crudos en literatura/raw/ (sin modificarlos nunca), parsea
OpenAlex CSV, Web of Science RIS, NASA ADS BibTeX, IEEE Xplore CSV y ScienceDirect
BibTeX usando exclusivamente la biblioteca estandar de Python 3, deduplica por
DOI normalizado y fallback por titulo normalizado (+ tolerancia de <=1 ano), y
genera:
  - literatura/bronze/registros-deduplicados.csv
  - literatura/bronze/duplicados-eliminados.csv
"""

from __future__ import annotations

import csv
import html
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Rutas del proyecto
# ---------------------------------------------------------------------------
REPO_ROOT = Path(__file__).resolve().parents[2]
LIT_ROOT = REPO_ROOT / "literatura"
RAW_ROOT = LIT_ROOT / "raw"
BRONZE_ROOT = LIT_ROOT / "bronze"

OUT_DEDUP = BRONZE_ROOT / "registros-deduplicados.csv"
OUT_DUPES = BRONZE_ROOT / "duplicados-eliminados.csv"

EXPECTED_RAW_FILES = 19
EXPECTED_RAW_RECORDS = 775


# ---------------------------------------------------------------------------
# Macros de revistas astronomicas (NASA ADS / AASTeX)
# ---------------------------------------------------------------------------
ADS_JOURNAL_MACROS: Dict[str, str] = {
    r"\mnras": "Monthly Notices of the Royal Astronomical Society",
    r"\apj": "The Astrophysical Journal",
    r"\apjs": "The Astrophysical Journal Supplement Series",
    r"\apjl": "The Astrophysical Journal Letters",
    r"\aap": "Astronomy & Astrophysics",
    r"\aaps": "Astronomy & Astrophysics Supplement Series",
    r"\aapr": "The Astronomy and Astrophysics Review",
    r"\aj": "The Astronomical Journal",
    r"\pasp": "Publications of the Astronomical Society of the Pacific",
    r"\pasj": "Publications of the Astronomical Society of Japan",
    r"\pasa": "Publications of the Astronomical Society of Australia",
    r"\nat": "Nature",
    r"\araa": "Annual Review of Astronomy and Astrophysics",
    r"\joss": "The Journal of Open Source Software",
    r"\ssr": "Space Science Reviews",
    r"\procspie": "Proceedings of the SPIE",
    r"\icarus": "Icarus",
    r"\prd": "Physical Review D",
    r"\prl": "Physical Review Letters",
    r"\baas": "Bulletin of the American Astronomical Society",
    r"\jcap": "Journal of Cosmology and Astroparticle Physics",
    r"\apss": "Astrophysics and Space Science",
    r"\memras": "Memoirs of the Royal Astronomical Society",
    r"\skytel": "Sky & Telescope",
    r"\science": "Science",
    r"\physrep": "Physics Reports",
    r"\ao": "Applied Optics",
    r"\grl": "Geophysical Research Letters",
    r"\jgr": "Journal of Geophysical Research",
    r"\planss": "Planetary and Space Science",
    r"\rmxaa": "Revista Mexicana de Astronomia y Astrofisica",
    r"\na": "New Astronomy",
    r"\nar": "New Astronomy Reviews",
    r"\caa": "Chinese Astronomy and Astrophysics",
    r"\cjaa": "Chinese Journal of Astronomy and Astrophysics",
    r"\actaa": "Acta Astronomica",
    r"\an": "Astronomische Nachrichten",
    r"\zap": "Zeitschrift fur Astrophysik",
    r"\sovast": "Soviet Astronomy",
    r"\azh": "Astronomicheskii Zhurnal",
}

# Mapa canonico para unificar variantes de mayusculas/puntuacion entre WoS, ADS, IEEE y SD
CANONICAL_VENUES: Dict[str, str] = {
    "MONTHLY NOTICES OF THE ROYAL ASTRONOMICAL SOCIETY": "Monthly Notices of the Royal Astronomical Society",
    "ASTRONOMY & ASTROPHYSICS": "Astronomy & Astrophysics",
    "ASTRONOMY AND ASTROPHYSICS": "Astronomy & Astrophysics",
    "ASTRONOMY & ASTROPHYSICS SUPPLEMENT SERIES": "Astronomy & Astrophysics Supplement Series",
    "ASTROPHYSICAL JOURNAL": "The Astrophysical Journal",
    "THE ASTROPHYSICAL JOURNAL": "The Astrophysical Journal",
    "ASTROPHYSICAL JOURNAL SUPPLEMENT SERIES": "The Astrophysical Journal Supplement Series",
    "THE ASTROPHYSICAL JOURNAL SUPPLEMENT SERIES": "The Astrophysical Journal Supplement Series",
    "ASTROPHYSICAL JOURNAL LETTERS": "The Astrophysical Journal Letters",
    "THE ASTROPHYSICAL JOURNAL LETTERS": "The Astrophysical Journal Letters",
    "ASTRONOMICAL JOURNAL": "The Astronomical Journal",
    "THE ASTRONOMICAL JOURNAL": "The Astronomical Journal",
    "ASTRONOMY AND COMPUTING": "Astronomy and Computing",
    "RESEARCH IN ASTRONOMY AND ASTROPHYSICS": "Research in Astronomy and Astrophysics",
    "PUBLICATIONS OF THE ASTRONOMICAL SOCIETY OF THE PACIFIC": "Publications of the Astronomical Society of the Pacific",
    "PUBLICATIONS OF THE ASTRONOMICAL SOCIETY OF JAPAN": "Publications of the Astronomical Society of Japan",
    "PUBLICATIONS OF THE ASTRONOMICAL SOCIETY OF AUSTRALIA": "Publications of the Astronomical Society of Australia",
    "MACHINE LEARNING-SCIENCE AND TECHNOLOGY": "Machine Learning: Science and Technology",
    "MACHINE LEARNING: SCIENCE AND TECHNOLOGY": "Machine Learning: Science and Technology",
    "PHYSICS OF THE DARK UNIVERSE": "Physics of the Dark Universe",
    "RAS TECHNIQUES AND INSTRUMENTS": "RAS Techniques and Instruments",
    "IEEE ACCESS": "IEEE Access",
    "JOURNAL OF COSMOLOGY AND ASTROPARTICLE PHYSICS": "Journal of Cosmology and Astroparticle Physics",
    "ASTROPHYSICS AND SPACE SCIENCE": "Astrophysics and Space Science",
    "EARTH SCIENCE INFORMATICS": "Earth Science Informatics",
    "EXPERIMENTAL ASTRONOMY": "Experimental Astronomy",
    "UNIVERSE": "Universe",
    "ALGORITHMS": "Algorithms",
    "NATURE": "Nature",
    "NATURE ASTRONOMY": "Nature Astronomy",
    "PHYSICAL REVIEW D": "Physical Review D",
    "FRONTIERS IN ASTRONOMY AND SPACE SCIENCES": "Frontiers in Astronomy and Space Sciences",
    "THE JOURNAL OF OPEN SOURCE SOFTWARE": "The Journal of Open Source Software",
    "JOURNAL OF OPEN SOURCE SOFTWARE": "The Journal of Open Source Software",
    "EGYPTIAN JOURNAL OF REMOTE SENSING AND SPACE SCIENCES": "The Egyptian Journal of Remote Sensing and Space Sciences",
    "THE EGYPTIAN JOURNAL OF REMOTE SENSING AND SPACE SCIENCES": "The Egyptian Journal of Remote Sensing and Space Sciences",
    "SPACE SCIENCE AND TECHNOLOGY-KOSMICNA NAUKA I TEHNOLOGIA": "Space Science and Technology (Kosmichna Nauka i Tekhnologiya)",
    "SPACE SCIENCE AND TECHNOLOGY": "Space Science and Technology (Kosmichna Nauka i Tekhnologiya)",
    "KOSMICHNA NAUKA I TEKHNOLOGIYA": "Space Science and Technology (Kosmichna Nauka i Tekhnologiya)",
    "NONLINEAR ANALYSIS-MODELLING AND CONTROL": "Nonlinear Analysis: Modelling and Control",
    "INTERNATIONAL JOURNAL OF SYSTEMATIC BACTERIOLOGY": "International Journal of Systematic Bacteriology",
    "INTERNATIONAL JOURNAL OF SYSTEMATIC AND EVOLUTIONARY MICROBIOLOGY": "International Journal of Systematic and Evolutionary Microbiology",
    "FEMS MICROBIOLOGY LETTERS": "FEMS Microbiology Letters",
    "BALTIC JOURNAL OF MODERN COMPUTING": "Baltic Journal of Modern Computing",
    "MEMOIRS OF THE ROYAL ASTRONOMICAL SOCIETY": "Memoirs of the Royal Astronomical Society",
    "SKY & TELESCOPE": "Sky & Telescope",
    "PROCEEDINGS OF THE NATIONAL ACADEMY OF SCIENCE": "Proceedings of the National Academy of Sciences",
    "PROCEEDINGS OF THE NATIONAL ACADEMY OF SCIENCES": "Proceedings of the National Academy of Sciences",
    "TURKISH JOURNAL OF ASTRONOMY AND ASTROPHYSICS": "Turkish Journal of Astronomy and Astrophysics",
    "JOURNAL OF MARINE SCIENCE AND ENGINEERING": "Journal of Marine Science and Engineering",
    "SCIENTIFIC REPORTS": "Scientific Reports",
    "PROCEDIA COMPUTER SCIENCE": "Procedia Computer Science",
    "COMPUTERS, MATERIALS AND CONTINUA": "Computers, Materials and Continua",
    "BIOMEDICAL SIGNAL PROCESSING AND CONTROL": "Biomedical Signal Processing and Control",
    "FUEL PROCESSING TECHNOLOGY": "Fuel Processing Technology",
    "JOURNAL OF PATHOLOGY INFORMATICS": "Journal of Pathology Informatics",
    "URSI RADIO SCIENCE LETTERS": "URSI Radio Science Letters",
    "ROYAL SOCIETY OPEN SCIENCE": "Royal Society Open Science",
    "DISCOVER GEOSCIENCE": "Discover Geoscience",
    "ACTA ASTRONOMICA SINICA": "Acta Astronomica Sinica",
    "AEROSOL SCIENCE TECHNOLOGY": "Aerosol Science and Technology",
    "HANDBUCH DER PHYSIK": "Handbuch der Physik",
    "VISTAS IN ASTRONOMY": "Vistas in Astronomy",
    "GALAXIES": "Galaxies",
    "LIFE": "Life",
    "ARCHAEOMETRY": "Archaeometry",
    "JOURNAL OF MORPHOLOGY": "Journal of Morphology",
}

MINOR_WORDS = {
    "a", "an", "and", "as", "at", "by", "for", "from", "in", "into",
    "of", "on", "or", "the", "to", "with", "&",
}
ACRONYMS = {"IEEE", "RAS", "FEMS", "URSI", "SPIE", "IAU", "OUP", "ACM", "SIAM"}


# ---------------------------------------------------------------------------
# Limpieza de LaTeX y normalizacion de texto
# ---------------------------------------------------------------------------
LATEX_COMBINING_ACCENTS: Dict[str, str] = {
    "'": "\u0301",   # acute
    "`": "\u0300",   # grave
    '"': "\u0308",   # diaeresis/umlaut
    "~": "\u0303",   # tilde
    "^": "\u0302",   # circumflex
    "=": "\u0304",   # macron
    ".": "\u0307",   # dot above
    "v": "\u030c",   # caron
    "c": "\u0327",   # cedilla
    "u": "\u0306",   # breve
    "r": "\u030a",   # ring above
    "H": "\u030b",   # double acute
    "k": "\u0328",   # ogonek
    "d": "\u0323",   # dot below
}


def _apply_accent(accent_cmd: str, base_char: str) -> str:
    comb = LATEX_COMBINING_ACCENTS.get(accent_cmd)
    if not comb:
        return base_char
    if base_char in ("\\i", "ı"):
        base_char = "i"
    elif base_char == "\\j":
        base_char = "j"
    return unicodedata.normalize("NFC", base_char + comb)


def decode_latex(text: str) -> str:
    """Decodifica comandos LaTeX comunes de NASA ADS y BibTeX a Unicode limpio."""
    if not text:
        return ""

    s = text

    # Espacios no divisibles de BibTeX (~) antes de generar '~' desde \sim o \textasciitilde
    s = re.sub(r"(?<!\\)~", " ", s)

    # Secuencias especiales encontradas en ADS
    s = re.sub(r"\\raisebox\{[^}]*\}\s*\\textasciitilde", "~", s)
    s = re.sub(r"\{\\ensuremath\{\\sim\}\}|\\ensuremath\{\\sim\}|\\sim\b", "~", s)
    s = re.sub(r"\{\\ensuremath\{\\sigma\}\}|\\ensuremath\{\\sigma\}|\\sigma\b", "σ", s)
    s = re.sub(r"\\ensuremath\{([^{}]+)\}", r"\1", s)
    s = s.replace(r"\textasciitilde", "~")
    s = s.replace(r"\textemdash", "—")
    s = s.replace(r"\textendash", "–")
    s = s.replace(r"\textthreequarters", "¾")

    # \textcommabelow s / \textcommabelow{s}
    s = re.sub(
        r"\\textcommabelow(?:\{([A-Za-z])\}|\s+([A-Za-z]))",
        lambda m: unicodedata.normalize("NFC", (m.group(1) or m.group(2)) + "\u0326"),
        s,
    )

    # Acentos sobre \i y \j (ej. {\'\i}, \'{\i}, \'\i) antes de reemplazar \i suelto
    s = re.sub(
        r"\\(['`\"~^=.])(?:\{(\\[ij])\}|\s*(\\[ij]))",
        lambda m: _apply_accent(m.group(1), m.group(2) or m.group(3)),
        s,
    )

    # Acentos simbolicos: \'a, \'{a}, {\'a}, {\'{a}}, \"u, \~n, \^e, etc.
    s = re.sub(
        r"\\(['`\"~^=.])(?:\{([A-Za-z])\}|([A-Za-z]))",
        lambda m: _apply_accent(m.group(1), m.group(2) or m.group(3)),
        s,
    )

    # Acentos alfabeticos: \v{S}, \c{C}, \u{g}, \r{a}, \v S, \c c, etc.
    s = re.sub(
        r"\\([vcurHkd])(?:\{([A-Za-z])\}|\s+([A-Za-z]))",
        lambda m: _apply_accent(m.group(1), m.group(2) or m.group(3)),
        s,
    )

    # Letras especiales LaTeX
    special_letters = [
        (r"\\aa\b", "å"),
        (r"\\AA\b", "Å"),
        (r"\\ae\b", "æ"),
        (r"\\AE\b", "Æ"),
        (r"\\oe\b", "œ"),
        (r"\\OE\b", "Œ"),
        (r"\\ss\b", "ß"),
        (r"\\l\b", "ł"),
        (r"\\L\b", "Ł"),
        (r"\\o\b", "ø"),
        (r"\\O\b", "Ø"),
        (r"\\i\b", "ı"),
    ]
    for pat, repl in special_letters:
        s = re.sub(pat, repl, s)

    # Caracteres escapados
    for esc, ch in ((r"\&", "&"), (r"\%", "%"), (r"\_", "_"), (r"\$", "$"), (r"\#", "#")):
        s = s.replace(esc, ch)

    # Limpiar entidades HTML y etiquetas de formato XML/HTML (ej. &lt;, <monospace>)
    s = html.unescape(s)
    s = re.sub(r"</?(?:monospace|i|b|em|strong|sup|sub|italic|bold|sc|tt)\b[^>]*>", "", s, flags=re.I)

    # Modo matematico simple en titulos ADS (ej. deg$^2$ -> deg²)
    s = s.replace("$^2$", "²").replace("$^3$", "³").replace("$^{-1}$", "⁻¹")
    s = re.sub(r"\$([^$]+)\$", r"\1", s)

    # Guiones LaTeX
    s = s.replace("---", "—")
    s = s.replace("--", "-")

    # Eliminar llaves de agrupacion BibTeX
    s = s.replace("{", "").replace("}", "")

    # Colapsar espacios y saltos de linea
    s = re.sub(r"\s+", " ", s).strip()
    return s


def clean_whitespace(text: str) -> str:
    if not text:
        return ""
    s = html.unescape(text)
    s = re.sub(r"</?(?:monospace|i|b|em|strong|sup|sub|italic|bold|sc|tt)\b[^>]*>", "", s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip()


def normalize_doi(doi: str) -> str:
    if not doi:
        return ""
    s = clean_whitespace(doi).lower()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s)
    s = re.sub(r"^doi:\s*", "", s)
    s = s.strip().rstrip(".")
    return s


def normalize_title(title: str) -> str:
    if not title:
        return ""
    s = unicodedata.normalize("NFKD", title)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower()
    # Tratar puntuacion y simbolos como separadores de palabra
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def compact_title(title: str) -> str:
    """Clave alfanumerica sin espacios para capturar artefactos de HTML/math (ej. 'atz' vs 'at z')."""
    nt = normalize_title(title)
    return nt.replace(" ", "")


def normalize_year(raw_year: str) -> str:
    if not raw_year:
        return ""
    m = re.search(r"\b(1[89]\d{2}|20\d{2})\b", str(raw_year))
    return m.group(1) if m else ""


def smart_title_case(text: str) -> str:
    words = text.split()
    out: List[str] = []
    for idx, w in enumerate(words):
        upper_clean = re.sub(r"[^A-Z]", "", w.upper())
        if upper_clean in ACRONYMS:
            out.append(w.upper())
        elif idx > 0 and w.lower() in MINOR_WORDS:
            out.append(w.lower())
        else:
            out.append(w.capitalize())
    return " ".join(out)


def canonicalize_venue(raw_venue: str) -> str:
    if not raw_venue:
        return ""
    s = raw_venue.strip()

    # Expandir macro exacta de ADS (con o sin llaves)
    stripped_braces = s.strip("{}").strip()
    if stripped_braces in ADS_JOURNAL_MACROS:
        s = ADS_JOURNAL_MACROS[stripped_braces]
    else:
        # Por si hay macro embebida
        for macro, full_name in ADS_JOURNAL_MACROS.items():
            if re.search(re.escape(macro) + r"\b", s):
                s = re.sub(re.escape(macro) + r"\b", full_name, s)
        s = decode_latex(s)

    s = clean_whitespace(s)
    if not s:
        return ""

    key = s.upper()
    if key in CANONICAL_VENUES:
        return CANONICAL_VENUES[key]

    # Si viene completamente en MAYUSCULAS (estilo WoS), aplicar Title Case inteligente
    if s == s.upper() and any(ch.isalpha() for ch in s):
        return smart_title_case(s)

    return s


def parse_int_or_none(val: str) -> Optional[int]:
    if val is None:
        return None
    s = str(val).strip()
    if not s:
        return None
    m = re.search(r"\d+", s.replace(",", ""))
    return int(m.group(0)) if m else None


def normalize_issn_list(raw_issns: Sequence[str]) -> str:
    seen: List[str] = []
    for item in raw_issns:
        if not item:
            continue
        for token in re.split(r"[;,]\s*", item):
            tok = token.strip().upper()
            if tok and tok not in seen:
                seen.append(tok)
    return "; ".join(seen)


# ---------------------------------------------------------------------------
# Modelo de registro crudo y cluster deduplicado
# ---------------------------------------------------------------------------
@dataclass
class RawRecord:
    source_db: str
    query_id: str
    block: str
    raw_file: str
    doi: str = ""
    title: str = ""
    authors: str = ""
    year: str = ""
    venue: str = ""
    issn: str = ""
    document_type: str = ""
    wos_index: str = ""
    ads_refereed: bool = False
    oa_raw: str = ""
    arxiv_id: str = ""
    pdf_url_raw: str = ""
    citation_count: Optional[int] = None
    language: str = ""
    abstract: str = ""
    url_landing: str = ""

    @property
    def norm_title(self) -> str:
        return normalize_title(self.title)

    @property
    def compact_title(self) -> str:
        return compact_title(self.title)


# ---------------------------------------------------------------------------
# Parser 1: OpenAlex CSV
# ---------------------------------------------------------------------------
def parse_openalex_csv(path: Path, query_id: str, block: str, rel_file: str) -> List[RawRecord]:
    records: List[RawRecord] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            title = clean_whitespace(row.get("Title", ""))
            raw_authors = row.get("Author", "") or ""
            authors = "; ".join(
                clean_whitespace(a) for a in raw_authors.split("|") if clean_whitespace(a)
            )
            year = normalize_year(row.get("Year", ""))
            cites = parse_int_or_none(row.get("Citation count", ""))
            oa_val = clean_whitespace(row.get("Open access", ""))
            if oa_val.lower() == "open access":
                oa_raw = "Open Access"
            elif oa_val.lower() in ("not open access", "closed access"):
                oa_raw = "Closed Access"
            else:
                oa_raw = oa_val
            abstract = clean_whitespace(row.get("Abstract", ""))

            records.append(
                RawRecord(
                    source_db="openalex",
                    query_id=query_id,
                    block=block,
                    raw_file=rel_file,
                    title=title,
                    authors=authors,
                    year=year,
                    oa_raw=oa_raw,
                    citation_count=cites,
                    abstract=abstract,
                )
            )
    return records


# ---------------------------------------------------------------------------
# Parser 2: Web of Science RIS (multilinea)
# ---------------------------------------------------------------------------
RIS_TAG_RE = re.compile(r"^([A-Z0-9]{2})  -(?: (.*))?$")

WOS_TYPE_MAP = {
    "JOUR": "article",
    "CONF": "conference",
    "CPAPER": "conference",
    "BOOK": "book",
    "CHAP": "book_chapter",
    "RPRT": "report",
}


def parse_wos_ris(path: Path, query_id: str, block: str, rel_file: str) -> List[RawRecord]:
    text = path.read_text(encoding="utf-8-sig")
    records: List[RawRecord] = []

    current: Dict[str, List[str]] = defaultdict(list)
    last_tag: Optional[str] = None
    in_record = False

    def flush_record(rec_map: Dict[str, List[str]]) -> None:
        if not rec_map:
            return
        ty_vals = rec_map.get("TY", [])
        raw_ty = clean_whitespace(ty_vals[0]) if ty_vals else ""
        doc_type = WOS_TYPE_MAP.get(raw_ty, raw_ty.lower())

        title = clean_whitespace(" ".join(rec_map.get("TI", []) or rec_map.get("T1", [])))

        authors_list = [clean_whitespace(a) for a in rec_map.get("AU", []) if clean_whitespace(a)]
        for ga in rec_map.get("A1", []):
            ga_clean = clean_whitespace(ga)
            if ga_clean and ga_clean not in authors_list:
                authors_list.append(ga_clean)
        authors = "; ".join(authors_list)

        venue_raw = (
            (rec_map.get("T2") or [""])[0]
            or (rec_map.get("JF") or [""])[0]
            or (rec_map.get("JO") or [""])[0]
        )
        venue = canonicalize_venue(venue_raw)

        year = normalize_year((rec_map.get("PY") or [""])[0])
        if not year:
            year = normalize_year((rec_map.get("DA") or [""])[0])

        doi = normalize_doi((rec_map.get("DO") or [""])[0])
        issn = normalize_issn_list(rec_map.get("SN", []))
        abstract = clean_whitespace(" ".join(rec_map.get("AB", [])))
        language = clean_whitespace("; ".join(rec_map.get("LA", [])))
        wos_index = clean_whitespace("; ".join(rec_map.get("WE", [])))

        # Extraer citas desde N1 (Total Times Cited o Times Cited in WoS Core Collection)
        n1_text = "\n".join(rec_map.get("N1", []))
        cites: Optional[int] = None
        m_tot = re.search(r"Total Times Cited:\s*(\d+)", n1_text)
        m_wos = re.search(r"Times Cited in Web of Science Core Collection:\s*(\d+)", n1_text)
        if m_tot:
            cites = int(m_tot.group(1))
        elif m_wos:
            cites = int(m_wos.group(1))

        url_landing = f"https://doi.org/{doi}" if doi else ""

        records.append(
            RawRecord(
                source_db="wos",
                query_id=query_id,
                block=block,
                raw_file=rel_file,
                doi=doi,
                title=title,
                authors=authors,
                year=year,
                venue=venue,
                issn=issn,
                document_type=doc_type,
                wos_index=wos_index,
                citation_count=cites,
                language=language,
                abstract=abstract,
                url_landing=url_landing,
            )
        )

    for raw_line in text.splitlines():
        line = raw_line.rstrip("\r\n")
        m = RIS_TAG_RE.match(line)
        if m:
            tag = m.group(1)
            val = m.group(2) if m.group(2) is not None else ""
            if tag == "TY":
                if in_record and current:
                    flush_record(current)
                    current = defaultdict(list)
                in_record = True
                current[tag].append(val.strip())
                last_tag = tag
            elif tag == "ER":
                if in_record and current:
                    flush_record(current)
                current = defaultdict(list)
                last_tag = None
                in_record = False
            else:
                in_record = True
                current[tag].append(val.strip())
                last_tag = tag
        else:
            # Linea de continuacion multilinea (ej. N1, AB, TI, FX)
            if in_record and last_tag and line.strip():
                sep = "\n" if last_tag == "N1" else " "
                current[last_tag][-1] = (current[last_tag][-1] + sep + line.strip()).strip()

    if in_record and current:
        flush_record(current)

    return records


# ---------------------------------------------------------------------------
# Parser 3 & 5: BibTeX robusto (NASA ADS y ScienceDirect)
# ---------------------------------------------------------------------------
def parse_bibtex_entries(text: str) -> List[Tuple[str, str, Dict[str, str]]]:
    """
    Parser BibTeX a nivel de caracteres con balanceo exacto de llaves {...}
    y comillas "...". Retorna lista de (entry_type, cite_key, fields_dict).
    """
    entries: List[Tuple[str, str, Dict[str, str]]] = []
    n = len(text)
    i = 0

    while i < n:
        at_idx = text.find("@", i)
        if at_idx == -1:
            break
        i = at_idx + 1

        # Leer tipo de entrada
        m_type = re.match(r"\s*([A-Za-z]+)\s*([{(])", text[i:])
        if not m_type:
            continue
        entry_type = m_type.group(1).lower()
        open_delim = m_type.group(2)
        close_delim = "}" if open_delim == "{" else ")"
        i += m_type.end()

        # Ignorar @comment / @preamble / @string si aparecieran
        if entry_type in ("comment", "preamble", "string"):
            depth = 1
            while i < n and depth > 0:
                if text[i] == open_delim:
                    depth += 1
                elif text[i] == close_delim:
                    depth -= 1
                i += 1
            continue

        # Leer cite_key hasta la primera coma
        comma_idx = text.find(",", i)
        if comma_idx == -1:
            break
        cite_key = text[i:comma_idx].strip()
        i = comma_idx + 1

        fields: Dict[str, str] = {}

        # Parsear campos key = value hasta cerrar la entrada
        while i < n:
            while i < n and text[i] in " \t\r\n,":
                i += 1
            if i >= n or text[i] == close_delim:
                if i < n:
                    i += 1
                break

            # Nombre del campo
            key_start = i
            while i < n and text[i] not in "= \t\r\n" + close_delim:
                i += 1
            field_name = text[key_start:i].strip().lower()

            while i < n and text[i] in " \t\r\n":
                i += 1
            if i >= n or text[i] != "=":
                # Avanzar hasta coma o cierre para recuperarse si hubiera basura
                while i < n and text[i] not in ("," + close_delim):
                    i += 1
                continue
            i += 1  # saltar '='

            while i < n and text[i] in " \t\r\n":
                i += 1
            if i >= n:
                break

            # Valor del campo (puede tener concatenacion con '#' en BibTeX estandar)
            val_parts: List[str] = []
            while i < n:
                ch = text[i]
                if ch == "{":
                    i += 1
                    val_start = i
                    depth = 1
                    while i < n and depth > 0:
                        if text[i] == "\\" and i + 1 < n:
                            i += 2
                            continue
                        if text[i] == "{":
                            depth += 1
                        elif text[i] == "}":
                            depth -= 1
                            if depth == 0:
                                break
                        i += 1
                    val_parts.append(text[val_start:i])
                    if i < n and text[i] == "}":
                        i += 1
                elif ch == '"':
                    i += 1
                    val_start = i
                    brace_depth = 0
                    while i < n:
                        if text[i] == "\\" and i + 1 < n:
                            i += 2
                            continue
                        if text[i] == "{":
                            brace_depth += 1
                        elif text[i] == "}" and brace_depth > 0:
                            brace_depth -= 1
                        elif text[i] == '"' and brace_depth == 0:
                            break
                        i += 1
                    val_parts.append(text[val_start:i])
                    if i < n and text[i] == '"':
                        i += 1
                else:
                    val_start = i
                    while i < n and text[i] not in ",#\r\n" + close_delim:
                        i += 1
                    val_parts.append(text[val_start:i].strip())

                while i < n and text[i] in " \t\r\n":
                    i += 1
                if i < n and text[i] == "#":
                    i += 1
                    while i < n and text[i] in " \t\r\n":
                        i += 1
                    continue
                break

            if field_name:
                fields[field_name] = "".join(val_parts).strip()

            while i < n and text[i] in " \t\r\n":
                i += 1
            if i < n and text[i] == ",":
                i += 1

        entries.append((entry_type, cite_key, fields))

    return entries


BIB_TYPE_MAP = {
    "article": "article",
    "inproceedings": "conference",
    "proceedings": "conference",
    "book": "book",
    "incollection": "book_chapter",
    "inbook": "book_chapter",
    "phdthesis": "thesis",
    "mastersthesis": "thesis",
    "misc": "misc",
}


def format_bib_authors(raw_authors: str) -> str:
    if not raw_authors:
        return ""
    parts = re.split(r"\s+and\s+", raw_authors.strip())
    cleaned = [decode_latex(p) for p in parts if decode_latex(p)]
    return "; ".join(cleaned)


def parse_nasa_ads_bib(path: Path, query_id: str, block: str, rel_file: str) -> List[RawRecord]:
    text = path.read_text(encoding="utf-8-sig")
    entries = parse_bibtex_entries(text)
    records: List[RawRecord] = []

    for entry_type, _cite_key, fields in entries:
        doc_type = BIB_TYPE_MAP.get(entry_type, entry_type)
        title = decode_latex(fields.get("title", ""))
        authors = format_bib_authors(fields.get("author", ""))
        year = normalize_year(fields.get("year", ""))

        venue_raw = fields.get("journal") or fields.get("booktitle") or ""
        venue = canonicalize_venue(venue_raw)

        doi = normalize_doi(fields.get("doi", ""))
        issn = normalize_issn_list([fields.get("issn", "")])
        abstract = decode_latex(fields.get("abstract", ""))

        archive_prefix = fields.get("archiveprefix", "").strip().lower()
        eprint = clean_whitespace(fields.get("eprint", ""))
        arxiv_id = ""
        pdf_url_raw = ""
        oa_raw = ""
        if eprint and (archive_prefix in ("", "arxiv")):
            # Limpiar posible prefijo 'arXiv:'
            arxiv_id = re.sub(r"^arxiv:\s*", "", eprint, flags=re.I).strip()
            pdf_url_raw = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
            oa_raw = "arXiv Green OA"

        adsurl = clean_whitespace(fields.get("adsurl", ""))
        url_landing = f"https://doi.org/{doi}" if doi else adsurl

        records.append(
            RawRecord(
                source_db="nasa-ads",
                query_id=query_id,
                block=block,
                raw_file=rel_file,
                doi=doi,
                title=title,
                authors=authors,
                year=year,
                venue=venue,
                issn=issn,
                document_type=doc_type,
                ads_refereed=True,
                oa_raw=oa_raw,
                arxiv_id=arxiv_id,
                pdf_url_raw=pdf_url_raw,
                abstract=abstract,
                url_landing=url_landing,
            )
        )
    return records


def parse_sciencedirect_bib(path: Path, query_id: str, block: str, rel_file: str) -> List[RawRecord]:
    text = path.read_text(encoding="utf-8-sig")
    entries = parse_bibtex_entries(text)
    records: List[RawRecord] = []

    for entry_type, _cite_key, fields in entries:
        doc_type = BIB_TYPE_MAP.get(entry_type, entry_type)
        title = decode_latex(fields.get("title", ""))
        authors = format_bib_authors(fields.get("author", ""))
        year = normalize_year(fields.get("year", ""))
        venue = canonicalize_venue(fields.get("journal") or fields.get("booktitle") or "")
        issn = normalize_issn_list([fields.get("issn", "")])
        doi = normalize_doi(fields.get("doi", ""))
        abstract = decode_latex(fields.get("abstract", ""))
        url = clean_whitespace(fields.get("url", ""))
        url_landing = url or (f"https://doi.org/{doi}" if doi else "")

        records.append(
            RawRecord(
                source_db="sciencedirect",
                query_id=query_id,
                block=block,
                raw_file=rel_file,
                doi=doi,
                title=title,
                authors=authors,
                year=year,
                venue=venue,
                issn=issn,
                document_type=doc_type,
                abstract=abstract,
                url_landing=url_landing,
            )
        )
    return records


# ---------------------------------------------------------------------------
# Parser 4: IEEE Xplore CSV
# ---------------------------------------------------------------------------
def parse_ieee_csv(path: Path, query_id: str, block: str, rel_file: str) -> List[RawRecord]:
    records: List[RawRecord] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            title = clean_whitespace(row.get("Document Title", ""))
            raw_authors = row.get("Authors", "") or ""
            authors = "; ".join(
                clean_whitespace(a) for a in raw_authors.split(";") if clean_whitespace(a)
            )
            venue = canonicalize_venue(row.get("Publication Title", ""))
            year = normalize_year(row.get("Publication Year", ""))
            abstract = clean_whitespace(row.get("Abstract", ""))
            issn = normalize_issn_list([row.get("ISSN", "")])
            doi = normalize_doi(row.get("DOI", ""))
            pdf_link = clean_whitespace(row.get("PDF Link", ""))
            lic = clean_whitespace(row.get("License", ""))
            doc_id = clean_whitespace(row.get("Document Identifier", ""))
            cites = parse_int_or_none(row.get("Article Citation Count", ""))

            doc_id_low = doc_id.lower()
            if "conference" in doc_id_low:
                doc_type = "conference"
            elif "journal" in doc_id_low or "magazine" in doc_id_low:
                doc_type = "article"
            else:
                doc_type = doc_id_low

            oa_raw = ""
            pdf_url_raw = ""
            if lic and ("cc" in lic.lower() or "open" in lic.lower() or "oapa" in lic.lower()):
                oa_raw = f"Open Access (IEEE {lic})"
                pdf_url_raw = pdf_link

            url_landing = f"https://doi.org/{doi}" if doi else pdf_link

            records.append(
                RawRecord(
                    source_db="ieee",
                    query_id=query_id,
                    block=block,
                    raw_file=rel_file,
                    doi=doi,
                    title=title,
                    authors=authors,
                    year=year,
                    venue=venue,
                    issn=issn,
                    document_type=doc_type,
                    oa_raw=oa_raw,
                    pdf_url_raw=pdf_url_raw,
                    citation_count=cites,
                    abstract=abstract,
                    url_landing=url_landing,
                )
            )
    return records


# ---------------------------------------------------------------------------
# Descubrimiento de archivos en raw/
# ---------------------------------------------------------------------------
SOURCE_FOLDER_MAP = {
    "openalex": ("openalex", ".csv", parse_openalex_csv),
    "wos": ("wos", ".ris", parse_wos_ris),
    "nasa-ads": ("nasa-ads", ".bib", parse_nasa_ads_bib),
    "ieee": ("ieee", ".csv", parse_ieee_csv),
    "otras-fuentes": ("sciencedirect", ".bib", parse_sciencedirect_bib),
}

FILENAME_META_RE = re.compile(r"^\d{4}-\d{2}-\d{2}_(Q\d{2})_[^_]+_bloque([ABCF])_")


def discover_and_parse_raw() -> Tuple[List[RawRecord], Dict[str, int], Dict[str, int]]:
    file_jobs: List[Tuple[str, str, str, Path, str, object]] = []

    for folder, (source_db, ext, parser_fn) in SOURCE_FOLDER_MAP.items():
        dir_path = RAW_ROOT / folder
        if not dir_path.exists():
            raise FileNotFoundError(f"Carpeta esperada no encontrada: {dir_path}")
        for p in sorted(dir_path.glob(f"*{ext}")):
            m = FILENAME_META_RE.match(p.name)
            if not m:
                raise ValueError(f"Nombre de archivo no sigue patron esperado: {p.name}")
            query_id = m.group(1)
            block = m.group(2)
            rel_file = str(p.relative_to(RAW_ROOT))
            file_jobs.append((query_id, block, source_db, p, rel_file, parser_fn))

    # Orden deterministico Q01 .. Q19
    file_jobs.sort(key=lambda item: item[0])

    if len(file_jobs) != EXPECTED_RAW_FILES:
        raise RuntimeError(
            f"Se esperaban {EXPECTED_RAW_FILES} archivos crudos, se encontraron {len(file_jobs)}"
        )

    all_records: List[RawRecord] = []
    counts_by_db: Dict[str, int] = defaultdict(int)
    counts_by_query: Dict[str, int] = {}

    for query_id, block, source_db, path, rel_file, parser_fn in file_jobs:
        parsed = parser_fn(path, query_id, block, rel_file)
        all_records.extend(parsed)
        counts_by_db[source_db] += len(parsed)
        counts_by_query[f"{query_id} ({source_db}, bloque {block})"] = len(parsed)

    return all_records, dict(counts_by_db), counts_by_query


# ---------------------------------------------------------------------------
# Deduplicacion inteligente y fusion de metadatos
# ---------------------------------------------------------------------------
SOURCE_PRIORITY = {
    "wos": 1,
    "nasa-ads": 2,
    "sciencedirect": 3,
    "ieee": 4,
    "openalex": 5,
}


@dataclass
class MergedCluster:
    cluster_idx: int
    records: List[RawRecord] = field(default_factory=list)
    dois: set = field(default_factory=set)
    norm_titles: set = field(default_factory=set)
    compact_titles: set = field(default_factory=set)
    years: set = field(default_factory=set)
    duplicate_events: List[Tuple[RawRecord, str]] = field(default_factory=list)

    def add_primary(self, rec: RawRecord) -> None:
        self.records.append(rec)
        if rec.doi:
            self.dois.add(rec.doi)
        if rec.norm_title:
            self.norm_titles.add(rec.norm_title)
        if len(rec.compact_title) >= 30:
            self.compact_titles.add(rec.compact_title)
        if rec.year:
            self.years.add(int(rec.year))

    def add_duplicate(self, rec: RawRecord, match_reason: str) -> None:
        self.add_primary(rec)
        self.duplicate_events.append((rec, match_reason))

    def year_compatible(self, rec_year_str: str) -> bool:
        if not rec_year_str or not self.years:
            return True
        ry = int(rec_year_str)
        return any(abs(ry - y) <= 1 for y in self.years)


def choose_best_title(recs: List[RawRecord]) -> str:
    candidates = [r.title for r in recs if r.title]
    if not candidates:
        return ""
    # Preferir titulos en formato mixto (no TODO MAYUSCULAS), sin punto final sobrante, mas completos
    def score(t: str) -> Tuple[int, int, int]:
        not_all_caps = 0 if (t == t.upper() and any(c.isalpha() for c in t)) else 1
        no_trailing_dot = 0 if t.endswith(".") else 1
        return (not_all_caps, no_trailing_dot, len(t))

    best = max(candidates, key=score)
    return best.rstrip(".") if best.endswith(".") and not best.endswith("...") else best


def choose_best_authors(recs: List[RawRecord]) -> str:
    candidates = [r.authors for r in recs if r.authors]
    if not candidates:
        return ""

    def score(a: str) -> Tuple[int, int, int]:
        no_et_al = 0 if re.search(r"\bet\s+al\.?", a, flags=re.I) else 1
        num_authors = a.count(";") + 1
        return (no_et_al, num_authors, len(a))

    return max(candidates, key=score)


def choose_best_year(recs: List[RawRecord]) -> str:
    # Preferir ano de registro publicado (WoS / NASA ADS / ScienceDirect / IEEE) sobre OpenAlex
    for src in ("wos", "nasa-ads", "sciencedirect", "ieee", "openalex"):
        years = [int(r.year) for r in recs if r.source_db == src and r.year]
        if years:
            return str(max(years))
    return ""


def choose_best_venue(recs: List[RawRecord]) -> str:
    candidates = [r.venue for r in recs if r.venue]
    if not candidates:
        return ""
    # Preferir el nombre canonico mas completo (evitando abreviaturas si hubiera alguna)
    def score(v: str) -> Tuple[int, int, int]:
        is_canonical = 1 if v in CANONICAL_VENUES.values() else 0
        no_abbrev_dot = 0 if "." in v else 1
        return (is_canonical, no_abbrev_dot, len(v))

    return max(candidates, key=score)


def choose_best_doi(recs: List[RawRecord]) -> str:
    dois = []
    for r in recs:
        if r.doi and r.doi not in dois:
            dois.append(r.doi)
    if not dois:
        return ""
    # Preferir DOI editorial sobre DOI de preprint arXiv si convivieran ambos
    non_arxiv = [d for d in dois if not d.startswith("10.48550/arxiv.")]
    return non_arxiv[0] if non_arxiv else dois[0]


def combine_oa_raw(recs: List[RawRecord]) -> str:
    signals: List[str] = []
    for r in recs:
        if r.oa_raw and r.oa_raw not in signals:
            signals.append(r.oa_raw)
    if not signals:
        return ""
    # Ordenar poniendo senales positivas primero para legibilidad
    def order_key(s: str) -> Tuple[int, str]:
        sl = s.lower()
        if "open access" in sl:
            return (0, s)
        if "arxiv" in sl:
            return (1, s)
        if "closed" in sl:
            return (2, s)
        return (3, s)

    signals.sort(key=order_key)
    return "; ".join(signals)


def compute_cohort(blocks: Sequence[str]) -> str:
    bset = set(blocks)
    has_abc = bool(bset & {"A", "B", "C"})
    has_f = "F" in bset
    if has_abc and has_f:
        return "ambos"
    if has_abc:
        return "antecedente_2021_2026"
    return "fundacional"


def deduplicate_records(
    raw_records: List[RawRecord],
) -> Tuple[List[Dict[str, str]], List[Dict[str, str]], Counter]:
    # Ordenar deterministicamente poniendo fuentes con DOI/metadatos editoriales primero,
    # y dentro de cada fuente por query_id (Q01..Q19), para anclar clusters con DOI cuando existe.
    indexed = list(enumerate(raw_records))
    indexed.sort(key=lambda pair: (SOURCE_PRIORITY[pair[1].source_db], pair[1].query_id, pair[0]))

    clusters: List[MergedCluster] = []
    doi_to_cluster: Dict[str, MergedCluster] = {}
    title_to_clusters: Dict[str, List[MergedCluster]] = defaultdict(list)
    compact_to_clusters: Dict[str, List[MergedCluster]] = defaultdict(list)
    match_stats: Counter = Counter()

    def _can_merge_by_title(rec: RawRecord, cand: MergedCluster) -> bool:
        if not cand.year_compatible(rec.year):
            return False
        if rec.doi and cand.dois and rec.doi not in cand.dois:
            both_non_arxiv = (
                not rec.doi.startswith("10.48550/arxiv.")
                and all(not d.startswith("10.48550/arxiv.") for d in cand.dois)
            )
            if both_non_arxiv:
                return False
        return True

    for _orig_idx, rec in indexed:
        matched_cluster: Optional[MergedCluster] = None
        match_reason = ""

        # Regla a) Coincidencia por DOI normalizado (no vacio)
        if rec.doi and rec.doi in doi_to_cluster:
            matched_cluster = doi_to_cluster[rec.doi]
            match_reason = "doi_match"

        # Regla b) Coincidencia por titulo normalizado exacto (+ tolerancia <= 1 ano)
        if matched_cluster is None and rec.norm_title:
            for cand in title_to_clusters.get(rec.norm_title, []):
                if _can_merge_by_title(rec, cand):
                    matched_cluster = cand
                    match_reason = "title_match"
                    break

        # Regla b2) Fallback por titulo alfanumerico compacto (len >= 30) para artefactos HTML/math
        if matched_cluster is None and len(rec.compact_title) >= 30:
            for cand in compact_to_clusters.get(rec.compact_title, []):
                if _can_merge_by_title(rec, cand):
                    matched_cluster = cand
                    match_reason = "title_match"
                    break

        if matched_cluster is None:
            cluster = MergedCluster(cluster_idx=len(clusters))
            cluster.add_primary(rec)
            clusters.append(cluster)
            if rec.doi:
                doi_to_cluster[rec.doi] = cluster
            if rec.norm_title:
                title_to_clusters[rec.norm_title].append(cluster)
            if len(rec.compact_title) >= 30:
                compact_to_clusters[rec.compact_title].append(cluster)
        else:
            matched_cluster.add_duplicate(rec, match_reason)
            match_stats[match_reason] += 1
            if rec.doi and rec.doi not in doi_to_cluster:
                doi_to_cluster[rec.doi] = matched_cluster
            if rec.norm_title and matched_cluster not in title_to_clusters[rec.norm_title]:
                title_to_clusters[rec.norm_title].append(matched_cluster)
            if (
                len(rec.compact_title) >= 30
                and matched_cluster not in compact_to_clusters[rec.compact_title]
            ):
                compact_to_clusters[rec.compact_title].append(matched_cluster)

    # Construir filas consolidadas con orden deterministico para asignar REC-0001..REC-NNNN
    built_clusters: List[Tuple[Tuple, Dict[str, str], MergedCluster]] = []

    for cl in clusters:
        recs = cl.records
        source_dbs = sorted(
            {r.source_db for r in recs},
            key=lambda s: ("openalex", "wos", "nasa-ads", "ieee", "sciencedirect").index(s),
        )
        query_ids = sorted({r.query_id for r in recs})
        blocks = sorted({r.block for r in recs}, key=lambda b: ("A", "B", "C", "F").index(b))
        cohort = compute_cohort(blocks)
        raw_files = sorted({r.raw_file for r in recs})

        doi = choose_best_doi(recs)
        title = choose_best_title(recs)
        authors = choose_best_authors(recs)
        year = choose_best_year(recs)
        venue = choose_best_venue(recs)
        issn = normalize_issn_list([r.issn for r in recs if r.issn])

        doc_types = [r.document_type for r in recs if r.document_type]
        # Preferir article > conference > book > book_chapter > otros
        dt_prio = {"article": 0, "conference": 1, "book": 2, "book_chapter": 3}
        document_type = min(doc_types, key=lambda d: dt_prio.get(d, 9)) if doc_types else ""

        wos_indices = []
        for r in recs:
            if r.wos_index and r.wos_index not in wos_indices:
                wos_indices.append(r.wos_index)
        wos_index = "; ".join(wos_indices)

        ads_refereed = any(r.ads_refereed for r in recs)
        oa_raw = combine_oa_raw(recs)

        arxiv_ids = [r.arxiv_id for r in recs if r.arxiv_id]
        arxiv_id = arxiv_ids[0] if arxiv_ids else ""

        pdf_urls = [r.pdf_url_raw for r in recs if r.pdf_url_raw]
        pdf_url_raw = pdf_urls[0] if pdf_urls else ""

        cites_vals = [r.citation_count for r in recs if r.citation_count is not None]
        citation_count = str(max(cites_vals)) if cites_vals else ""

        langs = [r.language for r in recs if r.language]
        language = langs[0] if langs else ""

        abstracts = [r.abstract for r in recs if r.abstract]
        abstract = max(abstracts, key=len) if abstracts else ""

        landing_candidates = [r.url_landing for r in recs if r.url_landing]
        if doi:
            url_landing = f"https://doi.org/{doi}"
        elif landing_candidates:
            url_landing = landing_candidates[0]
        else:
            url_landing = ""

        row = {
            "record_id": "",  # se llena tras ordenar
            "source_dbs": ";".join(source_dbs),
            "query_ids": ";".join(query_ids),
            "blocks": ";".join(blocks),
            "cohort": cohort,
            "doi": doi,
            "title": title,
            "authors": authors,
            "year": year,
            "venue": venue,
            "issn": issn,
            "document_type": document_type,
            "wos_index": wos_index,
            "ads_refereed": "True" if ads_refereed else "False",
            "oa_raw": oa_raw,
            "arxiv_id": arxiv_id,
            "pdf_url_raw": pdf_url_raw,
            "citation_count": citation_count,
            "language": language,
            "abstract": abstract,
            "url_landing": url_landing,
            "raw_files": ";".join(raw_files),
        }

        cohort_order = {"ambos": 0, "antecedente_2021_2026": 1, "fundacional": 2}[cohort]
        year_sort = -int(year) if year.isdigit() else 0
        sort_key = (cohort_order, query_ids[0], year_sort, normalize_title(title))
        built_clusters.append((sort_key, row, cl))

    built_clusters.sort(key=lambda item: item[0])

    dedup_rows: List[Dict[str, str]] = []
    dupe_rows: List[Dict[str, str]] = []

    for idx, (_sort_key, row, cl) in enumerate(built_clusters, start=1):
        rec_id = f"REC-{idx:04d}"
        row["record_id"] = rec_id
        dedup_rows.append(row)

        for dup_rec, reason in cl.duplicate_events:
            dupe_rows.append(
                {
                    "merged_into_record_id": rec_id,
                    "source_db": dup_rec.source_db,
                    "query_id": dup_rec.query_id,
                    "doi": dup_rec.doi,
                    "title": dup_rec.title,
                    "year": dup_rec.year,
                    "venue": dup_rec.venue,
                    "match_reason": reason,
                    "raw_file": dup_rec.raw_file,
                }
            )

    return dedup_rows, dupe_rows, match_stats


# ---------------------------------------------------------------------------
# Escritura CSV
# ---------------------------------------------------------------------------
DEDUP_COLUMNS = [
    "record_id",
    "source_dbs",
    "query_ids",
    "blocks",
    "cohort",
    "doi",
    "title",
    "authors",
    "year",
    "venue",
    "issn",
    "document_type",
    "wos_index",
    "ads_refereed",
    "oa_raw",
    "arxiv_id",
    "pdf_url_raw",
    "citation_count",
    "language",
    "abstract",
    "url_landing",
    "raw_files",
]

DUPE_COLUMNS = [
    "merged_into_record_id",
    "source_db",
    "query_id",
    "doi",
    "title",
    "year",
    "venue",
    "match_reason",
    "raw_file",
]


def write_csv(path: Path, columns: Sequence[str], rows: Sequence[Dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="raise")
        writer.writeheader()
        writer.writerows(rows)


# ---------------------------------------------------------------------------
# Main + Reporte Cuantitativo
# ---------------------------------------------------------------------------
def main() -> int:
    raw_records, counts_by_db, counts_by_query = discover_and_parse_raw()
    total_raw = len(raw_records)

    if total_raw != EXPECTED_RAW_RECORDS:
        print(
            f"ERROR: Se esperaban {EXPECTED_RAW_RECORDS} registros crudos, "
            f"pero se parsearon {total_raw}.",
            file=sys.stderr,
        )
        return 1

    dedup_rows, dupe_rows, match_stats = deduplicate_records(raw_records)

    assert len(dedup_rows) + len(dupe_rows) == total_raw, (
        f"Inconsistencia de balance: {len(dedup_rows)} + {len(dupe_rows)} != {total_raw}"
    )

    write_csv(OUT_DEDUP, DEDUP_COLUMNS, dedup_rows)
    write_csv(OUT_DUPES, DUPE_COLUMNS, dupe_rows)

    # Reporte cuantitativo en stdout
    print("=" * 72)
    print("PIPELINE 01 — PARSEO Y DEDUPLICACION (RAW -> BRONZE)")
    print("=" * 72)

    print("\n1. REGISTROS CRUDOS PARSEADOS POR BASE (19 archivos):")
    for db in ("openalex", "wos", "nasa-ads", "ieee", "sciencedirect"):
        print(f"   - {db:14s}: {counts_by_db.get(db, 0):4d}")
    print(f"   TOTAL CRUDOS   : {total_raw:4d} (verificacion exacta == {EXPECTED_RAW_RECORDS}: OK)")

    print("\n   Detalle por consulta:")
    for q_label, cnt in counts_by_query.items():
        print(f"     {q_label:42s}: {cnt:3d}")

    print("\n2. DEDUPLICACION:")
    print(f"   - Registros unicos consolidados : {len(dedup_rows):4d}")
    print(f"   - Duplicados eliminados totales : {len(dupe_rows):4d}")
    print(f"       * doi_match                 : {match_stats.get('doi_match', 0):4d}")
    print(f"       * title_match               : {match_stats.get('title_match', 0):4d}")
    print(f"   - Balance (unicos + duplicados) : {len(dedup_rows) + len(dupe_rows):4d}")

    cohort_counts = Counter(r["cohort"] for r in dedup_rows)
    print("\n3. DESGLOSE POR COHORTE:")
    for coh in ("antecedente_2021_2026", "fundacional", "ambos"):
        print(f"   - {coh:24s}: {cohort_counts.get(coh, 0):4d}")

    print("\n4. DIAGNOSTICO DE COMPLETITUD EN registros-deduplicados.csv:")
    total_u = len(dedup_rows)
    for field_name in ("doi", "venue", "abstract", "oa_raw", "issn", "arxiv_id", "pdf_url_raw"):
        missing = sum(1 for r in dedup_rows if not r[field_name])
        present = total_u - missing
        pct_miss = (missing / total_u * 100.0) if total_u else 0.0
        print(
            f"   - {field_name:12s}: {missing:4d} vacios ({pct_miss:5.1f}%) | "
            f"{present:4d} completos ({100.0 - pct_miss:5.1f}%)"
        )

    venue_counts = Counter(r["venue"] for r in dedup_rows if r["venue"])
    print(f"\n5. TOP 35 VENUES / REVISTAS UNICAS (de {len(venue_counts)} venues unicos con valor):")
    for rank, (venue, cnt) in enumerate(venue_counts.most_common(35), start=1):
        print(f"   {rank:2d}. {cnt:3d}  {venue}")

    print("\nArchivos escritos:")
    print(f"   - {OUT_DEDUP}")
    print(f"   - {OUT_DUPES}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
