# Agenten-Vorgehensmodell: Von der Idee bis zum Release

**Version 1.1 — 19. Dezember 2026** (v1.0 vom 15.07.2026; v1.1 = Kit v3.9: Gate-Begriffe, Entscheidungspaket, Research-first, Kosten und Dienste, Alternativenvergleich, Reihenfolge-Prinzipien, Git-Hoheit)

**Was ist das?** Die Erweiterung des Agentensystems über die reine Entwicklung hinaus: Ideation, Solution- & Release-Scoping, Anforderungsmanagement und Design werden Teil desselben Systems. Dieses Dokument verbindet drei bestehende Blaupausen zu einem Ablauf:

1. `docs/Blaupause-Entwicklungsprozess.md` — die Struktur- und Zeit-Achse (Epic → Story, Discovery → Release)
2. `docs/Agenten-System-Blaupause.md` — das Agenten-Roster, Wellen, Gates, Reißleinen
3. `docs/AI-App-Development-Kit-Methodik.md` — die Kit-Grundprinzipien

**Betriebsmodell (deine Entscheidung vom 15.07.2026): Scrumban mit Wellen.** Kein fester Sprint-Takt — sobald eine Welle abgeschlossen ist, plant der Product Manager die nächste. Der Takt des Systems ist deine Verfügbarkeit an den Gates. *Warum:* Agenten haben keine Meetings und arbeiten in Stunden statt Wochen; feste Zeitboxen würden nur künstliche Wartezeiten erzeugen. Eine Welle **ist** ein Mini-Sprint: Planung → Bauen → Abschluss → Retro; Planung und Abschluss einer Welle prüft der Product Manager selbst (**Wellen-Prüfung**). Du entscheidest je Meilenstein zweimal: **Start Mx** und **Abnahme Mx** (§3).

**Begriffe (v3.9, B2):** Entscheidungspunkte heißen immer **Gate**, nie „Tor". Planungsbegriffe sind nur: Gate, Meilenstein, Epic, Feature, Paket, Welle. Definitionen: `docs/Glossar.md` §4, Kürzel: `docs/Kuerzel-Legende.md`.

---

## 1. Die Artefakt-Hierarchie — abgebildet auf die Kit-Dateien

**Was:** Jede Ebene der Anforderungsstruktur hat genau einen Wohnort im Projekt. Das ist die wichtigste Design-Entscheidung dieses Modells: **Story und verteilbares Arbeitspaket sind dasselbe Artefakt** — es gibt keine Übersetzung zwischen „Anforderungswelt" und „Bauwelt".

| Ebene (Prozess-Blaupause) | Kit-Artefakt | Wohnort | Besitzer |
|---------------------------|--------------|---------|----------|
| Vision / Produktziel | PRD | `docs/PRD.md` | **Du** (mit Produktstratege) |
| Epic | Epic-Eintrag mit Status | `docs/PRD.md` (Roadmap-Teil) + Spalte in `features/INDEX.md` | **Du** (Vorschlag: Produktstratege) |
| Feature | Feature-Spec | `features/PROJ-X-*.md` | Spec-Writer, von dir freigegeben |
| User Story | **= Arbeitspaket** im Paket-Metadaten-Format (Agenten-Blaupause §3.2), ergänzt um die Story-Zeile | Abschnitt `## Paket PKT-n` in der Feature-Spec | Spec-Writer/Refinement, von dir freigegeben |
| Task | interne Schritt-Liste des Builders | im Worktree des Builders, nicht versioniert | Builder |

**Das Story-Format im Paket-Kopf** (Ergänzung zu §3.2 — eine Zeile mehr):

```markdown
## Paket PKT-<Nr>: <Kurzname>
- **Story:** Als <Rolle> möchte ich <Ziel>, um <Nutzen>.
- **Ziel (WAS):** … (alle weiteren Felder unverändert aus §3.2)
```

**Warum:** Die Akzeptanzkriterien (Angenommen/Wenn/Dann) sind bereits der Dreh- und Angelpunkt des Systems — Test-Input für Stufe A, Vorlage für Stufe B, Abnahme-Maßstab bei der Abnahme Mx. Die Story-Zeile ergänzt das *Warum aus Nutzersicht*, damit kein Paket gebaut wird, dessen Nutzen niemand benennen kann. INVEST gilt als Qualitätscheck: Ein Paket, das nicht in eine Welle passt, ist zwei Pakete.

---

## 2. Das erweiterte Rollen-Roster

