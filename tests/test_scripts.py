#!/usr/bin/env python3
"""Automatiniai lithuanian-docs-agent repozitorijos testai."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOOKUP_SCRIPT = REPO_ROOT / "skills" / "lithuanian-docs" / "scripts" / "lookup_rule.py"
BUILD_SCRIPT = REPO_ROOT / "scripts" / "build_gemini_skill.py"
ZIP_PATH = REPO_ROOT / "dist" / "lithuanian-docs-gemini-app.zip"


class RepoIntegrityTests(unittest.TestCase):
    def test_manifests_are_valid_json(self) -> None:
        plugin = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "lithuanian-docs-agent")
        self.assertIn("displayName", plugin)
        self.assertIn("suggestedPrompts", plugin)
        self.assertTrue((REPO_ROOT / plugin["logo"]).exists())

        ext = json.loads((REPO_ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(ext["name"], "lithuanian-docs-agent")
        self.assertEqual(ext["skills"], ["./skills"])

    def test_gemini_skill_outputs_in_sync_and_frontmatter_limits(self) -> None:
        res = subprocess.run(
            [sys.executable, str(BUILD_SCRIPT), "--check"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)

    def test_gemini_skill_zip_structure(self) -> None:
        res = subprocess.run(
            [sys.executable, str(BUILD_SCRIPT), "--zip"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        self.assertTrue(ZIP_PATH.exists())
        with zipfile.ZipFile(ZIP_PATH, "r") as zf:
            names = set(zf.namelist())
        self.assertIn("SKILL.md", names)
        expected_refs = {
            "references/repo-and-solutions.md",
            "references/docs-and-audit.md",
            "references/grammar-and-orthography.md",
            "references/glossary.md",
            "references/sources.md",
        }
        self.assertTrue(expected_refs.issubset(names), msg=f"Trūksta references: {expected_refs - names}")
        for name in names:
            self.assertFalse(name.endswith(".py"), msg=f"ZIP neturi turėti .py failų: {name}")
            self.assertFalse(name.endswith(".gitkeep"), msg=f"ZIP neturi turėti .gitkeep: {name}")

    def test_lookup_rule_glossary_and_diacritic_fallback(self) -> None:
        res = subprocess.run(
            [sys.executable, str(LOOKUP_SCRIPT), "--source", "glossary", "--query", "valdytojas"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        self.assertIn("duomenų valdytojas", res.stdout)

        res_ascii = subprocess.run(
            [sys.executable, str(LOOKUP_SCRIPT), "--source", "references", "--query", "vis delto"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res_ascii.returncode, 0, msg=res_ascii.stdout + res_ascii.stderr)
        self.assertIn("vis dėlto", res_ascii.stdout)

    def test_no_private_leaks_or_obsolete_gem_refs(self) -> None:
        forbidden = [
            "agy-harness",
            "Lietuvos bank",
            "m.dovidaitis",
            "setup.ps1",
            "email-triage",
            "jira-gtd",
            "build_gemini_gem.py",
            "gem-instructions.txt",
        ]
        for path in REPO_ROOT.rglob("*"):
            if not path.is_file():
                continue
            rel = str(path.relative_to(REPO_ROOT)).replace("\\", "/")
            if rel.startswith(".git/") or rel.startswith("dist/") or rel == "tests/test_scripts.py":
                continue
            if path.suffix.lower() not in {".md", ".txt", ".json", ".py", ".yml", ".yaml", ".svg"}:
                continue
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, text, msg=f"Rastas neleistinas žymuo '{token}' faile {rel}")


if __name__ == "__main__":
    unittest.main()
