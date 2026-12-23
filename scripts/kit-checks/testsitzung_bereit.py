#!/usr/bin/env python3
"""Sperre vor und nach jeder Testsitzung mit dem Menschen (Kit v3.11, Testregel T13).

Vor der Sitzung (Standard): Der Testplan ist erst übergabefähig, wenn
  - eine vollständige Test-Adresse und der Vermerk „Lauftag geprüft" oder „feste Bezugszeit" darin stehen (T3),
  - das Soll vom Menschen freigegeben ist („**Freigabe Soll:** <wer>, <Datum Uhrzeit>"),
  - jeder Testfall Anforderungen, „Dann (Soll)", „Darf nicht", „Soll im System" und eine bestandene Vorabprüfung hat,
  - jede genannte Anforderung in docs/requirements.md steht und freigegeben ist.
Nach der Sitzung (--abschluss): jede Protokollzeile ist bewertet; jede nicht bestandene Zeile hat Learning und Ziel im Repo.

Grundsatz: Fehlt eine Quelle, heißt das „nicht prüfbar", nie „in Ordnung" (Exit 1).
Grenze: Das Skript prüft, ob ein Soll da ist, nicht ob es fachlich stimmt.

Aufruf: python3 scripts/kit-checks/testsitzung_bereit.py docs/tests/Testplan-Sitzung-1.md [--root .] [--abschluss]
Exit: 0 = bereit · 1 = nicht bereit · 2 = Aufruffehler. Nur Python-Standardbibliothek.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQ = re.compile(r"\bREQ-[A-Z0-9]+-\d+\b")
FALL = re.compile(r"^###\s+.*\b(TC-\d+-\d+)\b.*$", re.M)
DATUM = r"\d{1,2}\.\d{1,2}\.\d{4}"
NICHT_FREI = re.compile(r"freigabe[^|]*offen|entwurf|zu bestätigen|rückfragen[^|]*offen", re.I)


def feld(text: str, name: str) -> str:
    """Inhalt hinter „**Name:**" (auch „**Name am …:**") bis zum Zeilenende oder zum nächsten „ · **"."""
    m = re.search(rf"\*\*{re.escape(name)}[^*\n]*:\*\*\s*(.*?)(?=\s·\s\*\*|\n|$)", text)
    return m.group(1).strip() if m else ""


def anforderungen(root: Path) -> dict[str, str] | None:
    datei = root / "docs" / "requirements.md"
    if not datei.is_file():
        return None
    zeilen = {}
    for zeile in datei.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(REQ-[A-Z0-9]+-\d+)\s*\|", zeile)
        if m:
            zeilen[m.group(1)] = zeile.strip().strip("|").split("|")[-1].strip()
    return zeilen


def soll_gefuellt(block: str) -> bool:
    """Tabelle mit Spalte „Dann (Soll)" (jede Zeile gefüllt) oder Liste unter „**Dann (Soll):**" ohne Platzhalter."""
    zeilen = block.splitlines()
    kopf = next((i for i, z in enumerate(zeilen) if z.startswith("|") and "Dann (Soll)" in z), None)
    if kopf is not None:
        spalte = [s.strip() for s in zeilen[kopf].strip().strip("|").split("|")].index("Dann (Soll)")
        inhalt = []
        for z in zeilen[kopf + 2 :]:
            if not z.startswith("|"):
                break
            inhalt.append([s.strip() for s in z.strip()[1:-1].split("|")])
        return bool(inhalt) and all(len(z) > spalte and z[spalte] for z in inhalt)
    m = re.search(r"\*\*Dann \(Soll\):\*\*[^\n]*\n((?:\s*- .+\n?)+)", block)
    return bool(m and "<" not in m.group(1))