**Was:** Drei Funktionen kommen zum Roster der Agenten-Blaupause hinzu — keine davon braucht einen neuen Unter-Agenten, sie laufen in der Hauptsitzung auf dem starken Modell:

| Rolle | Läuft als | Modell | Aufgabe | Grenzen |
|-------|-----------|--------|---------|---------|
| **Produktstratege** (erweitert, `/init`) | Hauptsitzung | Fable/Opus | Ideation: Problem-Statements, Epic-Schnitt-**Vorschlag**, Priorisierung P0/P1/P2 — im Grill-Me-Stil, mit Verständnis-Echo + Challenge-Block (§4) | Schlägt vor, entscheidet nie. Epic-Schnitt und Priorisierung sind deine Entscheidungen. |
| **Release-Scoper** (neu, Teil des Produktstrategen) | Hauptsitzung | Fable/Opus | Schneidet Epics in Releases (R1 = MVP, R2, …): Was muss in den ersten Wurf, was kann warten? Pflegt die Backlog-Ordnung. | Scope-Entscheidungen (rein/raus) triffst du bei Start Projekt. |
| **Refinement** (erweitert, Teil von `/write-spec`) | Hauptsitzung | Opus/Fable | Feature → Stories/Pakete schneiden (INVEST), Akzeptanzkriterien schärfen, Testbarkeit prüfen, DoR-Checkliste abhaken | Eine nicht testbare Story ist ein Spec-Fehler und verlässt das Refinement nicht. |
| **UX-Designer** (`/wireframe`, existiert) | Hauptsitzung | Opus | Design-Welle: Wireframe als klickbare HTML-Vorschau, Layout-Fragen im Grill-Me-Stil | Kein Produktionscode. Struktur vor Pixeln. |

Alle übrigen Rollen (Orchestrator, Architekt, Builder, Tester A/B, Integrator, DevOps) unverändert aus der Agenten-Blaupause §2.

**Warum keine neuen Unter-Agenten:** Anforderungsarbeit ist Dialogarbeit mit dir — sie braucht deinen Kontext, nicht Abschottung. Abgeschottet wird erst, wo autonom gebaut und getestet wird.

---

## 3. Der Ablauf: die Gates von der Idee bis zum Release

