# Kit-Updates — Installationsblöcke (Agentensystem)

> **Was ist das?** Staging-Ordner des Kits für Agentensystem-Bausteine, installationsfertig.
> **Warum hier und nicht direkt in `.claude/`?** Der `.claude/`-Ordner ist in Cowork-Sitzungen
> schreibgeschützt. Das Kopieren ist bewusst ein Mensch-Handgriff (wie Commits und Migrationen).
> **Verfahren:** Baustein hier ablegen → cp-Block in `.claude/` ausführen lassen → Cowork neu starten.
> Kit-Änderungen gehören immer in BEIDE Orte: Projekt (`docs/agenten-bausteine/`) und Kit (dieser Ordner).

## v2.7 — Bauplan-Landkarte + Story-Felder + Testskript (aktuell fällig)

**Was:** Drei Bausteine (Architektur-Notiz im Projekt: `docs/Architektur-Notiz-Bauplan-Requirements-Test-2026-07-21.md`):
Bauplan-Landkarte (HTML-Dashboard, lebende Ableitung aus `features/INDEX.md`), zwei neue Story-Pflichtfelder
(Erwarteter Mehrwert + Technische Anforderungen) und das Testskript-Template (story-basierte HITL-Tests).
Roter Faden: die User Story trägt funktionale + technische Anforderungen + Mehrwert und ist das Bindeglied
zurück zu den Anforderungen; der Mehrwert wird im HITL-Test abgehakt. **Commit-Hinweis:** eigener Commit,
Reihenfolge sauber trennen (v2.5 → Research-Agent → diese Runde; v2.4 separat).

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p docs/templates
cp kit-updates/write-spec-template.md    .claude/skills/write-spec/template.md
cp kit-updates/Testskript-Template.md    docs/templates/Testskript-Template.md
cp kit-updates/Bauplan-Beispiel.html     docs/Bauplan-Beispiel.html
ls .claude/skills/write-spec docs/templates
```

**Das solltest du sehen:** `template.md` in `.claude/skills/write-spec` und `Testskript-Template.md` in `docs/templates`.
Danach Cowork/Claude Code neu starten. `Bauplan-Beispiel.html` ist die Referenz-Optik; im echten Projekt heißt die
lebende Datei `docs/Bauplan.html` und wird vom Orchestrator gepflegt.

## v2.6 — Research-Agent (aktuell fällig)

**Was:** Neuer Bauzeit-Agent `researcher` für belegte Recherchen (Requirements-/Architektur-Design) +
Standard-Auftragstemplate. Arbeitet nur mit ausgefülltem Auftrag, zitiert mit Quelle+Datum+Link, trennt
belegt/Praxis/Meinung, meldet dünne Beleglage statt aufzufüllen, schreibt nur nach `docs/research/`.
Freigegeben per Architektur-Notiz 19.07.2026 (bpa-agent: `docs/Architektur-Notiz-Research-Agent-Adam-Komposition-2026-07-19.md`).
**Commit-Hinweis:** eigener Commit NACH dem v2.5-Commit; offene v2.4-Änderungen weiterhin nicht anfassen.

```bash
cd ~/Desktop/ai-coding-starter-kit
cp kit-updates/researcher.md .claude/agents/researcher.md
mkdir -p docs/templates
cp kit-updates/Research-Auftrag-Template.md docs/templates/Research-Auftrag-Template.md
ls .claude/agents
```

**Das solltest du sehen:** eine Liste mit 7 Dateien, darunter neu `researcher.md`.

## v2.5 — Kommunikationsregeln K1/K2 (aktuell fällig)

**Was:** Zwei verbindliche Regeln für ALLE Ausgaben des Agententeams an den Menschen —
**K1 Klartext-Pflicht** (nicht-technische Sprache, Fachbegriffe im selben Satz erklärt) und
**K2 Kürzel-Kopfzeile** (jede Nachricht mit Kürzeln beginnt mit einem „Worum es hier geht"-Block,
der jedes Kürzel erklärt). Die Regeln landen als auto-geladene Projektregel unter `.claude/rules/`,
damit sie für Orchestrator und Subagenten bindend sind. Interne Agent-zu-Agent-Kommunikation bleibt
technisch-kompakt (Tokenmodell R1–R7 unberührt).

**Voraussetzung v2.4: erfüllt.** Im Kit liegt v2.4 bereits direkt in `.claude/skills/orchestrate/SKILL.md`
(plus Doku-Dateien in `docs/`) — als offene, noch nicht committete Änderung. Im Projekt (bpa-agent) ist v2.4
installiert und per Dateivergleich verifiziert (18.07.2026). Der v2.4-Commit im Kit erfolgt separat und
NACH dem v2.5-Commit — nie vermischen.

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p .claude/rules
cp kit-updates/orchestrator-v2.5-kommunikationsregeln.md .claude/rules/kommunikation.md
ls .claude/rules
```

Zieldateiname bewusst **stabil** (`kommunikation.md`, Version steht im Dateikopf): künftige Updates überschreiben dieselbe Datei, statt dass sich versionierte Regeldateien ansammeln.

Danach Cowork/Claude Code komplett neu starten (Regeln werden beim Programmstart geladen).
`.claude/rules/` wird in Claude Code automatisch mitgeladen (verifiziert 18.07.2026); als Sicherheitsnetz für Cowork-Sitzungen steht zusätzlich ein Verweis in `CLAUDE.md` (Abschnitt „Kommunikation mit dem Menschen"). Bestehende Regeln bleiben unberührt.

**Begleitdatei (Projekt):** Die Kürzel-Legende `docs/Kuerzel-Legende.md` ist die Quelle für K2 —
kein neues Kürzel ohne Eintrag dort.
