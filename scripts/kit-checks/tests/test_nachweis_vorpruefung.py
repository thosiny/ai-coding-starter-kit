#!/usr/bin/env python3
"""Tests der Nachweis-Vorprüfung (Kit v3.9, B3).

Je Prüfart: ein Normalfall, der grün sein muss, und ein absichtlich roter Fall (Gegenprobe —
ein Prüfskript, das nie rot wird, prüft nichts; Warnung aus T2). Dazu: fehlende Quelldatei
ergibt „nicht prüfbar" und Exit 1, nie „in Ordnung" (D14).
Lauf: python3 scripts/kit-checks/tests/test_nachweis_vorpruefung.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKRIPT = Path(__file__).resolve().parents[1] / "nachweis_vorpruefung.py"

VORLAGE = """# Arbeitsplan <Mx>

## 0 Entscheidungspaket Start Mx (Pflicht)
## 1 Ziel und Umfang (Pflicht)
## 1a Team-Aufstellung — wer arbeitet (Pflicht)
## 2 Team und Reihenfolge (Pflicht)
## 9 Freiwilliges
"""

GESUND = {
    "docs/requirements.md": """# Anforderungen
| ID | Anforderung | Quelle | Feature | Entscheidung |
|---|---|---|---|---|
| REQ-F-01 | Eins | x | PROJ-1 | Abnahme M1 |
| REQ-F-02 | Zwei | x | PROJ-1 | Abnahme M1 |
| REQ-F-03 | Drei | x | PROJ-1 | nach POC |
""",
    "features/INDEX.md": """# Feature Index
| ID | Epic | Feature | Meilenstein | Status | Spec |
|----|------|---------|-------------|--------|------|
| PROJ-1 | EPIC-1 | Erstes | M1 | In Progress | [Spec](PROJ-1-erstes.md) |
| PROJ-2 | EPIC-1 | Zweites | M2 | Planned | [Spec](PROJ-2-zweites.md) |
""",
    "features/PROJ-1-erstes.md": """# PROJ-1: Erstes

## Status: In Progress

### Paket PKT-1: Kern
- **Story-ID:** PROJ-1/PKT-1
- **Story:** Als Kundin möchte ich etwas, um etwas.
- **Anforderungen:** REQ-F-01, REQ-F-02

### PKT-1 (Umsetzungsnotiz 19.12.)
- gebaut
""",
    "features/PROJ-2-zweites.md": "# PROJ-2\n\n## Status: Planned\n",
    "docs/tests/PROJ-1-tests.md": """# Tests PROJ-1

### TC-1-01 — Normalfall
- **Story:** PROJ-1/PKT-1 · **Anforderungen:** REQ-F-01 · **Kriterium:** AC1
- **Spur:** M · skriptfähig
- **Status:** bestanden (19.12.2026)

### TC-1-02 — Fehlerfall
- **Story:** PROJ-1/PKT-1 · **Anforderungen:** REQ-F-02 · **Kriterium:** AC2
- **Spur:** M · skriptfähig
- **Status:** gefallen → BUG-01
""",
    "docs/Bug-Tracker.md": """# Bug-Tracker
| BUG | Feature | Testfall | Status |
|---|---|---|---|
| BUG-01 | PROJ-1 | TC-1-02 | VERSCHOBEN (19.12.2026, vom Menschen freigegeben) |
| BUG-02 | PROJ-2 | TC-2-01 | offen |
""",
    "docs/Kuerzel-Legende.md": """# Kürzel-Legende
| KÜRZEL | Klartext-Name | Eine-Satz-Erklärung |
|---|---|---|
| PROJ-n | Feature | x |
| PKT-n | Paket | x |
| EPIC-n | Epic | x |
| REQ-… | Anforderung | x |
| TC-n-m | Testfall | x |
| BUG-<xx> | Befund | x |
| M0–M5 | Meilenstein | x |
| CP1 | Checkpoint 1 | x |
| A1, A2, … | Aufgabe | x |
""",
    "docs/plans/M1-Arbeitsplan.md": """# Arbeitsplan M1
