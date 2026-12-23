#!/usr/bin/env python3
"""Vergleicht den Kit-Stand eines Projekts mit dem Kit (Kit v3.11). Aufruf zu jedem Sitzungsstart über /handover.

Geprüft werden Regeln, Skills, Agenten, Hooks, Vorlagen, Prüfskripte und die Dateien der Profile, die das Projekt in der
Zeile „Profile: …" seiner CLAUDE.md einschaltet. Gewollte Unterschiede stehen im Projekt in docs/Kit-Abweichungen.md
(Tabelle: Datei | Grund); ohne Grund zählt die Zeile nicht. Fehlt eine Quelle: „nicht prüfbar", nie „in Ordnung".

Aufruf: python3 scripts/kit-checks/kit_abgleich.py --kit ../ai-coding-starter-kit [--projekt .]
Exit: 0 = gleich oder begründet · 1 = Abweichung oder nicht prüfbar. Nur Python-Standardbibliothek.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KERN = (".claude/rules", ".claude/skills", ".claude/agents", ".claude/hooks", "docs/templates", "scripts/kit-checks")
VERSION = ".claude/KIT_VERSION"


def profile(projekt: Path) -> list[str] | None:
    datei = projekt / "CLAUDE.md"
    m = re.search(r"^Profile:\s*(.+)$", datei.read_text(encoding="utf-8"), re.M) if datei.is_file() else None
    if not m:
        return None
    return [] if m.group(1).startswith("(") else [p.strip() for p in m.group(1).split("#")[0].split(",") if p.strip()]


def erwartete(kit: Path, namen: list[str]) -> dict[str, Path]:
    soll = {}
    for ordner in KERN:
        for f in sorted((kit / ordner).rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                soll[f.relative_to(kit).as_posix()] = f
    for name in namen:
        text = (kit / "profiles" / name / "PROFIL.md").read_text(encoding="utf-8")
        for quelle, ziel in re.findall(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|", text, re.M):
            soll[ziel] = kit / "profiles" / name / quelle
    return soll


def begruendet(projekt: Path) -> set[str]:
    datei = projekt / "docs" / "Kit-Abweichungen.md"
    if not datei.is_file():
        return set()
    zeilen = re.findall(r"^\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|", datei.read_text(encoding="utf-8"), re.M)
    return {pfad for pfad, grund in zeilen if grund.strip()}


def vergleiche(kit: Path, projekt: Path) -> list[str]:
    if not (kit / VERSION).is_file():
        return [f"nicht prüfbar: {VERSION} fehlt im Kit ({kit})"]
    namen = profile(projekt)
    if namen is None:
        return ["nicht prüfbar: Zeile „Profile: …“ fehlt in der CLAUDE.md des Projekts"]
    if fremd := [n for n in namen if not (kit / "profiles" / n / "PROFIL.md").is_file()]:
        return [f"nicht prüfbar: Profil gibt es im Kit nicht: {', '.join(fremd)}"]
    ausnahmen, befunde = begruendet(projekt), []
    hier, dort = projekt / VERSION, (kit / VERSION).read_text(encoding="utf-8").strip()
    stand = hier.read_text(encoding="utf-8").strip() if hier.is_file() else "unbekannt"
    if stand != dort:
        befunde.append(f"Kit-Stand im Projekt: {stand}, im Kit: {dort}")
    for ziel, quelle in erwartete(kit, namen).items():
        if ziel in ausnahmen:
            continue
        datei = projekt / ziel
        if not datei.is_file():
            befunde.append(f"fehlt: {ziel}")
        elif datei.read_bytes() != quelle.read_bytes():
            befunde.append(f"anders: {ziel}")
    return befunde


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Kit-Stand von Projekt und Kit vergleichen")
    p.add_argument("--kit", type=Path, required=True)
    p.add_argument("--projekt", type=Path, default=Path("."))
    a = p.parse_args(argv)
    befunde = vergleiche(a.kit, a.projekt)
    if befunde:
        print(f"Kit-Abgleich: {len(befunde)} Punkt(e)")
        print("\n".join(f"- {b}" for b in befunde))
        return 1
    print("Kit-Abgleich: gleicher Stand, alle Unterschiede begründet")
    return 0


if __name__ == "__main__":
    sys.exit(main())
