# Glossar — Begriffe des Vorgehensmodells

> Erklärt die **Begriffe und wie sie zusammenhängen**. Für Abkürzungen (PROJ, PKT, CP …) siehe
> `docs/Kuerzel-Legende.md`. Beispiele stammen aus einem realen Projekt (Sprach-Agent-POC).

## 1 Das Bild in zwei Achsen

**Was gebaut wird (Inhalt)** — von groß nach klein:

```
Anforderung (REQ)   „Was muss das System können?"            z. B. REQ-F-02: Firma A sieht nie Daten von Firma B
   └─ Epic           großer fachlicher Block                  EPIC-1 Plattform-Fundament
       └─ Feature (PROJ)   eine Funktion, die man abnehmen kann    PROJ-1 Gerüst + Datenbank
           └─ Paket (PKT)  ein Stück Arbeit für EINEN Agenten     PROJ-1/PKT-2 Datenbank mit Trennung je Firma
               └─ Abnahmekriterium (AC)  „Angenommen … wenn … dann …"
                   └─ Testfall (TC)      prüft genau ein Abnahmekriterium
```

**Wann und wie gebaut wird (Zeit)** — von groß nach klein:

```
Phase = Meilenstein (M0 … M5)      beginnt mit Start Mx, endet mit Checkpoint (CP) und Abnahme Mx
   └─ Welle 0 … n                    Pakete, die gleichzeitig gebaut, gemeinsam getestet und zusammengeführt werden
       └─ Paket-Bearbeitung          ein Agent baut ein Paket am Stück (meist 1–2 Stunden)
```

Die beiden Achsen treffen sich im **Paket**: Es gehört inhaltlich zu genau einem Feature und
zeitlich zu genau einer Welle.

## 2 Feature, Paket, Welle — der Unterschied

| Begriff | Was es ist | Wer sieht es | Größe | Beispiel |
|---|---|---|---|---|
| **Feature** | Eine Funktion mit eigenem Nutzen, die du **abnimmst**. Hat eine eigene Beschreibung in `features/`. | du (Auftraggeber) | meist 1–3 Pakete | PROJ-3 „Testseite + Zugangsschlüssel" |
| **Paket** (auch Story, Arbeitspaket) | Der Teil eines Features, den **ein Agent am Stück** baut und testet. Schnitt so, dass er allein prüfbar ist. | Product Manager, Agenten | 1–2 Stunden | PROJ-3/PKT-1 „Zugangsschlüssel mit Missbrauchsschutz" |
| **Welle** | Eine **Gruppe von Paketen, die gleichzeitig** gebaut werden (höchstens `MAX_PARALLEL_BUILDERS` Agenten parallel), danach gemeinsam getestet und zusammengeführt. Die nächste Welle startet erst danach. | Product Manager | wenige Stunden | M0-Welle 2: Agent, Zugangsschlüssel, Testseite gleichzeitig |
| **Phase / Meilenstein** | Eine Folge von Wellen mit einem prüfbaren Ziel; beginnt mit Start Mx, endet mit Checkpoint und Abnahme Mx. | du | ca. 1–2 Tage | M0 „Fundament + Technik-Test" |

Merksatz: **Features beschreiben, was du bekommst. Pakete beschreiben, wie die Arbeit verteilt wird.
Wellen beschreiben, was gleichzeitig passiert.**

## 3 Rollen

| Rolle | Aufgabe | Modell |
|---|---|---|
| **Auftraggeber** (du) | Anforderungen festlegen, an Gates entscheiden, nur-du-Aufgaben (Konten, Zahlung, Schlüssel) | – |
| **Product Manager** | Verantwortlich für eine ganze Phase: Arbeitsplan, Team, Reihenfolge, Fortschritt, Soll-Ist-Bericht | stärkstes verfügbares |
| **Orchestrator** | Führt im Auftrag des Product Managers eine einzelne Welle aus | wie Product Manager |
| **Builder** (`frontend-dev`, `backend-dev`; mit Profil `voice` zusätzlich `voice-agent-dev`) | Baut ein Paket: Oberfläche / Server und Datenbank / Sprach-Agent | Opus |
| **integrator** | Führt die Pakete einer Welle zusammen und prüft die Nahtstellen | Opus |
| **researcher** | Sucht Fakten, dokumentiert Schnittstellen | Opus |
| **Architekt** (`/architecture`) | Leitet technische Entscheidungen her | Opus |
| **qa-explorer** | Testet ein Paket explorativ gegen seine Abnahmekriterien (Stufe A) | Sonnet |
| **qa-engineer** | Schreibt dauerhafte automatische Tests (Stufe B) | Opus |
| **voice-tester** (nur mit Profil `voice`) | Führt Text-Test und Anrufer-Test aus | Sonnet |
| **quality-auditor** | Prüft unabhängig gegen alle Regeln; ein Fehlschlag sperrt das Gate | Fable |

