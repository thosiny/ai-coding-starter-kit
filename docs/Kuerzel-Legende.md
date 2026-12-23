# Kürzel-Legende

> Pflicht nach `.claude/rules/kommunikation.md` K2: Jedes Kürzel, das in einer Nachricht an den
> Menschen vorkommt, steht hier mit Klartext-Namen. Neue Kürzel trägt ein, wer sie zuerst benutzt —
> im selben Commit. Begriffe und Zusammenhänge erklärt `docs/Glossar.md`.
> Diese Kit-Fassung ist mit den Kit-eigenen Kürzeln vorbefüllt (v3.9, B6); Projekte ergänzen ihre
> eigenen (Epics, Features, Kennzahlen) unten.

## Kit-Kürzel

| KÜRZEL | Klartext-Name | Eine-Satz-Erklärung |
|---|---|---|
| REQ-… | Anforderung | Eine nummerierte Anforderung in `docs/requirements.md`, z. B. REQ-F-02. |
| EPIC-n | Epic | Ein großer fachlicher Block, zu dem mehrere Features gehören. |
| PROJ-n | Feature | Eine Funktion mit eigenem Nutzen, die der Mensch abnimmt; Status nur in `features/INDEX.md`. |
| PKT-n | Paket (Story) | Der Teil eines Features, den ein Agent am Stück baut und testet; voll: PROJ-n/PKT-m. |
| AC | Abnahmekriterium | Ein Satz „Angenommen … wenn … dann …", an dem ein Paket gemessen wird. |
| TC-n-m | Testfall | Prüft genau ein Abnahmekriterium; steht im Testdokument des Features. |
| BUG-n | Befund | Ein Fehler aus einem Test; Nummern vergibt nur der zentrale Bug-Tracker. |
| E1…En | Entscheidung | Nummerierte Einzelentscheidung in einer Entscheidungsvorlage. |
| A1…An | Mensch-Aufgabe | Eintrag in `docs/Mensch-Aufgaben.md`: etwas, das nur der Mensch tun kann. |
| M0, M1 … (Mx) | Meilenstein | Eine Folge von Wellen mit prüfbarem Ziel. |
| Start Projekt | Start Projekt | Einmalige Freigabe des Schnitts in Epics, Features und Releases. |
| Start Mx | Start des Meilensteins | Freigabe des Arbeitsplans als ein Entscheidungspaket durch den Menschen. |
| Abnahme Mx | Abnahme des Meilensteins | Entscheidung des Menschen am Ende eines Meilensteins (ggf. mit Go/Stopp-Messung). |
| POC-Gate | Abschluss der POC-Phase | Entscheidung, ob nach dem Proof of Concept weiter investiert wird (allgemein: Phasen-Gate). |
| Design-Gate | Design-Freigabe | Freigabe eines Bildschirm- oder Gesprächsentwurfs vor dem Bau. |
| Release-Gate | Release-Abnahme | Kompletter Probelauf (UAT) vor einem Release. |
| Wellen-Prüfung | Wellen-Prüfung | Freigabe und Abschluss einer Bauwelle — macht der Product Manager selbst. |
| CP | Checkpoint | Die Prüfrunde der Testagenten am Ende eines Meilensteins, Grundlage der Abnahme. |
| PM | Product Manager | Der Agent, der einen Meilenstein plant, steuert und berichtet. |
| DoR / DoD | Definition of Ready / Done | Checklisten: wann ein Paket baureif bzw. fertig ist. |
| D1–D14 | Dialogregeln | Regeln für zielgeführte Gespräche (Profil `dialog`, im Projekt `.claude/rules/dialog.md`). |
| MK1–MK4 | Mehrkanal-Regeln | Ein Gesprächskern über mehrere Kanäle (Profil `dialog`, im Projekt `.claude/rules/mehrkanal.md`). |
| S1–S6 | Sprachregeln | Zusatzregeln für gesprochene Gespräche (Profil `voice`, im Projekt `.claude/rules/dialog-voice.md`, Hypothesen mit Belegstand). |
| T1–T13 | Testregeln | Regeln für Planen, Testen und Nachweisen (`.claude/rules/testen.md`). |
| DB1–DB2 | Bewertungsregeln für Gespräche | Zwei getrennte Urteile je Gespräch, Vergleich zweier Ansätze (nur mit Profil `dialog`). |
| K1–K4 | Kommunikationsregeln | Klartext, Kürzel-Kopfzeile, Einschätzung vs. Entscheidung, erst selbst nachsehen (`.claude/rules/kommunikation.md`). |
| KZ1, KZ2 … | Kennzahl | Gemessene Kennzahl in einer Prüfrunde (neue Projekte; laufende behalten ihre Kürzel). |
| R1–R7 | Tokenregeln | Regeln zum sparsamen Modellverbrauch (`docs/Tokenschonendes-Agentenmodell.md`). |
| M / H | Maschine / Mensch | Spur eines Testfalls: prüft die Maschine oder ein Mensch. |
| Stufe A / Stufe B | Teststufen | A: schneller Klicktest je Paket; B: dauerhafte automatische Tests. |
| pass^k / pass@k | Zuverlässigkeit | In allen k Läufen bestanden / in mindestens einem — Abnahmen zählen nur pass^k. |
| ADR | Entscheidungsnotiz | Festgehaltene Architekturentscheidung mit Alternativenvergleich. |
| RLS | Zugriffsschutz je Zeile | Datenbankregel: jeder sieht nur die Daten, die ihm gehören. |
| CI | Automatische Prüfung im Repository | Läuft bei jedem Hochladen Tests und Prüfungen; „grün" nur mit Lauf-Nummer. |
| MCP | Werkzeug-Anbindung | Schnittstelle, über die Agenten Dienste (Datenbank, Hosting) direkt bedienen. |

## Projekt-Kürzel

| KÜRZEL | Klartext-Name | Eine-Satz-Erklärung |
|---|---|---|