## 0 Entscheidungspaket Start M1
## 1 Ziel und Umfang
## 1a Team-Aufstellung
entfällt, weil nur ein Builder.
## 2 Team und Reihenfolge
""",
    "docs/tests/cp1-2026-12-19/bericht.md": "# Bericht CP1\nLauf https://github.com/o/r/actions/runs/12345678 — Runde 1\n",
    "docs/Kosten-Kompendium.md": "| Datum | Lauf | Betrag |\n|---|---|---|\n| 19.12.2026 | CP1 Lauf 12345678 | 0,10 USD |\n",
    "docs/Mensch-Aufgaben.md": """# Aufgaben
| Nr | Aufgabe | Wozu | Bis | Aufwand | Status | Kommentar |
|---|---|---|---|---|---|---|
| A1 | Schlüssel im Dashboard eintragen (Link …) | Anbindung | 20.12. | 3 Min. | offen | |
| A2 | Bitte schau nach, wie viel Guthaben da ist | Budget | — | 2 Min. | erledigt (18.12.) | |
""",
}


class Mini(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        for rel, text in GESUND.items():
            self.schreibe(rel, text)
        self.schreibe(".claude/skills/product-manager/references/arbeitsplan-template.md", VORLAGE)

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def schreibe(self, rel, text):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def ersetze(self, rel, alt, neu):
        p = self.dir / rel
        t = p.read_text(encoding="utf-8")
        self.assertIn(alt, t, f"Testaufbau: '{alt}' fehlt in {rel}")
        p.write_text(t.replace(alt, neu), encoding="utf-8")

    def lauf(self, *extra, ms="M1"):
        out = self.dir / "out.md"
        args = [sys.executable, str(SKRIPT), "--root", str(self.dir), "--out", str(out), "--date", "2026-12-19"]
        if ms:
            args += ["--milestone", ms]
        r = subprocess.run(args + list(extra), capture_output=True, text=True, timeout=60)
        return r.returncode, out.read_text(encoding="utf-8") if out.exists() else r.stderr

    # --- Normalfall --------------------------------------------------------------------------
    def test_normalfall_gruen(self):
        code, text = self.lauf()
        self.assertEqual(code, 0, text)
        self.assertIn("Ergebnis: GRÜN", text)
        self.assertIn("Worum es hier geht", text)  # K2-Kopf
        # Gegenprobe der Zählung: es wurde wirklich etwas geprüft
        for pa in ("NUMMERNKETTE", "STATUS", "KUERZEL", "ARBEITSPLAN", "MESSSTAND", "AUFGABEN"):
            zeile = [z for z in text.splitlines() if z.startswith(f"| {pa} |")][0]
            self.assertNotEqual(zeile.split("|")[2].strip(), "0", f"{pa} hat nichts geprüft")

    def test_standard_ausgabepfad(self):
        r = subprocess.run([sys.executable, str(SKRIPT), "--root", str(self.dir), "--milestone", "m1",
                            "--date", "2026-12-19"], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((self.dir / "docs/tests/M1-Vorpruefung-2026-12-19.md").exists())

    # --- (a) Nummernkette ----------------------------------------------------------------------
    def test_rot_unbekannte_anforderung(self):
        self.ersetze("features/PROJ-1-erstes.md", "REQ-F-01, REQ-F-02", "REQ-F-01, REQ-F-02, REQ-F-99")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("REQ-F-99 steht nicht in docs/requirements.md", text)

    def test_rot_story_ohne_anforderungen(self):
        self.ersetze("features/PROJ-1-erstes.md", "- **Anforderungen:** REQ-F-01, REQ-F-02\n", "")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("„**Anforderungen:**\" fehlt", text)

    def test_rot_testfall_ohne_story_und_status(self):
        self.ersetze("docs/tests/PROJ-1-tests.md",
                     "- **Story:** PROJ-1/PKT-1 · **Anforderungen:** REQ-F-01 · **Kriterium:** AC1\n"
                     "- **Spur:** M · skriptfähig\n- **Status:** bestanden (19.12.2026)\n", "")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("TC-1-01: Zeile „**Story:** PROJ-n/PKT-m\" fehlt", text)
        self.assertIn("TC-1-01: Statuszeile", text)

    def test_rot_story_gibt_es_nicht(self):
        self.ersetze("docs/tests/PROJ-1-tests.md", "PROJ-1/PKT-1 · **Anforderungen:** REQ-F-01",
                     "PROJ-1/PKT-7 · **Anforderungen:** REQ-F-01")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("Story PROJ-1/PKT-7 gibt es in keiner Feature-Spec", text)

    def test_rot_anforderung_ohne_story(self):
        self.ersetze("features/PROJ-1-erstes.md", "REQ-F-01, REQ-F-02", "REQ-F-01")
        self.ersetze("docs/tests/PROJ-1-tests.md", "**Anforderungen:** REQ-F-02", "**Anforderungen:** REQ-F-01")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("REQ-F-02 gehört zu PROJ-1", text)
        self.assertNotIn("REQ-F-03", text)  # „nach POC" gehört nicht zu M1

    def test_bereich_in_anforderungen_wird_aufgeloest(self):
        self.ersetze("features/PROJ-1-erstes.md", "REQ-F-01, REQ-F-02", "REQ-F-01 … F-02")
        code, text = self.lauf()
        self.assertEqual(code, 0, text)

    # --- (b) Befunde und Status ----------------------------------------------------------------
    def test_rot_gefallen_ohne_trackereintrag(self):
        self.ersetze("docs/tests/PROJ-1-tests.md", "gefallen → BUG-01", "gefallen → BUG-07")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("BUG-07 steht nicht im Bug-Tracker", text)

    def test_rot_offener_befund_im_meilenstein(self):
        self.ersetze("docs/Bug-Tracker.md", "VERSCHOBEN (19.12.2026, vom Menschen freigegeben)", "offen")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("BUG-01 ist offen", text)
        self.assertNotIn("BUG-02 ist offen", text)  # gehört zu M2

    def test_rot_testfall_gefallen_aber_befund_behoben(self):
        self.ersetze("docs/Bug-Tracker.md", "VERSCHOBEN (19.12.2026, vom Menschen freigegeben)", "behoben 19.12.2026")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("noch „gefallen\", aber BUG-01", text)

    def test_rot_status_spec_ungleich_index(self):
        self.ersetze("features/PROJ-1-erstes.md", "## Status: In Progress", "## Status: Approved")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("Spec-Kopf „Approved\" ≠ INDEX „In Progress\"", text)

    def test_rot_trackerzeile_mit_fehlender_spalte(self):
        self.ersetze("docs/Bug-Tracker.md", "| BUG-01 | PROJ-1 | TC-1-02 | VERSCHOBEN (19.12.2026, vom Menschen freigegeben) |",
                     "| BUG-01 | PROJ-1 | TC-1-02 |")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("Status nicht lesbar", text)

    # --- (c) Kürzel ----------------------------------------------------------------------------
    def test_rot_kuerzel_nicht_in_legende(self):
        self.schreibe("docs/notiz.md", "CP7 wurde gestartet, D5 offen.\n")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("Kürzel CP7", text)
        self.assertIn("Kürzel D5", text)
        self.assertIn("`docs/notiz.md:1`", text)

    def test_kuerzel_bereich_und_familie_decken_ab(self):
        self.schreibe("docs/notiz.md", "M3 und PROJ-17, BUG-55, A14 und TC-3-04.\n```\nCP9 im Code\n```\n")
        code, text = self.lauf()
        self.assertEqual(code, 0, text)

    # --- (d) Arbeitsplan -----------------------------------------------------------------------
    def test_rot_pflichtabschnitt_fehlt_und_umbenannt(self):
        self.ersetze("docs/plans/M1-Arbeitsplan.md", "## 1a Team-Aufstellung\nentfällt, weil nur ein Builder.\n", "")
        self.ersetze("docs/plans/M1-Arbeitsplan.md", "## 2 Team und Reihenfolge", "## 2 Abhängigkeiten")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("„1a Team-Aufstellung — wer arbeitet (Pflicht)\" fehlt", text)
        self.assertIn("unter 2 steht „Abhängigkeiten\"", text)
        self.assertNotIn("9 Freiwilliges", text)

    def test_arbeitsplan_fehlt_ist_nicht_pruefbar(self):
        (self.dir / "docs/plans/M1-Arbeitsplan.md").unlink()
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertRegex(text, r"nicht prüfbar \| ARBEITSPLAN .*M1-Arbeitsplan.md fehlt")

    def test_vorlage_ohne_pflicht_ist_nicht_pruefbar(self):
        leer = self.dir / "leer.md"
        leer.write_text("# Vorlage\n## 1 Ziel\n", encoding="utf-8")
        code, text = self.lauf("--template", str(leer))
        self.assertEqual(code, 1)
        self.assertIn("keine Arbeitsplan-Vorlage", text)

    # --- (e) Messstand -------------------------------------------------------------------------
    def test_rot_prueflauf_ohne_messstand(self):
        self.ersetze("docs/Kosten-Kompendium.md", "12345678", "99999999")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("Prüflauf 12345678 hat keine Messstand-Zeile", text)

    def test_prueflauf_aus_testfall_zeile(self):
        self.ersetze("docs/tests/PROJ-1-tests.md", "bestanden (19.12.2026)", "bestanden (19.12.2026, CP1, Lauf 87654321)")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("Prüflauf 87654321", text)

    def test_ci_lauf_ist_kein_prueflauf(self):
        self.ersetze("docs/tests/PROJ-1-tests.md", "bestanden (19.12.2026)", "bestanden (19.12.2026, CI-Lauf 87654321)")
        code, text = self.lauf()
        self.assertEqual(code, 0, text)

    # --- (f) Aufgaben --------------------------------------------------------------------------
    def test_rot_offene_aufgabe_mit_suchauftrag_und_ohne_frist(self):
        self.ersetze("docs/Mensch-Aufgaben.md", "| erledigt (18.12.) |", "| offen |")
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("A2: Such-Auftrag „schau nach\"", text)
        self.assertIn("A2: Frist (Bis) fehlt", text)

    # --- D14: fehlende Quelle -------------------------------------------------------------------
    def test_fehlende_quelldateien_sind_nicht_pruefbar(self):
        for rel in ("docs/requirements.md", "docs/Bug-Tracker.md", "docs/Kuerzel-Legende.md",
                    "docs/Mensch-Aufgaben.md", "docs/Kosten-Kompendium.md"):
            (self.dir / rel).unlink()
            code, text = self.lauf()
            self.assertEqual(code, 1, f"{rel} fehlt, Ergebnis trotzdem grün")
            self.assertIn("nicht prüfbar", text)
            self.assertNotIn("Ergebnis: GRÜN", text)
            self.schreibe(rel, GESUND[rel])

    def test_index_fehlt_ist_nicht_pruefbar(self):
        (self.dir / "features/INDEX.md").unlink()
        code, text = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("features/INDEX.md fehlt", text)

    def test_meilenstein_ohne_features_ist_nicht_pruefbar(self):
        code, text = self.lauf(ms="M9")
        self.assertEqual(code, 1)
        self.assertIn("kein Feature trägt M9", text)

    def test_falscher_meilenstein_aufruf(self):
        code, _ = self.lauf(ms="Sprint3")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
