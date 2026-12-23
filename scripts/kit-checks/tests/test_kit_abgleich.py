#!/usr/bin/env python3
"""Tests des Kit-Abgleichs (Kit v3.11). Lauf: python3 scripts/kit-checks/tests/test_kit_abgleich.py"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kit_abgleich as ka  # noqa: E402

KIT = {
    ".claude/KIT_VERSION": "9.9\n",
    ".claude/rules/a.md": "Regel",
    "docs/templates/v.md": "Vorlage",
    "profiles/dialog/PROFIL.md": "| Datei | Ziel | Inhalt |\n|---|---|---|\n| `rules/d.md` | `.claude/rules/d.md` | x |\n",
    "profiles/dialog/rules/d.md": "Dialog",
}
PROJEKT = {
    ".claude/KIT_VERSION": "9.9\n",
    ".claude/rules/a.md": "Regel",
    ".claude/rules/d.md": "Dialog",
    "docs/templates/v.md": "Vorlage",
    "CLAUDE.md": "Profile: dialog\n",
}


def befunde(projekt, kit=KIT):
    with tempfile.TemporaryDirectory() as d:
        for name, dateien in (("kit", kit), ("projekt", projekt)):
            for pfad, text in dateien.items():
                f = Path(d, name, pfad)
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(text, encoding="utf-8")
        return ka.vergleiche(Path(d, "kit"), Path(d, "projekt"))


class Abgleich(unittest.TestCase):
    def test_gleich(self):
        self.assertEqual(befunde(PROJEKT), [])

    def test_gegenproben(self):
        self.assertEqual(befunde({**PROJEKT, ".claude/KIT_VERSION": "9.8"}), ["Kit-Stand im Projekt: 9.8, im Kit: 9.9"])
        self.assertEqual(befunde({**PROJEKT, ".claude/rules/a.md": "alt"}), ["anders: .claude/rules/a.md"])
        self.assertEqual(befunde({k: v for k, v in PROJEKT.items() if k != ".claude/rules/d.md"}), ["fehlt: .claude/rules/d.md"])

    def test_begruendete_abweichung(self):
        p = {**PROJEKT, ".claude/rules/a.md": "eigen"}
        zeile = "| Datei | Grund |\n|---|---|\n| `.claude/rules/a.md` | {} |\n"
        self.assertEqual(befunde({**p, "docs/Kit-Abweichungen.md": zeile.format("Telefon")}), [])
        self.assertEqual(befunde({**p, "docs/Kit-Abweichungen.md": zeile.format("")}), ["anders: .claude/rules/a.md"])

    def test_nicht_pruefbar(self):
        self.assertIn("nicht prüfbar", befunde({**PROJEKT, "CLAUDE.md": "ohne"})[0])
        self.assertIn("nicht prüfbar", befunde(PROJEKT, {k: v for k, v in KIT.items() if "VERSION" not in k})[0])


if __name__ == "__main__":
    unittest.main()