def pruefe_bereit(plan: str, reqs: dict[str, str] | None) -> list[str]:
    fehler = []
    if not re.search(r"https://[^\s<>)|]+", plan):
        fehler.append("Testplan: vollständige Test-Adresse (https://…) fehlt")
    if not re.search(r"Lauftag geprüft|feste Bezugszeit", plan, re.I):
        fehler.append("Testplan: Vermerk „Lauftag geprüft“ oder „feste Bezugszeit“ fehlt")
    if not re.search(DATUM, feld(plan, "Freigabe Soll")):
        fehler.append("Testplan: „**Freigabe Soll:**“ mit Datum fehlt — der Mensch hat das Soll noch nicht freigegeben")
    if reqs is None:
        fehler.append("nicht prüfbar: docs/requirements.md fehlt")
    treffer = list(FALL.finditer(plan))
    if not treffer:
        fehler.append("nicht prüfbar: kein Testfall im Format „### … (TC-<n>-<lfd>)“ gefunden")
    for i, m in enumerate(treffer):
        ende = treffer[i + 1].start() if i + 1 < len(treffer) else len(plan)
        block = re.split(r"^##\s", plan[m.end() : ende], maxsplit=1, flags=re.M)[0]
        tc = m.group(1)
        genannt = REQ.findall(feld(block, "Anforderungen"))
        if not genannt:
            fehler.append(f"{tc}: keine Anforderung genannt (T1)")
        for req in genannt if reqs is not None else []:
            if req not in reqs:
                fehler.append(f"{tc}: {req} steht nicht in docs/requirements.md")
            elif NICHT_FREI.search(reqs[req]):
                fehler.append(f"{tc}: {req} ist nicht freigegeben („{reqs[req]}“)")
        if not soll_gefuellt(block):
            fehler.append(f"{tc}: „Dann (Soll)“ fehlt oder ist unvollständig")
        for name in ("Darf nicht", "Soll im System"):
            if not feld(block, name):
                fehler.append(f"{tc}: „{name}“ fehlt")
        if not re.match(rf"\W*bestanden\b.*{DATUM}", feld(block, "Vorabprüfung"), re.I):
            fehler.append(f"{tc}: Vorabprüfung nicht bestanden („{feld(block, 'Vorabprüfung') or 'fehlt'}“)")
    return fehler


def pruefe_abschluss(plan: str) -> list[str]:
    zeilen = plan.splitlines()
    kopf = next((i for i, z in enumerate(zeilen) if z.startswith("|") and "Bestanden" in z and "Learning" in z), None)
    if kopf is None:
        return ["nicht prüfbar: Protokoll-Tabelle mit den Spalten „Bestanden“ und „Learning“ fehlt"]
    namen = [s.strip() for s in zeilen[kopf].strip().strip("|").split("|")]
    if fehlt := [n for n in ("Testfall", "Ist-Ergebnis", "Bestanden", "Learning", "Fließt ein in") if n not in namen]:
        return [f"nicht prüfbar: Protokoll-Spalte fehlt: {', '.join(fehlt)}"]
    fehler, gelesen = [], 0
    for zeile in zeilen[kopf + 2 :]:
        if not zeile.startswith("|"):
            break
        gelesen += 1
        werte = dict(zip(namen, [s.strip() for s in zeile.strip()[1:-1].split("|")]))
        wer = f"{werte['Testfall']} {werte.get('Ansatz', '')}".strip()
        urteil = werte["Bestanden"].lower()
        if urteil not in ("ja", "nein"):
            fehler.append(f"{wer}: „Bestanden“ ist weder ja noch nein")
        if not werte["Ist-Ergebnis"]:
            fehler.append(f"{wer}: Ist-Ergebnis fehlt")
        if urteil == "nein":
            fehler += [f"{wer}: nicht bestanden, aber „{n}“ ist leer" for n in ("Learning", "Fließt ein in") if not werte[n]]
    return fehler or ([] if gelesen else ["nicht prüfbar: Protokoll ist leer"])


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Sperre vor und nach einer Testsitzung mit dem Menschen (T13)")
    p.add_argument("testplan", type=Path)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--abschluss", action="store_true")
    a = p.parse_args(argv)
    if not a.testplan.is_file():
        print(f"Aufruffehler: {a.testplan} gibt es nicht", file=sys.stderr)
        return 2
    plan = a.testplan.read_text(encoding="utf-8")
    fehler = pruefe_abschluss(plan) if a.abschluss else pruefe_bereit(plan, anforderungen(a.root))
    was = "Abschluss" if a.abschluss else "Testsitzung"
    if fehler:
        print(f"{was}: NICHT BEREIT — {len(fehler)} Punkt(e)")
        print("\n".join(f"- {f}" for f in fehler))
        return 1
    print(f"{was}: BEREIT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
