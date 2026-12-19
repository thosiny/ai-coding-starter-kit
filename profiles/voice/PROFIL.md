# Profil `voice` — gesprochene Gespräche (v3.10)

## Wofür
Für Anwendungen, die **gesprochen** mit Menschen reden: Telefon-Agent, Sprach-Widget im Browser,
Messenger-Anruf. Bringt die Sprachregeln, die Sprach-Rollen (Builder, Tester), die Sprach-Teststufen
(Text-Test · Anrufer-Test · Echter Anruf) und die Stack-Erweiterung für eine zweite Laufzeit.

## Setzt voraus
**Profil `dialog`.** Ein gesprochenes Gespräch ist ein zielgeführtes Gespräch; S1–S6 ergänzen D1–D14,
sie ersetzen sie nicht. `voice` ohne `dialog` ist kein gültiger Zustand — `/scaffold` schaltet `dialog`
dann mit ein und sagt es.

## Wann einschalten
Beim Projektstart oder vor dem ersten Paket, das Audio, Telefonie oder ein Echtzeit-Sprachmodell
berührt. Eingeschaltet ist es genau dann, wenn die `CLAUDE.md` des Projekts `Profile: dialog, voice` trägt.

## Was es ins Projekt bringt
| Datei im Profil | Ziel im Projekt | Inhalt |
|---|---|---|
| `rules/dialog-voice.md` | `.claude/rules/dialog-voice.md` | Übertragung D1–D14 auf Sprache, S1–S6 (Hypothesen mit Belegstand), Bekannte Fallen der Werkzeuge |
| `agents/voice-agent-dev.md` | `.claude/agents/voice-agent-dev.md` | Builder für den Sprach-Agenten (Opus) |
| `agents/voice-tester.md` | `.claude/agents/voice-tester.md` | Tester für Text-Test und Anrufer-Test, Befundklassen (Sonnet) |
| `docs/Voice-Erweiterung-Vorgehensmodell.md` | `docs/Voice-Erweiterung-Vorgehensmodell.md` | Stack-Erweiterung (zweite Laufzeit, EU-Einwegtüren, Env-Zeilen), Sprach-Teststufen |

Die Pfade **innerhalb** der Profil-Dateien bezeichnen den Ort im Projekt, nicht im Kit.

## Was sich im Kern dadurch einschaltet
- `/build`: Pakete am Sprach-Agenten gehen an `voice-agent-dev`.
- `/test`: Sprach-Teststufen über `voice-tester`.
- `/design`: Stimm- und Klangentscheidungen als Hörvarianten A/B/C/D (S6).
- `/scaffold`: legt zusätzlich `agent/` (Python, uv, pytest) und `evals/voice/` an und ergänzt die Env-Vorlage.

## Abhängigkeiten außerhalb des Kits
Python-Prüfung (ruff, mypy) für `agent/`: kommt mit C6 in einer späteren Integration ins Profil.

## Prüfsatz
Ein Projekt mit `Profile: dialog, voice` hat alle Dateien beider Profile an ihrem Zielort, byte-gleich
(`diff` je Datei); `voice-agent-dev` und `voice-tester` erscheinen in `.claude/agents/` mit intaktem
Frontmatter (`name`, `model`). Jeder gefallene Anruf eines Anrufer-Tests trägt eine Befundklasse.
