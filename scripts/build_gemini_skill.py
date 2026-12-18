#!/usr/bin/env python3
"""Sugeneruoja Gemini aplikacijai (Skills) paruoštą paketą ir .zip archyvą."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
ANTIGRAVITY_SKILL_MD = REPO_ROOT / "skills" / "lithuanian-docs" / "SKILL.md"
REFERENCES_DIR = REPO_ROOT / "skills" / "lithuanian-docs" / "references"
TEMPLATE_PATH = REPO_ROOT / "templates" / "gemini-app-skill.tmpl.md"
GEMINI_APP_DIR = REPO_ROOT / "gemini-app"
GEMINI_REFS_DIR = GEMINI_APP_DIR / "references"
DIST_DIR = REPO_ROOT / "dist"
ZIP_PATH = DIST_DIR / "lithuanian-docs-gemini-app.zip"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str, label: str) -> tuple[str, str]:
    """Išskiria ir patikrina YAML frontmatter name ir description laukus."""
    lines = text.replace("\r\n", "\n").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{label}: trūksta pradinio YAML frontmatter '---'.")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError(f"{label}: neuždarytas YAML frontmatter '---'.")

    fm_lines = lines[1:end_idx]
    name = ""
    desc_parts: list[str] = []
    in_desc = False
    for line in fm_lines:
        if line.startswith("name:"):
            in_desc = False
            name = line.split(":", 1)[1].strip().strip('"').strip("'")
        elif line.startswith("description:"):
            val = line.split(":", 1)[1].strip()
            if val in (">-", ">", "|-", "|"):
                in_desc = True
            else:
                in_desc = False
                desc_parts.append(val.strip('"').strip("'"))
        elif in_desc and (line.startswith(" ") or line.startswith("\t")):
            desc_parts.append(line.strip())
        else:
            in_desc = False

    description = " ".join(p for p in desc_parts if p).strip()
    if not name or len(name) > 64 or not NAME_RE.match(name):
        raise ValueError(
            f"{label}: netinkamas 'name' ('{name}') – turi būti ≤ 64 simb., [a-z0-9-]."
        )
    if not description or len(description) > 1024:
        raise ValueError(
            f"{label}: netinkamas 'description' ilgis ({len(description)} simb., maks. 1024)."
        )
    return name, description


def build_outputs() -> dict[Path, str]:
    """Paruošia visų generuojamų Gemini App Skill failų turinį."""
    outputs: dict[Path, str] = {}

    ag_text = ANTIGRAVITY_SKILL_MD.read_text(encoding="utf-8")
    parse_frontmatter(ag_text, "skills/lithuanian-docs/SKILL.md")

    tmpl_text = TEMPLATE_PATH.read_text(encoding="utf-8").rstrip() + "\n"
    parse_frontmatter(tmpl_text, "templates/gemini-app-skill.tmpl.md")
    outputs[GEMINI_APP_DIR / "SKILL.md"] = tmpl_text

    for src_path in sorted(REFERENCES_DIR.glob("*.md")):
        content = src_path.read_text(encoding="utf-8").rstrip() + "\n"
        outputs[GEMINI_REFS_DIR / src_path.name] = content

    return outputs


def check_outputs(expected: dict[Path, str]) -> int:
    """Patikrina, ar diske esantys gemini-app/ failai atitinka šaltinį ir ribas."""
    drifted: list[Path] = []
    for path, content in expected.items():
        if not path.exists():
            drifted.append(path)
            continue
        actual = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        norm_expected = content.replace("\r\n", "\n")
        if actual != norm_expected:
            drifted.append(path)

    if drifted:
        print("[FAIL] Šie gemini-app/ failai neatitinka šaltinio:", file=sys.stderr)
        for p in drifted:
            print(f"  - {p.relative_to(REPO_ROOT)}", file=sys.stderr)
        print("Paleiskite: python scripts/build_gemini_skill.py", file=sys.stderr)
        return 1

    print(f"[OK] Visi {len(expected)} gemini-app/ failai sinchronizuoti ir atitinka frontmatter ribas.")
    return 0


def write_outputs(expected: dict[Path, str]) -> None:
    """Išsaugo sugeneruotus failus į gemini-app/."""
    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"[BUILT] {path.relative_to(REPO_ROOT)} ({path.stat().st_size} B)")


def write_zip(expected: dict[Path, str]) -> Path:
    """Sukuria švarų .zip archyvą Gemini aplikacijos įkėlimui (SKILL.md tiesiai šaknyje)."""
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(expected):
            rel = path.relative_to(GEMINI_APP_DIR)
            zf.write(path, arcname=str(rel).replace("\\", "/"))
    print(f"[ZIP] {ZIP_PATH.relative_to(REPO_ROOT)} ({ZIP_PATH.stat().st_size} B)")
    return ZIP_PATH


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sugeneruoja Gemini aplikacijai (Skills) skirtą paketą iš skills/lithuanian-docs/references/."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Tik patikrina, ar gemini-app/ atitinka šaltinį ir YAML ribas (CI režimas).",
    )
    parser.add_argument(
        "--zip",
        action="store_true",
        help="Papildomai sukuria dist/lithuanian-docs-gemini-app.zip įkėlimui į Gemini.",
    )
    args = parser.parse_args()

    try:
        expected = build_outputs()
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    if args.check:
        return check_outputs(expected)

    write_outputs(expected)
    if args.zip:
        write_zip(expected)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
