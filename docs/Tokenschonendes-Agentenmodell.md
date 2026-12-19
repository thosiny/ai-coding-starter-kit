# Tokenschonendes Agentenmodell bei gleicher Qualität

**Version 1.0 — 17. Juli 2026** · Ergänzt die Agenten-System-Blaupause (§2 Modellwahl, §6 Kostensteuerung). Anlass: Der Pro-Plan reicht im autonomen Betrieb nur ~eine halbe Woche.

**Die Leitidee in einem Satz:** Gespart wird **nicht** durch schwächere Modelle bei schöpferischer oder diagnostischer Arbeit (das erzeugt Iterationen und kostet netto mehr — deine Qualitätsbedingung bleibt Gesetz), sondern durch drei andere Hebel: **Arbeit, die gar keine Tokens braucht** (Playwright, Compiler), **Arbeit mit maschinell prüfbarem Ergebnis** (dort sind billige Modelle risikofrei) und **schlanken Kontext** (der stille Großverbraucher).

---

## 1. Wo Tokens wirklich verbrannt werden (Diagnose)

Im autonomen Betrieb entstehen die Kosten selten beim eigentlichen Bauen. Die vier Großverbraucher: (1) **Wiederholtes Browser-Testen durch Modelle** — jeder Stufe-A-Lauf kostet Tokens, jeder Playwright-Lauf null. (2) **Aufgeblähter Orchestrator-Kontext** — eine Sitzung, die seit Tagen läuft, schleppt hunderttausende Tokens Verlauf in jede Anfrage. (3) **Mechanik auf teuren Modellen** — Statusdateien pflegen, SQL ausführen, Logs zusammenfassen braucht kein Opus. (4) **Prosa statt Struktur** — Agenten, die einander Aufsätze schreiben statt Befundtabellen.

## 2. Die Regeln (verbindlich für den Orchestrator)

### R1 — Playwright-First: Was zweimal geprüft wird, wird eingefroren
Der größte Hebel. Jeder Klickpfad, den Stufe A **einmal** erkundet hat, wird **sofort** als Playwright-Test eingefroren — nicht erst am Wellenende. Re-Tests nach Fixes laufen dann headless (0 Tokens); das Modell prüft nur noch das Delta (den gefixten Pfad), nie wieder die volle Kriterienliste. Faustregel: **Ein Modell darf denselben Klickpfad höchstens einmal klicken.**

### R2 — Compiler denken lassen, nicht das Modell
`typecheck`, `npm test`, Playwright sind kostenlos. Vor jeder Modell-Diagnose erst die kostenlosen Prüfer laufen lassen und nur deren **Fehlerausgabe** (nicht die Dateien) ins Modell geben.

### R3 — Zwei Tester-Modi statt einem
- **Explorativ** (unklar, adaptiv, neue Features): bleibt **Sonnet** — Haiku scheitert hier und kostet netto mehr.
- **Skript-Modus** (Stufe-A-Szenario ist deterministisch: exakte Schritte + exakte Erwartungen): **Haiku** reicht, denn das Ergebnis ist maschinell prüfbar — jede Abweichung eskaliert sofort (nach **einem** Fehlversuch, nicht zwei) an Sonnet. Der Spec-Writer markiert das Stufe-A-Szenario künftig als `explorativ` oder `skriptfähig`.

### R4 — Mechanik auf Haiku, mit Mini-Kontext
Diese Tätigkeiten sind deterministisch, ihr Ergebnis ist prüfbar — sie laufen als Haiku-Unteraufträge mit minimalem Kontext (nur der konkrete Auftrag, nie Projekthistorie): SQL-Dateien per MCP ausführen und Ergebnis tabellieren · `WELLE.md`/`INDEX.md`/Golden-Thread-Icons nachführen · Logs/Testausgaben zu Befundtabellen verdichten · Dateien nach exaktem Muster anlegen/kopieren. **Nie auf Haiku:** alles mit Entscheidungsspielraum.

