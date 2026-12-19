#!/usr/bin/env python3
"""Prüfung vor jedem Commit (PreToolUse-Hook für Bash) — Kit v3.8.

Greift nur bei Befehlen, die `git commit` enthalten. Blockiert (Exit 2), wenn
1. in hinzugefügten Zeilen ein Geheimnis steht (API-Schlüssel, privater Schlüssel,
   Service-Role-Schlüssel mit Wert),
2. in Quellcode (nicht Tests) `debugger` oder `console.log(` neu hinzukommt
   (bewusst gewollte Ausgaben tragen am Zeilenende `// kit-allow-console`),
3. die Commit-Nachricht nicht dem Format `typ(bereich): beschreibung` folgt
   (Typen aus rules/general.md; Bereich z. B. PROJ-7 oder kit).

Geprüft wird alles, was der Commit erfassen kann: Änderungen gegenüber dem
letzten Commit plus neue, nicht ignorierte Dateien (deckt `git add -A && git
commit` in einem Befehl ab). Ist die Nachricht nicht auslesbar (z. B. Editor),
wird das Format nicht geprüft — der Hook meldet dann nichts Falsches.

Idee angelehnt an die ECC-Pre-Commit-Prüfung (MIT, Copyright 2026 Affaan
Mustafa); eigene Umsetzung.
"""
import json
import os
import re
import subprocess
import sys

COMMIT = re.compile(r"\bgit\s+(-c\s+\S+\s+)*commit\b")
MSG_FORMAT = re.compile(r"^(feat|fix|refactor|test|docs|deploy|chore|perf|build|ci|style|revert)\([\w.\-/ ,]+\)!?: \S")
SECRETS = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "Anthropic-Schlüssel"),
    (re.compile(r"\bsk-(proj-)?[A-Za-z0-9]{32,}"), "OpenAI-Schlüssel"),
    (re.compile(r"\bsb_secret_[A-Za-z0-9_\-]{10,}"), "Supabase-Geheimschlüssel"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "Google-API-Schlüssel"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS-Zugangsschlüssel"),
    (re.compile(r"-----BEGIN ([A-Z ]+ )?PRIVATE KEY-----"), "privater Schlüssel"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"), "GitHub-Token"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"), "Slack-Token"),
    (re.compile(r"(SERVICE_ROLE_KEY|SECRET_KEY|API_KEY|AUTH_TOKEN|PRIVATE_KEY)\s*[=:]\s*['\"]?[A-Za-z0-9_\-\.]{20,}"), "Schlüssel mit Wert"),
]
SECRET_SKIP = re.compile(r"(\.env(\.[\w-]+)?\.example|\.lock|lock\.json|uv\.lock)$")
SOURCE = re.compile(r"\.(ts|tsx|js|jsx|mjs|cjs)$")
TESTLIKE = re.compile(r"(\.test\.|\.spec\.|/tests?/|/e2e/|/scripts/|\.config\.)")


def allow():
    sys.exit(0)


try:
    data = json.load(sys.stdin)
except Exception:
    allow()

cmd = (data.get("tool_input") or {}).get("command", "")
if not COMMIT.search(cmd):
    allow()

project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()


def run(*args):
    r = subprocess.run(args, cwd=project, capture_output=True, text=True, timeout=30)
    return r.stdout if r.returncode == 0 else ""


problems = []

# --- 1/2: hinzugefügte Zeilen prüfen -------------------------------------
added = {}  # Datei -> Liste hinzugefügter Zeilen
current = None
for line in run("git", "diff", "HEAD", "-U0", "--no-color").splitlines():
    if line.startswith("+++ "):
        current = line[6:] if line.startswith("+++ b/") else None
        continue
    if current and line.startswith("+") and not line.startswith("+++"):
        added.setdefault(current, []).append(line[1:])
for f in run("git", "ls-files", "--others", "--exclude-standard").splitlines():
    p = os.path.join(project, f)
    try:
        if os.path.getsize(p) > 500_000:
            continue
        with open(p, encoding="utf-8", errors="ignore") as fh:
            added[f] = fh.read().splitlines()
    except OSError:
        continue

for f, lines in added.items():
    if not SECRET_SKIP.search(f):
        for ln in lines:
            for rx, label in SECRETS:
                if rx.search(ln):
                    problems.append(f"Geheimnis ({label}) in {f}: '{ln.strip()[:60]}…'")
                    break
    if SOURCE.search(f) and not TESTLIKE.search("/" + f):
        for ln in lines:
            if "kit-allow-console" in ln:
                continue
            if re.search(r"^\s*debugger\s*;?\s*$", ln) or re.search(r"\bconsole\.log\(", ln):
                problems.append(f"Debug-Ausgabe in {f}: '{ln.strip()[:60]}'")

# --- 3: Commit-Nachricht --------------------------------------------------
msg = None
heredoc = re.search(r"<<\s*['\"]?(\w+)['\"]?\s*\n(.*?)\n\s*\1\b", cmd, re.S)
if heredoc:
    msg = next((l.strip() for l in heredoc.group(2).splitlines() if l.strip()), None)
else:
    m = re.search(r"(?:-m|--message)(?:\s+|=)(\"((?:[^\"\\]|\\.)*)\"|'([^']*)')", cmd)
    if m:
        msg = (m.group(2) if m.group(2) is not None else m.group(3)).strip().splitlines()[0]
if msg is not None and not msg.startswith("Merge ") and not MSG_FORMAT.match(msg):
    problems.append(f"Commit-Nachricht '{msg[:70]}' folgt nicht dem Format 'typ(bereich): beschreibung' "
                    "(z. B. 'feat(PROJ-7): Termin vorschlagen' oder 'docs(kit): …').")

if not problems:
    allow()

sys.stderr.write(
    "COMMIT GESTOPPT (Prüfung vor dem Commit):\n- " + "\n- ".join(problems[:20]) +
    "\nGeheimnisse gehören in .env.local (nie eingecheckt); Debug-Ausgaben entfernen oder bewusst mit "
    "'// kit-allow-console' markieren; Nachricht korrigieren. Danach erneut committen.\n"
)
sys.exit(2)
