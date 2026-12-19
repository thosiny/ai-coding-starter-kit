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
| `templates/ruff.toml` | `agent/ruff.toml` | Python-Lint-Regeln (C6), siehe Abschnitt „Python-Prüfung" |
| `templates/ci-python-job.yml` | Job `agent` in `.github/workflows/ci.yml` | CI-Schritte ruff + mypy + pytest für `agent/` (C6) |

Die Pfade **innerhalb** der Profil-Dateien bezeichnen den Ort im Projekt, nicht im Kit.

## Was sich im Kern dadurch einschaltet
- `/build`: Pakete am Sprach-Agenten gehen an `voice-agent-dev`.
- `/test`: Sprach-Teststufen über `voice-tester`.
- `/design`: Stimm- und Klangentscheidungen als Hörvarianten A/B/C/D (S6).
- `/scaffold`: legt zusätzlich `agent/` (Python, uv, pytest) und `evals/voice/` an und ergänzt die Env-Vorlage.

## Python-Prüfung (v3.10, C6)
**Was es prüft, in Klartext:** Der Sprach-Agent ist Python-Code. Für ihn gilt dasselbe wie für den
Web-Teil — „fertig" heißt: Lint, Typprüfung und Tests laufen fehlerfrei durch.
- **ruff** (Lint, Regeln in `templates/ruff.toml`): blockierende Aufrufe in asynchronem Code (`ASYNC` —
  friert sonst das ganze Gespräch ein), verschluckte Fehler (`BLE`, „blind except", D14), typische
  Fehlerquellen (`B`), Sicherheit (`S`), verlorene Hintergrund-Aufgaben (`RUF006`), Grundregeln `E/F/I`.
  Ausnahmen nur für Tests (`assert`, feste Test-Kennwörter, Zufall ohne Kryptografie-Anspruch).
- **mypy** (Typprüfung, `[tool.mypy]` in `agent/pyproject.toml`, empfohlen `strict = true`).
- **Stop-Hook:** `.claude/hooks/typecheck-on-stop.py` prüft geänderte `.py`-Dateien am Ende jedes
  Arbeitszugs mit `uv run mypy` — je Ordner, dessen `pyproject.toml` `[tool.mypy]` enthält. Fehlt `uv`
  oder mypy, meldet er „nicht gelaufen" (D14); nach 2 gescheiterten Fix-Versuchen greift die Reißleine.

**Wie einschalten (macht der Agent, nicht der Mensch):**
1. `templates/ruff.toml` nach `agent/ruff.toml` kopieren, unter `[lint.isort]` den Paketnamen eintragen
   (Erstanlage erlaubt der Konfig-Schutz).
2. `cd agent && uv add --dev ruff mypy pytest`; `[tool.mypy]` in `agent/pyproject.toml` anlegen.
3. Zeile in `docs/Freigaben-Konfig.md`, falls eine **bestehende** Prüf-Einstellung geändert wird
   (`agent/pyproject.toml` Abschnitt `[tool.mypy]`/`[tool.ruff]`, `agent/ruff.toml`) — erst nach
   Freigabe des Menschen: `<Datei> | <Datum> | <Grund> | freigegeben von <Name>`.
4. CI: Job aus `templates/ci-python-job.yml` in `.github/workflows/ci.yml` einfügen
   (`uv run ruff check .`, `uv run mypy`, `uv run pytest` im Ordner `agent/`).
5. Einführung in einem laufenden Projekt: erster Lauf nur als Hinweis (`continue-on-error: true` beim
   ruff-Schritt), Befunde in einer eigenen Welle abarbeiten, dann harte Sperre. *Beleg (Probelauf
   19.12.2026, realer Sprach-Agent, 205 Dateien in `src/`):* 232 Meldungen, davon 106 `BLE001`
   (breites `except`), 63 `S101` (`assert` im Produktionscode), 31 `I001`, 6 `S310`, 5 `B023`,
   4 `ASYNC1xx` — `# noqa`-Hinweise, die vorher ins Leere zeigten, wirken jetzt.

**Prüfsatz:** In einem Projekt mit Profil `voice` liegt `agent/ruff.toml` (oder `[tool.ruff]`), die CI hat
einen Job mit `ruff check` und `mypy`, und `voice-agent-dev` meldet „fertig" nur mit beiden fehlerfrei.

## Prüfsatz
Ein Projekt mit `Profile: dialog, voice` hat alle Dateien beider Profile an ihrem Zielort, byte-gleich
(`diff` je Datei); `voice-agent-dev` und `voice-tester` erscheinen in `.claude/agents/` mit intaktem
Frontmatter (`name`, `model`). Jeder gefallene Anruf eines Anrufer-Tests trägt eine Befundklasse.
