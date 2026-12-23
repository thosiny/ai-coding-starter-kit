#!/usr/bin/env python3
"""Tests der Testsitzungs-Sperre (Kit v3.11, T13): ein grüner Normalfall, je Prüfung eine rote Gegenprobe.
Lauf: python3 scripts/kit-checks/tests/test_testsitzung_bereit.py"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import testsitzung_bereit as tb  # noqa: E402

REQS = """| ID | Text | Stand |
|---|---|---|
| REQ-A-01 | Etwas | Freigegeben 01.02.2030 |
| REQ-A-02 | Anderes | Entwurf, Freigabe offen |
"""
PLAN = """# Testplan
- **Testseite:** https://example.org/test
- **Bezugszeit:** Lauftag geprüft (01.02.2030)
- **Freigabe Soll:** Mensch, 01.02.2030 10:00

### 1. Kurz (TC-1-01)
**Story:** PROJ-1/PKT-1 · **Spur:** H

**Zuerst:** A · **Anforderungen:** REQ-A-01

| Schritt | Wenn | Dann (Soll) |
|---|---|---|
| 1 | Klick | Liste erscheint |

- **Darf nicht:** Fehlermeldung
- **Soll im System:** 1 Eintrag
- **Vorabprüfung am 01.02.2030:** bestanden (01.02.2030)

## Protokoll

| Testfall | Ansatz | Ist-Ergebnis | Bestanden | Learning | Fließt ein in |
|---|---|---|---|---|---|
| TC-1-01 | A | Liste da | ja | | |
| TC-1-01 | B | leer | nein | Filter fehlt | Code + Test |
"""


def lauf(plan=PLAN, reqs=REQS, *extra):
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "docs").mkdir()
        if reqs is not None:
            (root / "docs/requirements.md").write_text(reqs, encoding="utf-8")
        datei = root / "plan.md"
        datei.write_text(plan, encoding="utf-8")
        aus = io.StringIO()
        with contextlib.redirect_stdout(aus):
            code = tb.main([str(datei), "--root", d, *extra])
        return code, aus.getvalue()


class Bereit(unittest.TestCase):
    def test_normalfall(self):
        self.assertEqual(lauf(), (0, "Testsitzung: BEREIT\n"))

    def test_liste_statt_tabelle(self):
        alt = PLAN[PLAN.index("| Schritt") : PLAN.index("- **Darf nicht")]
        self.assertEqual(lauf(PLAN.replace(alt, "- **Dann (Soll):**\n  - [ ] Liste erscheint\n"))[0], 0)
        self.assertEqual(lauf(PLAN.replace(alt, "- **Dann (Soll):**\n  - [ ] <Ergebnis>\n"))[0], 1)

    def test_gegenproben(self):
        faelle = {
            "Test-Adresse": ("https://example.org/test", "folgt"),
            "Bezugszeit": ("Lauftag geprüft", "offen"),
            "Freigabe Soll": ("Mensch, 01.02.2030 10:00", "offen"),
            "nicht freigegeben": ("REQ-A-01", "REQ-A-02"),
            "steht nicht in": ("REQ-A-01", "REQ-A-99"),
            "keine Anforderung": ("REQ-A-01", "folgt"),
            "Dann (Soll)": ("| Liste erscheint |", "| |"),
            "Darf nicht": ("- **Darf nicht:** Fehlermeldung\n", ""),
            "Soll im System": ("- **Soll im System:** 1 Eintrag\n", ""),
            "Vorabprüfung": ("bestanden (01.02.2030)", "weicht ab (BUG-1)"),
            "kein Testfall": ("(TC-1-01)", ""),
        }
        for meldung, (alt, neu) in faelle.items():
            with self.subTest(meldung):
                code, aus = lauf(PLAN.replace(alt, neu, 1))
                self.assertEqual(code, 1, aus)
                self.assertIn(meldung, aus)

    def test_fehlende_anforderungsliste_ist_nicht_pruefbar(self):
        code, aus = lauf(reqs=None)
        self.assertEqual(code, 1)
        self.assertIn("nicht prüfbar", aus)

    def test_fehlende_datei(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tb.main(["/gibt/es/nicht.md"]), 2)


class Abschluss(unittest.TestCase):
    def test_normalfall(self):
        self.assertEqual(lauf(PLAN, REQS, "--abschluss")[0], 0)

    def test_gegenproben(self):
        for alt, neu in (("| Filter fehlt |", "| |"), ("| Code + Test |", "| |"), ("| ja |", "| |"), ("| leer |", "| |"), ("Learning", "Notiz")):
            with self.subTest(alt):
                self.assertEqual(lauf(PLAN.replace(alt, neu), REQS, "--abschluss")[0], 1)


if __name__ == "__main__":
    unittest.main()
