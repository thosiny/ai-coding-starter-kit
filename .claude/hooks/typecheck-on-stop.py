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

- Python (Kit v3.10, C6, Profil voice): geänderte `.py`-Dateien → je Ordner mit
  einer `pyproject.toml`, die `[tool.mypy]` enthält, einmal `uv run mypy`. Ordner
  ohne `[tool.mypy]` gelten als „nicht konfiguriert" und werden nicht geprüft.
  Fehlt `uv` oder mypy in der Projektumgebung, meldet der Hook „nicht gelaufen"
  (D14) statt Erfolg. Gleiche Reißleine wie bei TypeScript (gemeinsamer Zähler).
Idee angelehnt an ECC `stop-format-typecheck.js` (MIT, Copyright 2026 Affaan
Mustafa); eigene Umsetzung.
"""
import json
import os
import re
import shutil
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
py_files = [f for f in changed if f.endswith((".py", ".pyi")) and not re.search(r"(^|/)(\.venv|venv|site-packages|\.claude)/", f)]
if not ts_files and not py_files:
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



def mypy_root(rel):
    """Nächster Ordner mit pyproject.toml; nur wenn dort [tool.mypy] steht, wird geprüft."""
    d = os.path.dirname(os.path.join(project, rel))
    while True:
        pp = os.path.join(d, "pyproject.toml")
        if os.path.exists(pp):
            try:
                with open(pp, encoding="utf-8", errors="ignore") as fh:
                    return d if re.search(r"^\[tool\.mypy\]", fh.read(), re.M) else None
            except OSError:
                return None
        if os.path.abspath(d) == os.path.abspath(project) or d == os.path.dirname(d):
            return None
        d = os.path.dirname(d)


py_roots = sorted({r for r in (mypy_root(f) for f in py_files) if r})
uv = shutil.which("uv")
for root in py_roots:
    name = os.path.relpath(root, project) or "."
    if not uv:
        missing.append(f"{name} (Python: uv fehlt — mypy nicht gelaufen)")
        continue
    try:
        r = subprocess.run([uv, "run", "mypy"], cwd=root, capture_output=True, text=True, timeout=TIMEOUT_S)
    except subprocess.TimeoutExpired:
        missing.append(f"{name} (mypy Zeitlimit {TIMEOUT_S} s)")
        continue
    out = r.stdout + r.stderr
    if r.returncode != 0 and not re.search(r"\.pyi?:\d+(:\d+)?: error:", out):
        # uv lief, aber mypy fehlt in der Umgebung oder startete nicht — ungeprüft, nicht bestanden.
        missing.append(f"{name} (mypy startete nicht: {out.strip().splitlines()[-1][:120] if out.strip() else 'ohne Meldung'})")
        continue
    if r.returncode != 0:
        lines = [l for l in out.splitlines() if re.search(r"\.pyi?:\d+(:\d+)?: error:", l)][:15]
        errors.append((f"{name} [mypy]", lines))

note = ""
if missing:
    note = ("Typprüfung NICHT gelaufen für: " + ", ".join(missing) +
            " — Prüfwerkzeug fehlt (TypeScript: npm ci? Python: uv/mypy?) oder Zeitlimit. "
            "Ungeprüft ist nicht bestanden (D14).")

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
              "kein `as any`, kein `@ts-ignore`, kein `# type: ignore`, keine Änderung an tsconfig "
              "oder [tool.mypy].\n" + detail + ("\n" + note if note else ""),
}))
sys.exit(0)
