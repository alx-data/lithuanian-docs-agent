#!/usr/bin/env python3
"""Vartotojo lokaliai paleidžiamas oficialių VLKK šaltinių paruošimo skriptas.

Šis skriptas parsisiunčia oficialius šaltinius tiesiai į vartotojo kompiuterį
(į .gitignore įtrauktą resources/ katalogą), kad viešoje repozitorijoje nebūtų
platinami pilni išorinių leidinių tekstai.
"""

from __future__ import annotations

import argparse
import datetime as dt
import io
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent.parent
RESOURCES_DIR = SKILL_DIR / "resources"
GEM_REFS_DIR = REPO_ROOT / "gemini-app" / "references"

SKYRYBA_DOCX_URL = (
    "https://www.e-tar.lt/rs/actualedition/"
    "f282c780052411ea9d279ea27696ab7b/eDlgjBYiif/format/MSO2010_DOCX/"
)
SKYRYBA_SOURCE_URL = "https://www.e-tar.lt/portal/lt/legalAct/f282c780052411ea9d279ea27696ab7b/asr"
RASYBA_PDF_URL = "https://www.vlkk.lt/media/public/file/Nutarimai/Ra%C5%A1yba_2022.pdf"


def sync_skyryba(gemini_copy: bool) -> Path:
    """Parsisiunčia VLKK skyrybos taisykles (DOCX) ir konvertuoja į Markdown."""
    req = urllib.request.Request(SKYRYBA_DOCX_URL, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=30).read()
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        xml_bytes = zf.read("word/document.xml")

    root = ET.fromstring(xml_bytes)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    paras: list[str] = []
    for p in root.findall(".//w:p", ns):
        texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
        line = re.sub(r"\s+", " ", "".join(texts)).strip()
        if line:
            paras.append(line)

    today = dt.date.today().isoformat()
    out_lines = [
        "# Lietuvių kalbos skyrybos taisyklės (VLKK nutarimas Nr. N-8 (178))",
        "",
        f"> Šaltinis: {SKYRYBA_SOURCE_URL}",
        f"> Išgavimo data: {today}",
        "",
    ]

    roman_re = re.compile(r"^([IVXLCDM]+)\.\s+(.+)$")
    subsec_re = re.compile(r"^(\d+\.\d+)\.\s*(.*)$")
    sec_re = re.compile(r"^(\d+)\.\s+(.+)$")

    for line in paras:
        if roman_re.match(line):
            out_lines.extend([f"## {line}", ""])
        elif subsec_re.match(line):
            m = subsec_re.match(line)
            assert m is not None
            num, rest = m.group(1), m.group(2)
            if len(rest) <= 140 and not rest.endswith("."):
                out_lines.extend([f"### {num}. {rest}", ""])
            else:
                out_lines.append(f"### {num}.")
                if rest:
                    out_lines.append(rest)
                out_lines.append("")
        elif sec_re.match(line):
            m = sec_re.match(line)
            assert m is not None
            num, rest = m.group(1), m.group(2)
            if len(rest) <= 120:
                out_lines.extend([f"### {num}. {rest}", ""])
            else:
                out_lines.extend([f"### {num}.", rest, ""])
        else:
            out_lines.extend([line, ""])

    RESOURCES_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESOURCES_DIR / "vlkk-skyryba.md"
    content = "\n".join(out_lines)
    out_path.write_text(content, encoding="utf-8")
    print(f"[OK] Skyrybos taisyklės išsaugotos: {out_path} ({out_path.stat().st_size} B)")

    if gemini_copy:
        GEM_REFS_DIR.mkdir(parents=True, exist_ok=True)
        gem_path = GEM_REFS_DIR / "vlkk-skyryba.md"
        gem_path.write_text(content, encoding="utf-8")
        print(f"[OK] Gemini aplikacijos kopija išsaugota: {gem_path}")

    return out_path


def sync_rasyba() -> Path:
    """Parsisiunčia VLKK rašybos taisyklių PDF ir konvertuoja į Markdown (reikia pdfplumber)."""
    try:
        import pdfplumber  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "Rašybos PDF išgavimui reikalingas paketas 'pdfplumber'.\n"
            "Įdiekite jį (`pip install pdfplumber`) arba naudokite tik `--only skyryba`."
        ) from exc

    req = urllib.request.Request(RASYBA_PDF_URL, headers={"User-Agent": "Mozilla/5.0"})
    pdf_bytes = urllib.request.urlopen(req, timeout=45).read()
    today = dt.date.today().isoformat()

    out_lines = [
        "# Lietuvių kalbos rašyba: taisyklės, komentarai, patarimai (VLKK nutarimas Nr. N-1 (190), 2022)",
        "",
        f"> Šaltinis: {RASYBA_PDF_URL}",
        f"> Išgavimo data: {today}",
        "",
    ]

    chap_re = re.compile(r"^(\d{1,2})\.\s+([A-ZĄČĘĖĮŠŲŪŽ][A-ZĄČĘĖĮŠŲŪŽ0-9 ,\-–„“:]+)$")
    subchap_re = re.compile(r"^(\d{1,2}\.\d{1,2})\.\s+([A-ZĄČĘĖĮŠŲŪŽ].+)$")
    subsub_re = re.compile(r"^(\d{1,2}\.\d{1,2}\.\d{1,2})\.\s+(.+)$")

    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for idx, page in enumerate(pdf.pages, start=1):
            txt = (page.extract_text() or "").strip()
            if not txt:
                continue
            lines = txt.splitlines()
            if lines and lines[-1].strip() == str(idx):
                lines = lines[:-1]
            out_lines.append(f"<!-- page: {idx} -->")
            in_toc = idx in (3, 4)
            for raw_line in lines:
                s = raw_line.strip()
                if not s:
                    out_lines.append("")
                    continue
                if not in_toc:
                    if chap_re.match(s) and len(s) < 100:
                        out_lines.append(f"## {s}")
                        continue
                    if subchap_re.match(s) and len(s) < 120 and not s.endswith("."):
                        out_lines.append(f"### {s}")
                        continue
                    if subsub_re.match(s) and len(s) < 120 and not s.endswith("."):
                        out_lines.append(f"#### {s}")
                        continue
                out_lines.append(s)
            out_lines.append("")

    RESOURCES_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESOURCES_DIR / "vlkk-rasyba.md"
    out_path.write_text("\n".join(out_lines), encoding="utf-8")
    print(f"[OK] Rašybos taisyklės išsaugotos: {out_path} ({out_path.stat().st_size} B)")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lokaliai parsisiunčia oficialius VLKK šaltinius į resources/."
    )
    parser.add_argument(
        "--only",
        choices=["all", "skyryba", "rasyba"],
        default="skyryba",
        help="Kurį šaltinį parsiųsti (numatyta: skyryba, nes nereikalauja papildomų bibliotekų).",
    )
    parser.add_argument(
        "--gemini-copy",
        action="store_true",
        help="Papildomai išsaugoti VLKK skyrybos kopiją į gemini-app/references/vlkk-skyryba.md.",
    )
    args = parser.parse_args()

    try:
        if args.only in ("skyryba", "all"):
            sync_skyryba(gemini_copy=args.gemini_copy)
        if args.only in ("rasyba", "all"):
            sync_rasyba()
    except Exception as exc:
        print(f"[KLAIDA] {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