## 4 Entscheidungspunkte

| Begriff | Bedeutung |
|---|---|
| **Gate** | Entscheidungspunkt, an dem du freigibst. Ohne Freigabe geht es nicht weiter. |
| Start Projekt | Freigabe des Schnitts in Epics, Features und Releases (einmal; früher „Gate 0" / „Tor 0") |
| Design-Gate | Freigabe eines Bildschirm- oder Gesprächsentwurfs vor dem Bau (früher „Tor D") |
| Start Mx | Freigabe des Arbeitsplans eines Meilensteins als ein Entscheidungspaket (früher „Gate 1") |
| Abnahme Mx | Entscheidung am Ende eines Meilensteins; „mit Go/Stopp-Messung" bei Validierungs-Meilensteinen: Go / Go mit Auflagen / No-Go (früher „Gate 2" bzw. „Gate V0/V1/…") |
| POC-Gate | Abschluss der Projektphase POC: alle Abnahmen erfolgreich **und** POC-Kriterien erfüllt → weiter in den MVP? Allgemein: **Phasen-Gate** (früher „Gate V-POC") |
| Release-Gate | Kompletter Probelauf (UAT) vor einem Release (früher „Tor R") |
| Wellen-Prüfung | Freigabe und Abschluss einer Bauwelle innerhalb eines Meilensteins — macht der Product Manager selbst (früher „Tor 1 / Tor 2" einer Welle) |
| **Entscheidungspaket** | Alle Entscheidungen eines Meilensteins gebündelt (E1…En mit Empfehlung, Kosten, Folgen, Einwegtür ja/nein, Folgeaktionen wörtlich); danach setzt der PM mit voller Befugnis im Rahmen um |
| **Checkpoint** (CP) | Die Prüfung am Ende einer Phase, die die Testagenten durchführen — Grundlage des Gates |
| **Eskalation** | Der Product Manager legt dir außerhalb eines Gates eine Entscheidung vor (z. B. > 25 % Zeitüberschreitung, Umfang ändert sich, Einwegtür) |
| **Einwegtür** | Entscheidung, die sich später nicht oder nur teuer ändern lässt: Migration in Produktion, Konto-/Abrechnungseinstellungen, Tarifwechsel, Region/Datenstandort, Anbieterwechsel mit Bindung |
| **Einschätzung Claude** | Empfehlung oder Lesart des Agententeams — immer so markiert und getrennt von Entscheidungen des Menschen |

## 5 Planung und Steuerung

| Begriff | Bedeutung |
|---|---|
| **Arbeitsplan** | Plan des Product Managers für eine Phase: Team, Pakete, Abhängigkeiten, Wellen, Budget, Risiken |
| **Baseline** | Die bei Start Mx freigegebene, eingefrorene Fassung des Arbeitsplans — Vergleichsbasis am Ende |
| **Aktueller Plan** | Die laufend gültige Fassung; darf sich durch Planänderungen von der Baseline entfernen |
| **Planänderung** | Bewusste Änderung durch den Product Manager (schneller / Qualität / Risiko) — wird bei der Abnahme Mx besprochen |
| **Abweichung** | Etwas, das ungeplant passiert ist (Verzögerung, Fix-Runde, Mehrkosten) |
| **Abhängigkeit** | Tätigkeit B kann erst beginnen (oder erst getestet werden), wenn A fertig ist — siehe Abschnitt 6 |
| **Kritischer Pfad** | Die längste Kette voneinander abhängiger Tätigkeiten; sie bestimmt die Mindestdauer der Phase |
| **Welle 0** | Vorbereitung jeder Phase: Konten, Projekte, Schlüssel, Schnittstellen-Dokumentation |
| **Fortschritt (%)** | geplante Stunden fertiger Pakete ÷ geplante Stunden aller Pakete des aktuellen Plans |
| **Abschlussbericht** | Soll-Ist-Vergleich am Ende der Phase, mit allen Deltas |
| **Team-Aufstellung** | Welche Agenten in der Phase arbeiten, mit welchem Modell, für welche Pakete, wie viele Stunden |
| **Shared Kernel** | Gemeinsame Basis, auf die alle zugreifen (Datenbank-Grundgerüst, Anmeldung) — wird nie parallel geändert |
| **Nahtstelle** | Vereinbarte Schnittstelle zwischen zwei Paketen (z. B. was im Zugangsschlüssel steht) |
| **Reißleine** | Feste Abbruchregel, z. B. nach dem zweiten gescheiterten Fix ein stärkeres Modell neu ansetzen |
| **DoR / DoD** | Definition of Ready (ein Paket ist baureif) / Definition of Done (ein Paket ist fertig) |
| **Strang** | Eine eigene Folge von Meilensteinen mit eigenem PM, die mit anderen Strängen auf demselben Repository arbeitet |
| **Plattform-Owner** | Rolle für alles, was mehrere Stränge teilen; entwickelt nichts. Skill `/platform-owner`, Dateien in `docs/plattform/` |
| **Workstream** | Anderes Wort für Strang |
| **Platzhalter-Version** | Vertrags-, Migrations- oder Konfig-Nummer, die ein Builder offen lässt; die endgültige vergibt der Integrator beim Zusammenführen |
| **Research-first** | Vor dem Erfinden recherchieren: 2–3 Research-Agenten, Synthese, Übernehmen-oder-Bauen-Tabelle (Vorgehensmodell §9) |
| **Budget und Dienste** | Datei mit allen Diensten, Monatsbudget je Topf, Hochrechnung und Warnschwelle 75 % — verantwortet von Claude |
| **Entscheidungsnotiz (ADR)** | Festgehaltene Architekturentscheidung mit Alternativenvergleich nach festen Kriterien |

## 6 Drei Arten von Abhängigkeit

| Art | Bedeutung | Folge für die Planung | Beispiel M0 |
|---|---|---|---|
| **Ergebnis-Abhängigkeit** | B braucht das fertige Ergebnis von A | B startet erst, wenn A fertig ist | Datenbank (PKT-2) braucht das Gerüst (PKT-1) |
| **Nahtstellen-Abhängigkeit** | B braucht nur die **Vereinbarung** mit A, nicht A selbst | parallel möglich, sobald die Nahtstelle feststeht; Test erst, wenn beide fertig sind | Testseite und Zugangsschlüssel |
| **Datei-Konflikt** | A und B ändern dieselben Dateien, obwohl sie fachlich unabhängig sind | nicht parallel, sonst überschreiben sie sich | Text-Simulation und Protokoll (beide in `agent/`) |
| **Voraussetzung durch dich** | B braucht etwas, das nur du liefern kannst | B wartet; alles andere läuft weiter | Sprach-Agent braucht deine Schlüssel |

## 7 Tests

| Begriff | Bedeutung |
|---|---|
| **Stufe A** | Schneller Test eines Pakets direkt nach dem Bau, gegen seine Abnahmekriterien |
| **Stufe B** | Dauerhafte automatische Tests, die bei jeder Änderung erneut laufen |
| **Text-Test / Anrufer-Test / Echter Anruf** | Sprachtests (nur mit Profil `voice`): als Text / mit simulierten Anrufern / mit echten Menschen — früher V1/V2/V3; Einzelheiten im Profil (`docs/Voice-Erweiterung-Vorgehensmodell.md` §3) |
| **Profil** | Zuschaltbares Regelpaket für eine Art von Anwendung (`dialog`, `voice`); aktiv ist, was in der `CLAUDE.md` unter `Profile:` steht |
| **M / H** | Testfall prüft die Maschine / ein Mensch |
| **Teststufe schlank / standard / voll** | Wie viel du selbst prüfst (0 / ca. 10–20 Min / ca. 30–60 Min) |
| **Messung** | Ergebnis ist eine Zahl (Antwortzeit, Kosten), kein bestanden/gefallen |
| **Befund** (BUG) | Ein Fehler aus einem Test, nummeriert — steht immer im zentralen Bug-Tracker |
| **Gegenprobe** | Ein Fall, bei dem eine Kennzahl oder ein Prüfmittel rot werden **muss** — beweist, dass es überhaupt misst |
| **pass^k / pass@k** | Zuverlässigkeit eines Verhaltens-Tests: in **allen** k Läufen bestanden / in **mindestens einem**. Abnahmen zählen nur pass^k |
| **Hook** | Automatische Prüfung, die bei jedem Arbeitsschritt eines Agenten mitläuft und ihn stoppen kann (z. B. Konfig-Schutz, Typprüfung, Prüfung vor dem Commit) — eine Sperre statt einer Bitte |
| **Doppelte Prüfung** | Bei jeder Abnahme eines Meilensteins prüfen zwei unabhängige Prüfer ohne gemeinsamen Kontext; beide müssen bestehen |
| **Stiller Fehler** | Ein Fehler, den der Code verschluckt oder hinter einem plausiblen Ersatzwert versteckt (D14) — sucht der Silent-Failure-Hunter |
