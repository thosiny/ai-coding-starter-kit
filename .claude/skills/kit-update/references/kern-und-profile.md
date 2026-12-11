# Kern und Profile — Zielstruktur des Kits

## Warum
Das Kit ist eine Entwicklungsmethodik für **jede** KI-Anwendung. Regeln, die nur für eine Art von
Anwendung gelten (z. B. ein zielgeführtes Gespräch), verwirren in einem Projekt ohne Gespräch und
werden dort entweder ignoriert oder falsch angewendet. Darum: ein schlanker Kern, darüber Profile, die
ein Projekt bewusst einschaltet.

## Zielstruktur
```
.claude/                 ← KERN: gilt für jedes Projekt
  rules/                 general, kommunikation, testen, security, backend, frontend …
  agents/                Rollen, die jedes Projekt braucht (Builder, Tester, Auditor, Researcher …)
  skills/                Arbeitsablauf (requirements, product-manager, build, test, kit-update …)
profiles/                ← PROFILE: je Anwendungsart, vom Projekt eingeschaltet
  dialog/                zielgeführte Gespräche (Chat-Assistent, Interview, geführte Prüfung)
    PROFIL.md            wofür, wann einschalten, welche Dateien es mitbringt
    rules/dialog.md      D1–D14
    templates/           Dialog-Entwurf, Verhaltens-Eval
  voice/                 gesprochene Gespräche (setzt dialog voraus)
    PROFIL.md
    rules/dialog-voice.md  S1–S4
    agents/              voice-agent-dev, voice-tester
    docs/                Voice-Erweiterung-Vorgehensmodell
  <weitere>/             z. B. rag, pipeline — erst anlegen, wenn ≥ 2 Erkenntnisse sie brauchen
docs/                    ← KERN-Dokumente (Vorgehensmodell, Blaupause, Glossar, Vorlagen)
kit-updates/             Bereitstellungskopien + INSTALL.md + proposals/
```

## Einschalten in einem Projekt
Claude Code liest nur `.claude/rules/`, `.claude/agents/`, `.claude/skills/` des Projekts. Ein Profil
wirkt deshalb erst, wenn `/scaffold` (oder der Kit-Update-Lauf beim Übertragen) seine Dateien in die
`.claude/`-Ordner des Projekts kopiert. Im `CLAUDE.md` des Projekts steht eine Zeile:
`Profile: dialog, voice` — das ist die einzige Quelle dafür, welche Profile aktiv sind.

## Einordnungs-Prüfung je Erkenntnis
1. **Gilt es auch für eine Batch-Pipeline ohne Chat und ohne Sprache?** → Kern.
2. **Gilt es für jede Anwendung einer bestimmten Art, egal für welchen Kunden?** → Profil dieser Art.
3. **Gilt es nur für diese eine Lösung?** → bleibt im Projekt. Nur die verallgemeinerte Lehre darf hoch.
4. **Unsicher?** → Profil, nicht Kern. Etwas aus einem Profil in den Kern zu heben ist billig; etwas
   Falsches aus dem Kern zu entfernen kostet jedes Projekt eine Rückfrage.

## Typische Fälle
| Erkenntnis | Schicht | Warum |
|---|---|---|
| Glossar Epic › Feature › Paket, Arbeitsplan mit Abhängigkeiten | Kern | jede Anwendung wird so geplant |
| „Der Mensch bedient kein Terminal; Agenten committen selbst" | Kern | Arbeitsweise mit dem Auftraggeber |
| D1–D14 (Zustand / Politik / Sprache) | Profil `dialog` | gilt nur für zielgeführte Gespräche |
| S1–S4 (nie Stille, Uhrzeiten normalisiert der Server) | Profil `voice` | nur gesprochen |
| „Live-Tests laufen über CI, weil der Arbeitsbereich die Dienste nicht erreicht" | Kern (allgemein formuliert) | gilt für jede Anwendung mit externen Diensten |
| „LiveKit-CLI braucht LIVEKIT_LEGACY_AUTH=1" | Profil `voice` (Runbook-Hinweis) oder Projekt | werkzeugspezifisch |
| BUG-61 mit 217 von 222 Knoten | bleibt als Beleg zitiert, Regelwortlaut allgemein | Beleg ≠ Regel |