### R5 — Kontext-Hygiene des Orchestrators
- **Frische Sitzung pro Welle.** Der Stand lebt in Dateien (`WELLE.md`, INDEX, Specs) — eine neue Sitzung liest ihn in Minuten, eine alte schleppt ihn in jede einzelne Anfrage. Nach dem Wellen-Abschluss (Wellen-Prüfung) + Retro: Sitzung beenden, nächste Welle frisch starten.
- **Gezielt lesen, nie komplett.** Große Dateien nur in relevanten Ausschnitten; nie „zur Sicherheit" ganze Ordner einlesen.
- **Builder liefern Befunde, keine Aufsätze.** Rückmeldeformat: Tabelle/Stichpunkte (was geändert, typecheck-Status, offene Punkte). Erklärprosa nur auf Nachfrage.

### R6 — Prüf-Staffelung (Qualität bleibt, Frequenz sinkt)
Stufe A einmal pro Paket (dann R1) · Integrator-Typecheck nach jedem Merge (kostenlos) · **Quality-Audit (Fable) einmal pro Welle** — nicht pro Paket · deine Abnahme bei Abnahme Mx. Nichts davon entfällt — es läuft nur je einmal an der richtigen Stelle.

### R7 — Budget-Telemetrie im Wellen-Board
`WELLE.md` bekommt je Paket eine Spalte „Runden/Auffälligkeiten". Bei der Retro prüft der Orchestrator: Welches Paket hat überproportional verbraucht und **warum** (Spec unklar? Szenario nicht skriptfähig? Kontext zu fett?) — die Antwort wird eine Regel. Budget-Bremse (Blaupause §5) bleibt aktiv.

## 3. Modell-Zuordnung v2 (Delta zur Blaupause §2 — nur Ergänzungen, keine Abstufung von Kritischem)

| Tätigkeit | Bisher | Jetzt | Warum risikofrei |
|-----------|--------|-------|------------------|
| Stufe A explorativ | Sonnet | **Sonnet** (unverändert) | adaptiv, braucht Urteil |
| Stufe A Skript-Modus (deterministisches Szenario) | Sonnet | **Haiku**, Eskalation nach 1 Fehlversuch | Ergebnis maschinell prüfbar |
| Re-Test nach Fix | Sonnet (erneut) | **Playwright** (0 Tokens) + Modell nur fürs Delta | R1 |
| SQL ausführen (MCP), Ergebnis berichten | Orchestrator (Opus) | **Haiku-Unterauftrag** | mechanisch, prüfbar |
| Statusdateien/Icons pflegen | Orchestrator (Opus) | **Haiku-Unterauftrag** | mechanisch, prüfbar |
| Log-/Output-Verdichtung | beliebig | **Haiku** | verlustarm, prüfbar |
| Bauen, Diagnose, Architektur, Zerlegung, Integration | Opus/Fable | **unverändert Opus/Fable** | Fehlerkosten > Tokenersparnis |
| Quality-Audit | Fable, pro Welle | **unverändert** | Sicherheitsnetz |

## 4. Qualitäts-Sicherung der Sparmaßnahmen (deine Bedingung, eingebaut)

Eine Tätigkeit darf nur dann auf ein günstigeres Modell, wenn **alle drei** gelten: (1) deterministische Vorgabe (exakte Schritte/exaktes Muster), (2) maschinell prüfbares Ergebnis, (3) kein Entscheidungsspielraum. Und: Bei herabgestuften Tätigkeiten gilt die **1×-Regel** statt der 2×-Regel — der erste Fehlversuch eskaliert sofort nach oben. So kann Sparen nie zu Iterationsschleifen führen; im Zweifel gewinnt immer das stärkere Modell.

## 5. Erwartete Wirkung

Grobe Schätzung nach Verbrauchsprofil: R1+R2 (Test-Tokens → Playwright/Compiler) ist typischerweise der größte Block, R5 (Kontext) der zweitgrößte, R3/R4 (Modell-Routing) der drittgrößte. Zusammen realistisch **40–60 % weniger Verbrauch pro Welle** bei identischen Qualitäts-Gates — die Gates selbst (DoR, Stufe A/B, Audit, Gates) werden nicht angefasst. Kontrolle: Telemetrie (R7) macht die Wirkung ab der ersten Welle messbar.
