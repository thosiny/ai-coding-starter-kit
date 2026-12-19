#!/usr/bin/env python3
"""Typprüfung nach jedem Arbeitszug (Stop-Hook) — Kit v3.8.

Zweck: Die Guardrail „Type safety is a gate" wird nicht erst vor dem Hochladen
geprüft, sondern am Ende jedes Arbeitszugs eines Agenten — der Fehler fällt im
selben Zug auf, nicht drei Pakete später.

Verhalten:
- Sucht geänderte TypeScript-Dateien (gegenüber dem letzten Commit, plus neue
  Dateien) und führt für jedes betroffene Projekt (Ordner mit tsconfig.json)
  einmal `tsc --noEmit` aus.
- Fehler → der Agent darf den Zug nicht beenden ({"decision": "block"}) und
  bekommt die ersten Fehlerzeilen zurück.
- Reißleine (2×-Fix-Regel): Nach 2 blockierten Versuchen in Folge in derselben
  Sitzung lässt der Hook den Zug enden und meldet laut, dass eskaliert werden
  muss (stärkeres Modell, Ursache neu bestimmen) — keine Endlosschleife.
- Fehlt TypeScript im Projekt (kein node_modules), meldet der Hook das, statt
  Erfolg vorzutäuschen (D14: ein Prüfmittel ohne Voraussetzung meldet das).

Weitere Sprachen (z. B. Python mit mypy/pyright) werden in CHECKS ergänzt,
sobald ein Projekt sie konfiguriert hat.
Idee angelehnt an ECC `stop-format-typecheck.js` (MIT, Copyright 2026 Affaan
Mustafa); eigene Umsetzung.
"""
import json
import os
import subprocess
import sys

MAX_BLOCKS = 2
TIMEOUT_S = 150


def done(msg: str = ""):
    if msg:
        print(json.dumps({"systemMessage": msg}))
    sys.exit(0)


try:
    data = json.load(sys.stdin)
except Exception:
    done()

project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
session = (data.get("session_id") or "nosession")[:64]
state_dir = os.path.join(project, ".claude", ".cache")
state_file = os.path.join(state_dir, f"typecheck-blocks-{session}")


def git(*args):
    r = subprocess.run(["git", *args], cwd=project, capture_output=True, text=True, timeout=30)
    return r.stdout.splitlines() if r.returncode == 0 else []


changed = set(git("diff", "--name-only", "HEAD")) | set(git("ls-files", "--others", "--exclude-standard"))
ts_files = [f for f in changed if f.endswith((".ts", ".tsx", ".mts", ".cts")) and "node_modules/" not in f]
if not ts_files:
    try:
        os.remove(state_file)
    except OSError:
        pass
    done()


def tsconfig_root(rel):
    d = os.path.dirname(os.path.join(project, rel))
    while True:
        if os.path.exists(os.path.join(d, "tsconfig.json")):
            return d
        if os.path.abspath(d) == os.path.abspath(project) or d == os.path.dirname(d):
            return None
        d = os.path.dirname(d)


roots = sorted({r for r in (tsconfig_root(f) for f in ts_files) if r})
errors, missing = [], []
for root in roots:
    tsc = os.path.join(root, "node_modules", ".bin", "tsc")
    if not os.path.exists(tsc):
        missing.append(os.path.relpath(root, project) or ".")
        continue
    try:
        r = subprocess.run([tsc, "--noEmit", "-p", root], cwd=root, capture_output=True, text=True, timeout=TIMEOUT_S)
    except subprocess.TimeoutExpired:
        missing.append(f"{os.path.relpath(root, project)} (Zeitlimit {TIMEOUT_S} s)")
        continue
    if r.returncode != 0:
        lines = [l for l in (r.stdout + r.stderr).splitlines() if "error" in l][:15]
        errors.append((os.path.relpath(root, project) or ".", lines))

note = ""
if missing:
    note = ("Typprüfung NICHT gelaufen für: " + ", ".join(missing) +
            " — TypeScript fehlt (npm ci?) oder Zeitlimit. Ungeprüft ist nicht bestanden (D14).")

if not errors:
    try:
        os.remove(state_file)
    except OSError:
        pass
    done(note)

os.makedirs(state_dir, exist_ok=True)
try:
    with open(state_file) as fh:
        count = int(fh.read().strip() or 0)
except (OSError, ValueError):
    count = 0

detail = "\n".join(f"[{root}]\n" + "\n".join(lines) for root, lines in errors)
if count >= MAX_BLOCKS:
    try:
        os.remove(state_file)
    except OSError:
        pass
    done("REISSLEINE Typprüfung: nach " + str(MAX_BLOCKS) + " Fix-Versuchen weiterhin Typfehler. "
         "2×-Fix-Regel: an stärkeres Modell eskalieren und Ursache neu bestimmen; dem Menschen melden.\n" + detail)

with open(state_file, "w") as fh:
    fh.write(str(count + 1))
print(json.dumps({
    "decision": "block",
    "reason": "TYPPRÜFUNG fehlgeschlagen (Guardrail 'Type safety is a gate'). Behebe die Ursache — "
              "kein `as any`, kein `@ts-ignore`, keine Änderung an tsconfig.\n" + detail + ("\n" + note if note else ""),
}))
sys.exit(0)
