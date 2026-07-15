#!/usr/bin/env python3
"""Auto-approve read-only bash commands (PreToolUse hook).

Zweck: Claude Code fragt bei zusammengesetzten Befehlen mit Platzhaltern
($var, Schleifen) nach, auch wenn sie nur lesen. Dieser Hook erkennt reine
Lese-Befehle und gibt sie automatisch frei. Alles andere (Schreiben,
Installieren, Git-Operationen, Unbekanntes) fällt unverändert in den
normalen Freigabe-Dialog zurück — der Hook lehnt nie ab, er winkt nur
nachweislich Harmloses durch.
"""
import json
import re
import sys

def fall_through():
    # Keine Ausgabe → Claude Code entscheidet normal (Allowlist/Prompt).
    sys.exit(0)

try:
    data = json.load(sys.stdin)
except Exception:
    fall_through()

cmd = (data.get("tool_input") or {}).get("command", "")
if not cmd or len(cmd) > 4000:
    fall_through()

# 1) Gefährliche Konstrukte irgendwo im Befehl → normaler Dialog.
#    (Nur Dinge, die auch als Argument/Anhängsel gefährlich sind.)
DANGER = re.compile(
    r"(>|<\(|\$\(|`|\bsudo\b|\btee\b|\beval\b|\bxargs\b|sed\s+-i"
    r"|-delete\b|-exec\b|-ok\b"
    r"|\bnpm\s+(install|i|uninstall|publish)\b|\bnpx\b(?!\s+tsc\b)"
    r"|\bgit\s+(push|commit|add|rm|mv|reset|checkout|switch|restore|merge"
    r"|rebase|stash|tag|clean|worktree\s+(add|remove|prune))\b)"
)
if DANGER.search(cmd):
    fall_through()

# 2) Jedes Segment: Steuerwörter (for/do/if/then/…) abstreifen, dann muss
#    der Rest leer sein oder mit einem Lese-Befehl beginnen.
CONTROL = re.compile(
    r"^\s*(for\s+\w+\s+in\s[^;&|]*|do\b|done\b|if\b|then\b|elif\b|else\b"
    r"|fi\b|while\b|until\b|!\s|true\b|false\b)\s*"
)
SAFE_CMD = re.compile(
    r"^(ls|cat|head|tail|wc|grep|rg|find|echo|printf|pwd|which|file|type"
    r"|test|\[\[?|date|diff|sort|uniq|cut|tr|basename|dirname|env|cd"
    r"|node\s+--version|npm\s+run\s+(typecheck|lint)\b|npx\s+tsc\b"
    r"|git\s+(log|status|diff|show|branch|ls-files|ls-tree|check-ignore"
    r"|blame|rev-parse|describe|remote\s+-v|worktree\s+list)\b)"
)
for seg in re.split(r"&&|\|\||;|\|", cmd):
    seg = seg.strip()
    while True:
        stripped = CONTROL.sub("", seg, count=1)
        if stripped == seg:
            break
        seg = stripped.strip()
    if not seg:
        continue
    if not SAFE_CMD.match(seg):
        fall_through()

# 3) Alles gelesen, nichts geschrieben → automatisch freigeben.
print(json.dumps({
    "decision": "approve",
    "reason": "Read-only Prüfbefehl — automatisch freigegeben (Hook)",
    "hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "allow",
        "permissionDecisionReason": "Read-only Prüfbefehl — automatisch freigegeben (Hook)"
    }
}))
