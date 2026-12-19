# Freigaben für Änderungen an Prüf-Einstellungen

> **Wozu:** Der Konfig-Schutz (`.claude/hooks/config-protection.py`, Kit v3.8) sperrt Änderungen an
> den Einstellungen von Lint, Formatierung und Typprüfung (z. B. `tsconfig.json`, `eslint.config.mjs`,
> `[tool.ruff]` in `pyproject.toml`). Eine Änderung ist nur erlaubt, wenn hier eine Zeile mit dem
> Dateipfad steht.
> **Wer schreibt hier:** ein Agent — **erst nach** der ausdrücklichen Freigabe des Menschen im Chat
> (Was wird gelockert? Warum? Was erlaubt das künftig?). Nie vorher, nie auf Verdacht.
> **Wer prüft:** der Quality-Auditor bei jeder Abnahme (Kategorie Guardrails).

| Datei (relativ zum Projekt) | Datum | Grund in Klartext | freigegeben von |
|---|---|---|---|
