#!/usr/bin/env python3
"""Konfig-Schutz (PreToolUse-Hook für Edit / Write / MultiEdit) — Kit v3.8.

Zweck: Ein Agent darf die Einstellungen der Prüfwerkzeuge (Lint, Formatierung,
Typprüfung) nicht abschwächen, um eine Fehlermeldung loszuwerden. Das ist die
erzwingbare Form der Guardrail „No masking fixes" (rules/general.md) — eine
Sperre statt einer Bitte im Prompt (D13).

Verhalten:
- Neu anlegen einer solchen Datei ist erlaubt (Projektaufbau, /scaffold).
- Ändern einer bestehenden Datei wird blockiert (Exit 2), außer die Änderung ist
  in `docs/Freigaben-Konfig.md` freigegeben: eine Zeile, die den Dateipfad
  (relativ zum Projekt) enthält. Diese Zeile schreibt ein Agent erst NACH der
  ausdrücklichen Freigabe des Menschen im Chat, mit Datum und Grund — so bleibt
  jede Lockerung nachvollziehbar, und der Quality-Auditor kann sie prüfen.
- `pyproject.toml` ist nur geschützt, soweit die Änderung einen Prüfwerkzeug-
  Abschnitt ([tool.ruff], [tool.mypy], [tool.pyright], [tool.pytest]) berührt;
  Abhängigkeiten dürfen frei geändert werden.

Idee angelehnt an ECC `config-protection.js` (MIT, Copyright 2026 Affaan Mustafa);
eigene Umsetzung.
"""
import json
import os
import re
import sys

PROTECTED_NAMES = re.compile(
    r"^("
    r"\.eslintrc(\.(js|cjs|mjs|json|ya?ml))?|eslint\.config\.(js|cjs|mjs|ts|mts|cts)|\.eslintignore"
    r"|\.prettierrc(\.(js|cjs|mjs|json|json5|ya?ml|toml))?|prettier\.config\.(js|cjs|mjs|ts)|\.prettierignore"
    r"|biome\.jsonc?|\.biome\.jsonc?"
    r"|tsconfig(\.[\w-]+)?\.json"
    r"|ruff\.toml|\.ruff\.toml|mypy\.ini|\.mypy\.ini|pyrightconfig\.json|\.flake8"
    r")$"
)
PYPROJECT_TOOL_SECTION = re.compile(r"\[tool\.(ruff|mypy|pyright|pytest)[\].]")
APPROVAL_FILE = os.path.join("docs", "Freigaben-Konfig.md")


def allow():
    sys.exit(0)


def block(msg: str):
    sys.stderr.write(msg)
    sys.exit(2)


try:
    data = json.load(sys.stdin)
except Exception:
    allow()

tool_input = data.get("tool_input") or {}
path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
if not path:
    allow()

project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
abs_path = path if os.path.isabs(path) else os.path.join(project, path)
rel_path = os.path.relpath(abs_path, project)
name = os.path.basename(abs_path)

is_pyproject = name == "pyproject.toml"
if not (PROTECTED_NAMES.match(name) or is_pyproject):
    allow()

# Erstanlage ist erlaubt.
if not os.path.exists(abs_path):
    allow()

if is_pyproject:
    # Nur Änderungen an Prüfwerkzeug-Abschnitten zählen.
    texts = []
    if data.get("tool_name") == "Write" or "content" in tool_input:
        try:
            with open(abs_path, encoding="utf-8", errors="ignore") as fh:
                old = fh.read()
        except OSError:
            old = ""
        new = tool_input.get("content", "")

        # Ganze Datei neu geschrieben: geschützt, wenn sich ein Prüfabschnitt ändert.
        def section_blocks(t):
            out = {}
            for m in re.finditer(r"^\[tool\.(ruff|mypy|pyright|pytest)[^\n]*\n(?:(?!^\[).*\n?)*", t, re.M):
                out.setdefault(m.group(1), []).append(m.group(0).strip())
            return out

        if section_blocks(old) == section_blocks(new):
            allow()
    else:
        edits = tool_input.get("edits") or [tool_input]
        for e in edits:
            texts.append(e.get("old_string", ""))
            texts.append(e.get("new_string", ""))
        joined = "\n".join(texts)
        # Treffer im Abschnittskopf oder eine typische Prüf-Einstellung im geänderten Text.
        touches_tool = PYPROJECT_TOOL_SECTION.search(joined) or re.search(
            r"^\s*(ignore|extend-ignore|select|extend-select|per-file-ignores|strict|"
            r"disallow_\w+|ignore_missing_imports|typeCheckingMode|addopts)\s*=",
            joined,
            re.M,
        )
        if not touches_tool:
            allow()

# Freigabe vorhanden?
approval = os.path.join(project, APPROVAL_FILE)
if os.path.exists(approval):
    try:
        with open(approval, encoding="utf-8", errors="ignore") as fh:
            for line in fh:
                if rel_path in line and re.search(r"\d{2}\.\d{2}\.\d{4}|\d{4}-\d{2}-\d{2}", line):
                    allow()
    except OSError:
        pass

block(
    f"KONFIG-SCHUTZ: '{rel_path}' steuert eine Prüfung (Lint, Formatierung oder Typprüfung) "
    "und wird nicht geändert, um eine Fehlermeldung loszuwerden (Guardrail 'No masking fixes').\n"
    "Behebe die Ursache im Code. Ist eine Änderung der Einstellung fachlich wirklich nötig, "
    "beschreibe dem Menschen in Klartext was, warum und was die Lockerung erlaubt, und hole "
    "seine Freigabe ein. Danach trage in docs/Freigaben-Konfig.md eine Zeile ein: "
    f"'{rel_path} | <Datum> | <Grund> | freigegeben von <Name>'.\n"
)
