# Wo die Erkenntnisse liegen

## 1. Projekt-Dateien (je Projekt, das das Kit nutzt)
| Wo | Was dort Kit-relevant ist |
|---|---|
| `.claude/` vs. Kit `.claude/` (Byte-Vergleich, `diff -rq`) | im Projekt geänderte oder neue Regeln, Skills, Agenten |
| `docs/plans/*-Arbeitsplan.md` §8 Abweichungen, §8a Planänderungen | wiederkehrende Ursachen, bessere Abläufe, Werkzeug-Fallen |
| `docs/plans/*-Abschluss*.md` | Soll-Ist-Lehren, Reißleinen, die nah waren |
| `docs/architecture/*` Entscheidungen (E-Nummern) | Muster, die in jedem Projekt wieder auftauchen werden |
| `docs/Glossar.md`, `docs/Kuerzel-Legende.md` | neue Begriffe |
| `docs/runbooks/`, `docs/templates/` | neue Vorlagen, bessere Anleitungen |
| `docs/Bug-Tracker.md`, `docs/tests/*-befunde.md` Ursachen-Zeilen | Fehlerklassen, die eine Regel verdienen |
| `features/INDEX.md`, `docs/Meilensteine.md` | Struktur-Neuerungen (z. B. „Muss vorher erledigt sein" je Gate) |
| `git log --since=<Stichtag>` | schnelle Übersicht, was sich bewegt hat |

## 2. Frühere Chats (dieses Claude-Projekts)
- `recent_chats` mit `after=<Stichtag>` für die Liste.
- `conversation_search` mit Inhaltswörtern, z. B.: Glossar, Arbeitsplan, Gate, Regel, Skill,
  Vorgehen, Kit, „künftig", „immer", „nie wieder", „das soll", Product Manager, Profil.
- Nur Zeilen des **Menschen** sind Entscheidungen. Eigene frühere Vorschläge als „Vorschlag (Claude)"
  kennzeichnen und nur übernehmen, wenn der Mensch zugestimmt hat.
- Je Fund den Chat-Link als Beleg notieren.

## 3. Gespeichertes Wissen (Memory)
- Projekt-Unterordner: `preferences.md` (Arbeitsweise mit dem Menschen), `areas/ai-coding-starter-kit.md`.
- Übernommen wird nur, was beschreibt, **wie das Agententeam arbeitet** — nie persönliche Angaben.
