#!/usr/bin/env python3
"""Lokali VLKK taisyklių, konsoliduotų nuorodų ir vartotojo žodyno paieška."""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent.parent
RESOURCES_DIR = SKILL_DIR / "resources"
REFERENCES_DIR = SKILL_DIR / "references"
CUSTOM_DIR = REPO_ROOT / "custom"

PAGE_COMMENT_RE = re.compile(r"^<!--\s*page:\s*(\d+)\s*-->$")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+)$")


def strip_diacritics(text: str) -> str:
    """Pašalina lietuviškus ir kitus diakritinius ženklus palyginimui."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def get_source_files(source: str) -> list[tuple[str, Path]]:
    """Grąžina (šaltinio_etiketė, kelias) sąrašą pagal pasirinktą --source."""
    files: list[tuple[str, Path]] = []
    if source in ("custom", "all"):
        if CUSTOM_DIR.exists():
            for p in sorted(CUSTOM_DIR.glob("*.local.md")):
                files.append((f"custom:{p.name}", p))
    if source in ("glossary", "all"):
        p = REFERENCES_DIR / "glossary.md"
        if p.exists():
            files.append(("glossary", p))
    if source in ("references", "all"):
        if REFERENCES_DIR.exists():
            for p in sorted(REFERENCES_DIR.glob("*.md")):
                if source == "all" and p.name == "glossary.md":
                    continue
                files.append((f"ref:{p.name}", p))
    if source in ("skyryba", "all"):
        p = RESOURCES_DIR / "vlkk-skyryba.md"
        if p.exists():
            files.append(("skyryba", p))
    if source in ("rasyba", "all"):
        p = RESOURCES_DIR / "vlkk-rasyba.md"
        if p.exists():
            files.append(("rasyba", p))
    return files


def list_sections(files: list[tuple[str, Path]]) -> int:
    """Išveda visų pasirinktų šaltinių Markdown antraštes."""
    found = 0
    for label, path in files:
        lines = path.read_text(encoding="utf-8").splitlines()
        print(f"=== {label} ({path.name}) ===")
        current_page: str | None = None
        for idx, line in enumerate(lines, start=1):
            pm = PAGE_COMMENT_RE.match(line.strip())
            if pm:
                current_page = pm.group(1)
                continue
            hm = HEADING_RE.match(line)
            if hm:
                level = len(hm.group(1))
                indent = "  " * (level - 1)
                page_info = f" [p. {current_page}]" if current_page else ""
                print(f"{indent}{hm.group(1)} {hm.group(2)}{page_info} (L{idx})")
                found += 1
        print()
    return 0 if found > 0 else 1


def find_section(files: list[tuple[str, Path]], section: str, max_lines: int) -> int:
    """Randa konkretų skyrių ar punktą (pvz., 9.1, 8.5, IV)."""
    sec_norm = section.strip().rstrip(".")
    sec_escaped = re.escape(sec_norm)
    sec_pattern = re.compile(
        rf"^(#{{1,4}})\s+{sec_escaped}(?:\.(?!\d)|\s|$)(.*)$",
        re.IGNORECASE,
    )

    matches_printed = 0
    for label, path in files:
        lines = path.read_text(encoding="utf-8").splitlines()
        current_page: str | None = None
        i = 0
        while i < len(lines):
            line = lines[i]
            pm = PAGE_COMMENT_RE.match(line.strip())
            if pm:
                current_page = pm.group(1)
                i += 1
                continue

            m = sec_pattern.match(line)
            if m:
                heading_level = len(m.group(1))
                start_page = current_page
                block: list[str] = [line]
                j = i + 1
                while j < len(lines):
                    nxt = lines[j]
                    if PAGE_COMMENT_RE.match(nxt.strip()):
                        j += 1
                        continue
                    hm = HEADING_RE.match(nxt)
                    if hm and len(hm.group(1)) <= heading_level:
                        break
                    block.append(nxt)
                    j += 1

                while block and not block[-1].strip():
                    block.pop()

                page_info = f" | p. {start_page}" if start_page else ""
                print(f"=== {label}: {path.name} (L{i + 1}{page_info}) ===")
                if len(block) > max_lines:
                    for b in block[:max_lines]:
                        print(b)
                    print(f"... [sutrumpinta: išvesta {max_lines} iš {len(block)} eilučių; naudokite --max-lines]")
                else:
                    for b in block:
                        print(b)
                print()
                matches_printed += 1
                i = j
                continue
            i += 1

    if matches_printed == 0:
        print(f"Skyrius arba punktas '{section}' nerastas.", file=sys.stderr)
        return 1
    return 0


def search_query(
    files: list[tuple[str, Path]],
    query: str,
    max_hits: int,
    context: int,
) -> int:
    """Ieško frazės ar visų užklausos žodžių su kontekstu ir diakritikų fallback."""
    tokens = [t for t in query.strip().split() if t]
    if not tokens:
        print("Tuščia paieškos užklausa.", file=sys.stderr)
        return 1

    def run_pass(ignore_diacritics: bool) -> list[tuple[str, Path, int, str | None, str | None, list[str]]]:
        hits: list[tuple[str, Path, int, str | None, str | None, list[str]]] = []
        q_norm = strip_diacritics(query.lower()) if ignore_diacritics else query.lower()
        t_norms = [strip_diacritics(t.lower()) if ignore_diacritics else t.lower() for t in tokens]

        for label, path in files:
            lines = path.read_text(encoding="utf-8").splitlines()
            current_heading: str | None = None
            current_page: str | None = None
            last_hit_end = -1

            for idx, line in enumerate(lines):
                stripped = line.strip()
                pm = PAGE_COMMENT_RE.match(stripped)
                if pm:
                    current_page = pm.group(1)
                    continue
                hm = HEADING_RE.match(line)
                if hm:
                    current_heading = f"{hm.group(1)} {hm.group(2)}"

                if idx <= last_hit_end:
                    continue

                hay = strip_diacritics(line.lower()) if ignore_diacritics else line.lower()
                matched = (q_norm in hay) or all(tok in hay for tok in t_norms)
                if matched:
                    start = max(0, idx - context)
                    end = min(len(lines), idx + context + 1)
                    snippet = [
                        f"{k + 1:>5}: {lines[k]}"
                        for k in range(start, end)
                        if not PAGE_COMMENT_RE.match(lines[k].strip())
                    ]
                    hits.append((label, path, idx + 1, current_page, current_heading, snippet))
                    last_hit_end = idx + context
                    if len(hits) >= max_hits:
                        return hits
        return hits

    hits = run_pass(ignore_diacritics=False)
    used_fallback = False
    if not hits:
        hits = run_pass(ignore_diacritics=True)
        used_fallback = bool(hits)

    if not hits:
        print(f"Pagal užklausą '{query}' nieko nerasta.")
        return 1

    if used_fallback:
        print(f"[Pastaba: tiksli paieška nieko nerado, parodyti rezultatai be diakritikų: '{query}']\n")

    for label, path, line_no, page, heading, snippet in hits:
        loc_parts = [f"L{line_no}"]
        if page:
            loc_parts.append(f"p. {page}")
        if heading:
            loc_parts.append(heading)
        print(f"--- {label} ({path.name}) | {' | '.join(loc_parts)} ---")
        for s in snippet:
            print(s)
        print()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lokali VLKK taisyklių, konsoliduotų gidų ir terminų žodyno paieška."
    )
    parser.add_argument(
        "--source",
        choices=["all", "custom", "glossary", "references", "skyryba", "rasyba"],
        default="all",
        help="Kurie šaltiniai tikrinami (numatyta: all).",
    )
    parser.add_argument("--query", "-q", help="Paieškos frazė arba žodžiai.")
    parser.add_argument("--section", "-s", help="Tikslus skyriaus ar punkto numeris (pvz., 9.1, 8.5).")
    parser.add_argument("--list-sections", action="store_true", help="Išvesti skyrių/antraščių sąrašą.")
    parser.add_argument("--max-hits", type=int, default=5, help="Maksimalus rezultatų skaičius (numatyta: 5).")
    parser.add_argument("--context", type=int, default=5, help="Konteksto eilučių skaičius (numatyta: 5).")
    parser.add_argument("--max-lines", type=int, default=80, help="Maksimalus eilučių skaičius --section išvestyje.")

    args = parser.parse_args()
    files = get_source_files(args.source)
    if not files:
        if args.source in ("skyryba", "rasyba"):
            print(
                f"Šaltinis '{args.source}' dar nesugeneruotas. Paleiskite:\n"
                f"  python {SKILL_DIR / 'scripts' / 'sync_vlkk.py'} --only {args.source}",
                file=sys.stderr,
            )
        else:
            print(f"Nerasta šaltinių failų pasirinkimui '{args.source}'.", file=sys.stderr)
        return 1

    if args.list_sections:
        return list_sections(files)
    if args.section:
        return find_section(files, args.section, args.max_lines)
    if args.query:
        return search_query(files, args.query, args.max_hits, args.context)

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