**Was:** Der komplette Fluss, mit deinen Entscheidungspunkten als Gates (v3.9, B2 — früher „Tor 0/D/1/2/R"):

| Gate | Wer entscheidet | Wann | früher |
|---|---|---|---|
| **Start Projekt** | du | einmal: Schnitt in Epics, Features, Releases | Tor 0 / Gate 0 |
| **Design-Gate** | du | Wireframe bzw. Gesprächsentwurf freigeben | Tor D |
| **Start Mx** | du | Arbeitsplan eines Meilensteins als Entscheidungspaket (§8) | Gate 1 |
| **Wellen-Prüfung** | Product Manager | Freigabe und Abschluss jeder Bauwelle innerhalb des Meilensteins | Tor 1 / Tor 2 einer Welle |
| **Abnahme Mx** | du | Ende des Meilensteins; bei Validierungs-Meilensteinen „mit Go/Stopp-Messung" | Gate 2, Gate V… |
| **POC-Gate** (allgemein: Phasen-Gate) | du | Ende einer Projektphase: weiter in die nächste? | Gate V-POC |
| **Release-Gate** | du | kompletter Probelauf vor einem Release (UAT) | Tor R |

```
IDEATION            Produktstratege: Problem, Zielgruppe, Epic-Vorschlag,
(Phase A/B)         Release-Schnitt (R1/R2), Priorisierung — „Grill Me"
                    + Verständnis-Echo + Challenge-Block (§4)
                         ↓
════ START PROJEKT — SCOPE-FREIGABE ════
Du entscheidest: diese Epics, dieser Release-Schnitt, diese Reihenfolge.
Ergebnis: PRD + Epics in INDEX.md, Status „Roadmap".
                         ↓
REFINEMENT          Spec-Writer je Feature: Interview → Spec → Stories/
(Phase C, laufend)  Pakete im §3.2-Format → DoR-Checkliste (§5).
                    Immer nur für die nächsten 1–2 Wellen — nicht auf
                    Vorrat (Anforderungen ändern sich; Vorratsarbeit
                    ist Token-Verschwendung).
                         ↓
DESIGN-WELLE        Nur für Pakete mit UI oder technischen Unbekannten:
(Phase D)           /architecture + /wireframe (+ Spike bei Unbekanntem).
                    Koordiniert vom Orchestrator wie eine Bau-Welle.
                         ↓
════ DESIGN-GATE — DESIGN-ABNAHME ════
Du klickst das Wireframe im Browser durch und gibst frei.
Ergebnis: Status → „Wireframed" — der Status wird erst NACH deiner
Freigabe gesetzt und ist damit selbst der maschinenprüfbare
Abnahme-Nachweis. Ohne ihn keine Bau-Welle (DoR!).
                         ↓
════ START Mx — ARBEITSPLAN ALS ENTSCHEIDUNGSPAKET (§8) ════
                         ↓
BAU-WELLEN          Exakt nach Agenten-Blaupause §3.3, je Welle:
(Phase E/F)         Wellen-Prüfung (PM) → Builder parallel in Worktrees
                    → Stufe A je Paket → Integration → Stufe B
                    → Wellen-Prüfung (PM, Abschluss).
                         ↓
════ ABNAHME Mx — DEINE ABNAHME (= Story-Abnahme durch den PO) ════
                         ↓
                    RETRO (nach jeder Welle, 5 Minuten): Orchestrator
                    nennt dir: Was lief gut, was hat Token gekostet,
                    welche Regel/Spec-Schärfung verhindert das künftig?
                    Gelerntes wandert in CLAUDE.md oder .claude/rules/ —
                    das System wird mit jeder Welle besser.
                         ↓
════ RELEASE-GATE — RELEASE-ABNAHME (UAT) ════
Vor jedem Release: kompletter Durchlauf mit Testdaten (die „Testfirma"
aus der Kurzanleitung Schritt 7), volles Stufe-B-Netz grün, dann
nimmst du den End-to-End-Fluss selbst ab. Erst danach /deploy.
```

**Warum Gates statt Meetings:** Jedes Gate ersetzt ein Scrum-Ritual — Start Projekt das Product-Planning, Refinement das Grooming, Start Mx das Planning, Abnahme Mx das Review, die Retro die Retrospektive, das Release-Gate den UAT. Der Unterschied: Alles ist asynchron und dateibasiert. Du kannst ein Gate um 7 Uhr morgens oder 23 Uhr abends passieren — das System wartet, ohne Zustand zu verlieren.

**Ergebnis:** Je Meilenstein genau zwei Entscheidungen für dich (Start Mx, Abnahme Mx), dazu Start Projekt, Design-Gate, POC-/Phasen-Gate und Release-Gate; alles dazwischen — auch die Wellen-Prüfungen — läuft autonom nach den Regeln der Agenten-Blaupause.

---

## 4. Verständnis-Echo + Challenge-Block (Pflichtritual vor jeder Freigabe)

**Was:** Vor jedem Gate, an dem du etwas freigibst (Start Projekt, Design-Gate, Start Mx), muss der zuständige Agent über sein Fragetool zwei Dinge liefern, bevor er deine Freigabe entgegennehmen darf:

1. **Verständnis-Echo:** „So habe ich dich verstanden: …" — die Anforderung in eigenen Worten, inklusive dessen, was ausdrücklich **nicht** dazugehört. Du korrigierst, bis das Echo stimmt.
2. **Challenge-Block:** Die zwei größten Risiken oder Schwächen des Vorhabens aus Sicht des Agenten, plus mindestens eine ernstgemeinte Alternative („Einfacher wäre …", „Das Gleiche erreichst du auch mit …"). Erst nach dem Challenge darf die Freigabe-Frage gestellt werden.

**Warum:** Deine Beobachtung ist richtig — das Bestätigen von Vorschlägen („Grill Me") prüft *deine* Klarheit, aber nicht, ob der Agent dich *verstanden* hat, und es lädt nicht dazu ein, die Idee selbst infrage zu stellen. Das Echo fängt Missverständnisse, bevor sie Specs werden; der Challenge fängt teure Ideen, bevor sie Wellen werden. Ein Agent, der nie widerspricht, ist ein Risiko, kein Service.

**Verankerung:** wird als Pflichtabschnitt in die Skills `/init`, `/write-spec` und `/architecture` aufgenommen (siehe §7).

---

## 4b. Der Mensch-Aufgaben-Standard (Verständlichkeits-Regel, 17.07.2026)

**Was:** Jede Aufgabe, die ein Agent dir übergibt — Browsertest zur Abnahme Mx, Login, Kontrolle — kommt als nummeriertes Schritt-für-Schritt-Rezept: (1) exakter Startpunkt (URL oder Klickpfad), (2) was genau zu tun ist, Klick für Klick, mit echten Beispielwerten zum Eintippen, (3) **„Das solltest du sehen:"** — das erwartete sichtbare Ergebnis in Alltagssprache, (4) was du zurückmeldest, falls es anders aussieht. Ein Abnahmekriterium pro Block.

**Warum:** Kryptische Testaufträge („Verifiziere die Persistenz der Step-Confirmations") verlagern Übersetzungsarbeit auf dich — genau die nicht wertstiftende Arbeit, die das System abschaffen soll. **Eine Aufgabe, die bei dir eine Rückfrage auslöst, gilt als Fehler des Agenten, nicht deiner.**

**Vorher: selbst nachsehen (v3.9, V2).** Bevor überhaupt eine Mensch-Aufgabe entsteht, gilt die Reihenfolge aus `kommunikation.md` K4: Connector/Schnittstelle → Claude in Chrome lesen → erst dann fragen. Dir bleiben nur Geheimnisse, Zahlungen, Identitätsnachweise und ausdrückliche Bestätigungen. Offene Mensch-Aufgaben stehen gesammelt in **einer** Liste (`docs/Mensch-Aufgaben.md`), nicht verstreut in Chat und Plänen.

**Ergebnis:** Du kannst jede Mensch-Aufgabe ohne Vorwissen ausführen; verankert im Orchestrator (v2.4, Autonomie-Protokoll).

## 5. Definition of Ready & Definition of Done — die maschinenprüfbaren Prüfstellen

**Was:** Zwei Checklisten, die der Orchestrator **maschinell** prüft — kein Paket betritt eine Welle ohne DoR, keines verlässt sie ohne DoD.

**Definition of Ready (Eingang in die Welle) — jedes Feld muss belegt sein:**

- [ ] Paket im §3.2-Format vollständig (alle Pflichtfelder, inkl. Story-Zeile)
- [ ] Akzeptanzkriterien in Angenommen/Wenn/Dann — jedes beobachtbar im Browser
- [ ] INVEST: klein genug für eine Welle, unabhängig oder mit fixiertem Nahtstellen-Vertrag
- [ ] Bei UI-Paketen: Status „Wireframed" in `INDEX.md` (wird erst nach deiner Freigabe gesetzt — Design-Gate passiert)
- [ ] Abhängigkeiten erfüllt (referenzierte Pakete sind integriert)
- [ ] Mensch-Aktionen benannt (Migration? Login? nichts?)
- [ ] Modell-Empfehlung mit Begründung eingetragen

**Definition of Done (Ausgang aus der Welle) — unverändert die `CLAUDE.md`-Definition, plus:**

- [ ] typecheck + Test + Build grün, im Browser verifiziert, bei Daten mit RLS an *(bestehende Definition)*
- [ ] Stufe A: alle Akzeptanzkriterien bestanden
- [ ] Stufe B: Playwright-Test existiert und läuft grün (Dateiname aus der Spec)
- [ ] Status in Spec + `INDEX.md` aktualisiert
- [ ] Story in der Wellen-Prüfung abgeschlossen; deine Abnahme folgt gebündelt bei Abnahme Mx

**Warum maschinenprüfbar:** Menschlicher Review gehört an die Gates (Inhalt), nicht in die Formalprüfung (Vollständigkeit). Was eine Checkliste prüfen kann, soll nie deine Zeit kosten — und der Orchestrator kann ein unvollständiges Paket ablehnen, ohne dich zu fragen.

---

## 6. Mehrere Produkte, gemeinsame Ressourcen: der Shared Kernel

**Was:** Wenn eine Applikation mehrere Produkte/Module hat (z. B. ein Interview-Modul und ein künftiges Discovery-Modul), die gemeinsame Fundamente nutzen (User-Verwaltung, Auth, Datenbank-Kern), gelten drei Regeln:

1. **Der Shared Kernel gehört niemandem und allen** — deshalb wird er wie eine Frozen Zone behandelt: Änderungen an Auth, User-Admin, gemeinsamen Tabellen oder gemeinsamen UI-Bausteinen laufen **immer sequenziell in einer eigenen Welle**, nie parallel zu anderer Arbeit, und nie beiläufig als Teil eines Produkt-Pakets.
2. **Produkte, die den Kernel nur nutzen, dürfen parallel arbeiten** — der 3-Fragen-Test der Agenten-Blaupause §3.1 gilt unverändert, nur auf Modul-Ebene: keine gemeinsamen Dateien, keine gemeinsamen Schreibzugriffe, Kopplung nur über fixierte Nahtstellen-Verträge (der Kernel *ist* dann ein Vertrag: „Auth liefert dir user_id und Rolle — mehr weißt du nicht").
3. **Ein Orchestrator für alles.** Auch bei mehreren Produkt-Teams plant eine Instanz die Wellen — zwei Bauleiter auf einer Baustelle erzeugen genau die Konflikte, die das System verhindern soll. Braucht der Kernel eine Änderung, die zwei Produkte wollen, entscheidet der Architekt den Vertrag, und die Kernel-Welle läuft vor beiden Produkt-Wellen.

**Warum:** Die teuersten Parallelisierungs-Fehler entstehen nicht in den Produkten, sondern in dem, was sie teilen. Ein exklusiv verwalteter Kernel macht das Teilen sicher — und hält zugleich die Tür offen, später echte Produkt-Teams parallel arbeiten zu lassen. *(Budget-Hinweis: Zwei parallele Produkt-Wellen verdoppeln den Tagesverbrauch — der Parallelitäts-Regler in der `CLAUDE.md` gilt system-weit, nicht pro Produkt.)*

---

## 7. Was zur Umsetzung fehlt (konkrete, kleine Änderungen)

**Was:** Das Modell braucht keine neuen Agenten — nur fünf gezielte Ergänzungen an Bestehendem:

1. **`/init` erweitern:** Epic-Schnitt-Vorschlag + Release-Scoping (R1/R2) + Verständnis-Echo/Challenge-Block als Pflichtschritte; Ergebnis-Format: Epics mit Status in `INDEX.md`.
2. **`/write-spec` erweitern:** Stories im §3.2-Format (inkl. Story-Zeile), INVEST-Check, DoR-Checkliste als Abschluss-Gate, Echo/Challenge vor der Freigabe-Frage.
3. **`/architecture` erweitern:** Echo/Challenge; bei Unbekannten explizit einen Spike als eigenes Mini-Paket vorschlagen statt zu raten.
4. **`/orchestrate` erweitern:** DoR-Prüfung in der Wellen-Prüfung zum Start (unvollständige Pakete ablehnen), Design-Wellen als Wellentyp, Retro-Abschnitt nach dem Wellen-Abschluss, Shared-Kernel-Regel (§6) in die Zerlegungsregeln.
5. **`features/INDEX.md` erweitern:** eine Epic-Spalte und eine Epic-Tabelle (jedes Feature gehört zu genau einem Epic). Kein neuer Status nötig: „Wireframed" wird im Kit erst nach deiner Freigabe gesetzt und ist damit bereits der maschinenprüfbare Design-Abnahme-Nachweis.

**Wie bei den letzten Bausteinen gilt:** Diese Änderungen betreffen `.claude/`; der Agent baut sie selbst ein, committet und pusht (angekündigt, §13) — du tippst keine Befehle ab.

---

## 8. Entscheidungspaket statt Einzelfragen (v3.9, V1, K-T2)

**Was:** Je **Start Mx** legt der Product Manager **alle** für den Meilenstein nötigen Entscheidungen gebündelt vor (Vorlage `docs/templates/Entscheidungsvorlage-Template.md`; die Ausgestaltung steht im Skill `/product-manager`):
- Entscheidungen nummeriert **E1…En**, je Zeile Optionen, Empfehlung, Kosten, Folgen, **Einwegtür ja/nein**; Antwortform „alle wie empfohlen" ist möglich.
- **Prüfbudget-Rahmen** je Checkpoint (z. B. „bis 8 USD inkl. Nachprüfungen") und **Folgeaktionen wörtlich** (Push auf `main`, Bereitstellung welches Dienstes, Migration Nr., Modellläufe bis Betrag X, Bedingungen). Der PM zitiert diese Zeile bei jeder Aktion.
- Deine Entscheidung geht **sofort** mit Zeitpunkt und Wortlaut in die Spec bzw. ins Entscheidungslog (`kommunikation.md` K3).

Danach setzt der PM **mit voller Befugnis** um, solange **Budget-Rahmen, Projektumfang und Vorhaben** eingehalten sind — auch Wellen-Prüfungen, Teststufen innerhalb des Rahmens und Planänderungen, die das Ergebnis schneller, besser oder sicherer machen (im Abschlussbericht begründet). Rückfragen nur bei: Budget-Überschreitung, Umfangsänderung, Einwegtür außerhalb des Pakets, Geheimnis/Zahlung/Identität.

**Einwegtür-Liste (immer einzeln von dir, wenn nicht ausdrücklich im Paket):** Datenbank-Migration in Produktion · Konto- und Abrechnungseinstellungen · Tarifwechsel · Region / Datenstandort · Anbieterwechsel mit Bindung (Vertrag, Datenexport, Rufnummer).

**Warum:** Einzelfragen zwischen den Gates holen dich für Kleinigkeiten zurück; in einem realen Projekt wurden Prüfläufe einzeln erfragt, obwohl alle unter dem Richtwert lagen, und ein Bau startete aus einer Chat-Entscheidung ohne Arbeitsplan.

**Prüfsatz:** Im Abschlussbericht steht die Zahl der Rückfragen außerhalb von Start Mx und Abnahme Mx — **Ziel 0**, jede einzelne begründet.

## 9. Erst recherchieren, dann erfinden (v3.9, V3, K-T7)

**Was:** „Kopieren ist die sicherste Innovation." Der Product Manager startet ein Recherche-Team (2–3 Research-Agenten mit unterschiedlichem Blickwinkel, parallel, danach eine moderierte Synthese) bei diesen **Auslösern**: Projektstart · Epic-Start · Feature mit Neuland · **dieselbe Befundklasse zum dritten Mal**. Pflichtfragen: *Hat das schon jemand gemacht? Was hat funktioniert, was nicht? Was übernehmen wir? Was müssen wir selbst definieren oder bauen?* Ergebnis: Synthese-Bericht mit **Übernehmen-oder-Bauen-Tabelle**, Teil des Entscheidungspakets (§8). Jeder Researcher bekommt eine Auftragsdatei mit Budget und Schreibbereich; Quellen des Menschen (Mails, Unterlagen) sammelt der PM vorher. Ablauf und Vorlagen: Skill `.claude/skills/research/`, `docs/templates/Research-Auftrag-Template.md`.

**Warum:** In einem realen Projekt entstanden sechs Befunde aus eigenen Erfindungen (Namen und Uhrzeiten am Telefon), für die es branchenübliche Muster gab (Buchstabiertafel, Wiederholungsgrenze).

**Prüfsatz:** Start Mx eines Meilensteins mit neuem Epic ist ohne Synthese-Bericht nicht entscheidungsreif; jede Architekturentscheidung zeigt auf eine Zeile der Übernehmen-oder-Bauen-Tabelle.

## 10. Kosten und Dienste verantwortet Claude (v3.9, B9, F1)

**Was:** Neben den Modellkosten (T11) führt jedes Projekt `docs/Budget-und-Dienste.md` (Vorlage `docs/templates/Budget-und-Dienste-Template.md`): alle Dienste (bezahlt / gratis mit Kontingent / geplant), **Monatsbudget je Topf**, **Hochrechnung** bis Monatsende mit offengelegten Annahmen, Änderungslog. Claude rechnet hoch und prüft den Stand selbst (K4: über Connector oder Chrome lesen). Ab **75 %** eines Budgets oder Kontingents warnt der PM mit Empfehlung, bevor der Bau stoppt. **Bei jedem Tarif- oder Dienstewechsel** liest der PM alle Budgets, Limits und Kontingente der Einstellungsseite und legt sie als Einstellung vor — „unbelegt" in einer Kostenrechnung ist ein offener Punkt, kein Wert.

**Warum:** In einem realen Projekt war Rechenzeit der Build-Plattform „gratis, nicht berechnet" und stoppte den Bau zweimal; nach einem Tarifwechsel stand ein Budget weiter auf 0 USD und sperrte die Läufe.

**Prüfsatz:** Jeder Arbeitsplan nennt je Dienst Budget und Hochrechnung; jeder Abschlussbericht nennt Soll-Ist je Topf.

## 11. Architektur nur nach Alternativenvergleich, kein Lock-in (v3.9, B22)

**Was:** Eine Architekturentscheidung (Anbieter, Modell, Bezugsweg, Laufzeit, Datenablage) fällt nur nach einem Vergleich von mindestens zwei Alternativen mit **festen Kriterien**: Datenverarbeitung/Region, Kosten, Verfügbarkeit, Umbauaufwand, Anbieterbindung. **Kein Lock-in** bei Cloud- und Modellanbieter: Modelle und Dienste liegen hinter einer eigenen Schnittstelle, so dass ein Wechsel eine Konfigurationsänderung ist. Festgehalten als Entscheidungsnotiz (Vorlage `docs/templates/ADR-Template.md`). Builder dürfen Architektur nur als „Vorschlag, umkehrbar" festlegen; die Entscheidung gehört ins Entscheidungspaket (§8).

**Warum:** Ein Bezugsweg wurde in einem realen Projekt „aus Bequemlichkeit" gewählt; ein anderes Mal entschieden Builder nachts eine Architektur mit.

**Prüfsatz:** Jede Entscheidungsnotiz enthält die Kriterientabelle mit mindestens zwei Alternativen.

## 12. Reihenfolge der Meilensteine (v3.9, B29)

**Was:** Drei Prinzipien für den Schnitt und die Reihenfolge der Meilensteine (`docs/Meilensteine.md`):
1. **Risiko zuerst:** Die riskanteste offene Annahme wird im frühesten möglichen Meilenstein geprüft — vor allem, was teuer wäre, falls sie fällt.
2. **Testwerkzeug vor Funktion:** Prüfmittel (Simulatoren, Messläufe, Testdaten) werden vor der Funktion gebaut, die sie prüfen sollen, und bekommen eine eigene Abnahme.
3. **Vorlaufzeiten früh anstoßen:** Aufgaben mit Vorlauf (Anträge, Konten, Rufnummern, Freischaltungen) werden im ersten Meilenstein angestoßen, auch wenn sie erst später gebraucht werden.

Je Abnahme Mx steht im Meilenstein-Dokument die Zeile **„Muss vorher erledigt sein (Status Approved)"**.

**Prüfsatz:** Jeder Meilenstein nennt die Annahme, die er prüft, und seine Vorbedingungen.

## 13. Git-Hoheit (v3.9, B1)

**Was:** Agenten committen und pushen selbst — angekündigt, nie mit `--force`. Den Merge auf `main` bzw. einen Release-Zweig verantwortet der Product Manager (ausgeführt vom Integrator). Migrationen wendet der Agent über den Datenbank-Zugang an; eine Migration in Produktion ist eine Einwegtür (§8). Du tippst nie Befehle ab. Regeln für mehrere Stränge auf einem Repo: `.claude/rules/general.md`.

## 14. Init aus Bestandsdokument (v3.10, aus der Voice-Erweiterung in den Kern gehoben)

**Was:** Liegen die Anforderungen schon in einem Dokument vor (Konzept, Leitfaden, Pflichtenheft),
führt `/init` **kein** Interview. Ablauf:

1. **Lesen:** Der Agent liest das/die Quelldokument(e) vollständig.
2. **Entwürfe erzeugen**, ohne Rückfrage:
   - `docs/PRD.md` (Vision, Zielgruppe, Epics, Roadmap, Erfolgskriterien, Constraints, Non-Goals),
   - `docs/requirements.md` mit `REQ-<Bereich>-<Nr>` je Anforderung (T1-Format),
   - `features/INDEX.md` (Epics-Tabelle + Features, Status „Roadmap"),
   - `docs/Golden-Thread.md`, `docs/Meilensteine.md` (§12, Vorlage `docs/templates/Meilensteine-Template.md`).
3. **Herkunft je Zeile** (keine Lücke still füllen): Jede Anforderung trägt `Quelle: <Dokument>, <Abschnitt>`.
   Was im Quelldokument fehlt oder sich widerspricht, wird **nicht** aufgefüllt, sondern als
   `LÜCKE:` bzw. `WIDERSPRUCH:` eingetragen.
4. **Nur die Lücken fragen:** eine Frage je Lücke, mit Empfehlung (Grill-Me), gebündelt in **einem**
   Fragebogen statt einzeln.
5. **Echo + Challenge + Start Projekt** wie gewohnt (§4).

**Warum:** Das Interview von `/init` fragt ab, was schon geschrieben steht — genau die nicht
wertstiftende Arbeit, die das System abschaffen soll. Die Herkunftszeile verhindert, dass der Agent
„plausible" Anforderungen erfindet, die niemand bestellt hat.

**Ergebnis:** Vom Konzept zu Start Projekt in einem Durchgang; dein Input = Lückenfragen + Freigabe.

**Prüfsatz:** Jede Zeile in `docs/requirements.md` trägt eine `Quelle:`-Angabe oder ist als `LÜCKE:` / `WIDERSPRUCH:` markiert.

## 15. Abnahme Mx mit Go/Stopp-Messung und Phasen-Gate (v3.10, aus der Voice-Erweiterung in den Kern gehoben)

**Was:** Für Vorhaben, die etwas **beweisen** sollen (POC, Spike, Pilot), ist die Abnahme eines
Validierungs-Meilensteins eine **Abnahme Mx mit Go/Stopp-Messung**; am Ende der Phase steht das
**POC-Gate** (früher „Tor V" bzw. „Gate V0 … V-POC"). Das Release-Gate bleibt für Releases.

**Was der Orchestrator vorlegt:**
1. **Messbericht** je Erfolgskriterium: Ziel · gemessen · Anzahl Fälle · je Variante (z. B. Sprache, Kanal, Modell).
2. **Kosten Soll-Ist** (T11) und **offene Befunde**.
3. **Echo + Challenge** (§4), inkl. der Frage: „Was würde das Ergebnis kippen?"
4. **Empfehlung:** **Go** · **Go mit Auflagen** (welche, bis wann) · **No-Go** mit Ausweichpfad
   (z. B. anderes Modell, anderer Anbieter, Scope kleiner).

**Regel:** Ein Kriterium ohne Messung gilt als **nicht erfüllt**, nicht als „vermutlich ok".
Zielwerte werden vor der Messung festgelegt und danach nicht verschoben (T11-Logik).

**Warum:** Ein POC endet nicht mit einer Abnahme, sondern mit einer Entscheidung, ob weiter
investiert wird. Ohne festes Gate wird diese Entscheidung aus dem Bauch getroffen.

**Ergebnis:** Jeder Meilenstein endet mit einer gemessenen, dokumentierten Entscheidung von dir.

**Prüfsatz:** Der Messbericht hat je Erfolgskriterium eine Zeile mit Ziel, Messwert und Fallzahl; ein Kriterium ohne Messwert steht als „nicht erfüllt" da.

---

## Die Kernaussagen auf einen Blick

```
1. Story = Arbeitspaket (§3.2 + Story-Zeile). Eine Sprache von der
   Anforderung bis zum Test — keine Übersetzungsverluste.
2. Scrumban mit Wellen: kein Sprint-Takt, dein Gate-Rhythmus ist der Takt.
3. Gates: Start Projekt · Design-Gate · je Meilenstein Start Mx und
   Abnahme Mx · POC-/Phasen-Gate · Release-Gate. Wellen-Prüfungen macht
   der PM. Dazwischen: autonom. Struktur-Entscheidungen (Epics,
   Priorität, Scope) bleiben immer bei dir.
4. Echo + Challenge vor jeder Freigabe: Der Agent beweist Verständnis
   und widerspricht einmal ernsthaft, bevor du entscheidest.
5. DoR/DoD sind maschinenprüfbar — Formalprüfung kostet nie deine Zeit.
6. Refinement nur für 1–2 Wellen im Voraus — nie auf Vorrat.
7. Shared Kernel: sequenziell und exklusiv. Produkte parallel,
   Fundamente nie. Ein Orchestrator für alles.
8. Retro nach jeder Welle: Gelerntes wandert in CLAUDE.md/rules —
   das System wird mit jedem Durchlauf besser.
9. Ein Entscheidungspaket je Start Mx, danach volle Umsetzungsbefugnis
   im Rahmen von Budget, Umfang und Vorhaben (§8).
10. Erst recherchieren, dann erfinden (§9); Architektur nur nach
   Alternativenvergleich, kein Lock-in (§11).
11. Kosten aller Dienste plant und rechnet Claude hoch (§10).
```

---

## Glossar (nur die neuen Begriffe — Rest siehe die beiden Blaupausen)

- **Epic / Feature / User Story / Task** — die Anforderungs-Ebenen von grob nach fein; siehe `Blaupause-Entwicklungsprozess.md` §2.
- **Backlog** — die geordnete Liste aller offenen Anforderungen; lebt in `features/INDEX.md` (Reihenfolge = Priorität).
- **Refinement** — das laufende Verfeinern der nächsten Stories bis zur Baureife (DoR).
- **DoR / DoD** — Definition of Ready/Done: die Checklisten am Eingang und Ausgang jeder Welle (§5).
- **Design-Welle** — eine Welle, die statt Code Wireframes, Architektur-Entscheidungen oder Spike-Ergebnisse liefert.
- **Spike** — eine zeitlich begrenzte Untersuchung, um eine technische Unbekannte zu klären, bevor gebaut wird.
- **Verständnis-Echo / Challenge-Block** — das Pflichtritual vor jeder Freigabe (§4).
- **Shared Kernel** — die von mehreren Produkten gemeinsam genutzten Fundamente (Auth, User-Verwaltung, DB-Kern); wird exklusiv und sequenziell gepflegt.
- **UAT** — User Acceptance Test: dein kompletter Probelauf vor dem Release (Release-Gate).
- **Retro(spektive)** — der kurze Rückblick nach jeder Welle: Was verbessern wir am System selbst?
- **Scrumban** — Backlog-Disziplin wie Scrum, aber kontinuierlicher Fluss statt fester Sprint-Zeitboxen.
