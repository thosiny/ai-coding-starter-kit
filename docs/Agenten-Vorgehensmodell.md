# Agenten-Vorgehensmodell: Von der Idee bis zum Release

**Version 1.0 — 15. Juli 2026**

**Was ist das?** Die Erweiterung des Agentensystems über die reine Entwicklung hinaus: Ideation, Solution- & Release-Scoping, Anforderungsmanagement und Design werden Teil desselben Systems. Dieses Dokument verbindet drei bestehende Blaupausen zu einem Ablauf:

1. `docs/Blaupause-Entwicklungsprozess.md` — die Struktur- und Zeit-Achse (Epic → Story, Discovery → Release)
2. `docs/Agenten-System-Blaupause.md` — das Agenten-Roster, Wellen, Tore, Reißleinen
3. `docs/AI-App-Development-Kit-Methodik.md` — die Kit-Grundprinzipien

**Betriebsmodell (deine Entscheidung vom 15.07.2026): Scrumban mit Wellen.** Kein fester Sprint-Takt — sobald eine Welle abgenommen ist, plant der Orchestrator die nächste. Der Takt des Systems ist deine Verfügbarkeit an den Toren. *Warum:* Agenten haben keine Meetings und arbeiten in Stunden statt Wochen; feste Zeitboxen würden nur künstliche Wartezeiten erzeugen. Eine Welle **ist** ein Mini-Sprint: Planung (Tor 1) → Bauen → Abnahme (Tor 2) → Retro.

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

**Warum:** Die Akzeptanzkriterien (Angenommen/Wenn/Dann) sind bereits der Dreh- und Angelpunkt des Systems — Test-Input für Stufe A, Vorlage für Stufe B, Abnahme-Maßstab an Tor 2. Die Story-Zeile ergänzt das *Warum aus Nutzersicht*, damit kein Paket gebaut wird, dessen Nutzen niemand benennen kann. INVEST gilt als Qualitätscheck: Ein Paket, das nicht in eine Welle passt, ist zwei Pakete.

---

## 2. Das erweiterte Rollen-Roster

**Was:** Drei Funktionen kommen zum Roster der Agenten-Blaupause hinzu — keine davon braucht einen neuen Unter-Agenten, sie laufen in der Hauptsitzung auf dem starken Modell:

| Rolle | Läuft als | Modell | Aufgabe | Grenzen |
|-------|-----------|--------|---------|---------|
| **Produktstratege** (erweitert, `/init`) | Hauptsitzung | Fable/Opus | Ideation: Problem-Statements, Epic-Schnitt-**Vorschlag**, Priorisierung P0/P1/P2 — im Grill-Me-Stil, mit Verständnis-Echo + Challenge-Block (§4) | Schlägt vor, entscheidet nie. Epic-Schnitt und Priorisierung sind deine Entscheidungen. |
| **Release-Scoper** (neu, Teil des Produktstrategen) | Hauptsitzung | Fable/Opus | Schneidet Epics in Releases (R1 = MVP, R2, …): Was muss in den ersten Wurf, was kann warten? Pflegt die Backlog-Ordnung. | Scope-Entscheidungen (rein/raus) triffst du an Tor 0. |
| **Refinement** (erweitert, Teil von `/write-spec`) | Hauptsitzung | Opus/Fable | Feature → Stories/Pakete schneiden (INVEST), Akzeptanzkriterien schärfen, Testbarkeit prüfen, DoR-Checkliste abhaken | Eine nicht testbare Story ist ein Spec-Fehler und verlässt das Refinement nicht. |
| **UX-Designer** (`/wireframe`, existiert) | Hauptsitzung | Opus | Design-Welle: Wireframe als klickbare HTML-Vorschau, Layout-Fragen im Grill-Me-Stil | Kein Produktionscode. Struktur vor Pixeln. |

Alle übrigen Rollen (Orchestrator, Architekt, Builder, Tester A/B, Integrator, DevOps) unverändert aus der Agenten-Blaupause §2.

**Warum keine neuen Unter-Agenten:** Anforderungsarbeit ist Dialogarbeit mit dir — sie braucht deinen Kontext, nicht Abschottung. Abgeschottet wird erst, wo autonom gebaut und getestet wird.

---

## 3. Der Ablauf: Fünf Tore von der Idee bis zum Release

**Was:** Der komplette Fluss, mit deinen Entscheidungspunkten als Tore. Tor 1 und Tor 2 kennst du bereits — davor kommen Tor 0 und Tor D, dahinter Tor R:

```
IDEATION            Produktstratege: Problem, Zielgruppe, Epic-Vorschlag,
(Phase A/B)         Release-Schnitt (R1/R2), Priorisierung — „Grill Me"
                    + Verständnis-Echo + Challenge-Block (§4)
                         ↓
════ TOR 0 — SCOPE-FREIGABE ════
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
════ TOR D — DESIGN-ABNAHME ════
Du klickst das Wireframe im Browser durch und gibst frei.
Ergebnis: Status → „Wireframed" — der Status wird erst NACH deiner
Freigabe gesetzt und ist damit selbst der maschinenprüfbare
Abnahme-Nachweis. Ohne ihn keine Bau-Welle (DoR!).
                         ↓
BAU-WELLE           Exakt nach Agenten-Blaupause §3.3:
(Phase E/F)         Tor 1 (Wellenplan) → Builder parallel in Worktrees
                    → Stufe A je Paket → Integration → Stufe B
                    → Tor 2 (deine Abnahme = Story-Abnahme durch den PO).
                         ↓
                    RETRO (nach jeder Welle, 5 Minuten): Orchestrator
                    nennt dir: Was lief gut, was hat Token gekostet,
                    welche Regel/Spec-Schärfung verhindert das künftig?
                    Gelerntes wandert in CLAUDE.md oder .claude/rules/ —
                    das System wird mit jeder Welle besser.
                         ↓
════ TOR R — RELEASE-ABNAHME (UAT) ════
Vor jedem Release: kompletter Durchlauf mit Testdaten (die „Testfirma"
aus der Kurzanleitung Schritt 7), volles Stufe-B-Netz grün, dann
nimmst du den End-to-End-Fluss selbst ab. Erst danach /deploy.
```

**Warum Tore statt Meetings:** Jedes Tor ersetzt ein Scrum-Ritual — Tor 0 das Product-Planning, Refinement das Grooming, Tor 1 das Sprint Planning, Tor 2 das Review, die Retro die Retrospektive, Tor R den UAT. Der Unterschied: Alles ist asynchron und dateibasiert. Du kannst ein Tor um 7 Uhr morgens oder 23 Uhr abends passieren — das System wartet, ohne Zustand zu verlieren.

**Ergebnis:** Fünf klar definierte Entscheidungspunkte für dich; alles dazwischen läuft autonom nach den Regeln der Agenten-Blaupause.

---

## 4. Verständnis-Echo + Challenge-Block (Pflichtritual vor jeder Freigabe)

**Was:** Vor jedem Tor, an dem du etwas freigibst (0, D, 1), muss der zuständige Agent über sein Fragetool zwei Dinge liefern, bevor er deine Freigabe entgegennehmen darf:

1. **Verständnis-Echo:** „So habe ich dich verstanden: …" — die Anforderung in eigenen Worten, inklusive dessen, was ausdrücklich **nicht** dazugehört. Du korrigierst, bis das Echo stimmt.
2. **Challenge-Block:** Die zwei größten Risiken oder Schwächen des Vorhabens aus Sicht des Agenten, plus mindestens eine ernstgemeinte Alternative („Einfacher wäre …", „Das Gleiche erreichst du auch mit …"). Erst nach dem Challenge darf die Freigabe-Frage gestellt werden.

**Warum:** Deine Beobachtung ist richtig — das Bestätigen von Vorschlägen („Grill Me") prüft *deine* Klarheit, aber nicht, ob der Agent dich *verstanden* hat, und es lädt nicht dazu ein, die Idee selbst infrage zu stellen. Das Echo fängt Missverständnisse, bevor sie Specs werden; der Challenge fängt teure Ideen, bevor sie Wellen werden. Ein Agent, der nie widerspricht, ist ein Risiko, kein Service.

**Verankerung:** wird als Pflichtabschnitt in die Skills `/init`, `/write-spec` und `/architecture` aufgenommen (siehe §7).

---

## 4b. Der Mensch-Aufgaben-Standard (Verständlichkeits-Regel, 17.07.2026)

**Was:** Jede Aufgabe, die ein Agent dir übergibt — Browsertest an Tor 2, Login, Kontrolle — kommt als nummeriertes Schritt-für-Schritt-Rezept: (1) exakter Startpunkt (URL oder Klickpfad), (2) was genau zu tun ist, Klick für Klick, mit echten Beispielwerten zum Eintippen, (3) **„Das solltest du sehen:"** — das erwartete sichtbare Ergebnis in Alltagssprache, (4) was du zurückmeldest, falls es anders aussieht. Ein Abnahmekriterium pro Block.

**Warum:** Kryptische Testaufträge („Verifiziere die Persistenz der Step-Confirmations") verlagern Übersetzungsarbeit auf dich — genau die nicht wertstiftende Arbeit, die das System abschaffen soll. **Eine Aufgabe, die bei dir eine Rückfrage auslöst, gilt als Fehler des Agenten, nicht deiner.**

**Ergebnis:** Du kannst jede Mensch-Aufgabe ohne Vorwissen ausführen; verankert im Orchestrator (v2.4, Autonomie-Protokoll).

## 5. Definition of Ready & Definition of Done — die maschinenprüfbaren Gates

**Was:** Zwei Checklisten, die der Orchestrator **maschinell** prüft — kein Paket betritt eine Welle ohne DoR, keines verlässt sie ohne DoD.

**Definition of Ready (Tor in die Welle) — jedes Feld muss belegt sein:**

- [ ] Paket im §3.2-Format vollständig (alle Pflichtfelder, inkl. Story-Zeile)
- [ ] Akzeptanzkriterien in Angenommen/Wenn/Dann — jedes beobachtbar im Browser
- [ ] INVEST: klein genug für eine Welle, unabhängig oder mit fixiertem Nahtstellen-Vertrag
- [ ] Bei UI-Paketen: Status „Wireframed" in `INDEX.md` (wird erst nach deiner Freigabe gesetzt — Tor D passiert)
- [ ] Abhängigkeiten erfüllt (referenzierte Pakete sind integriert)
- [ ] Mensch-Aktionen benannt (Migration? Login? nichts?)
- [ ] Modell-Empfehlung mit Begründung eingetragen

**Definition of Done (Tor aus der Welle) — unverändert die `CLAUDE.md`-Definition, plus:**

- [ ] typecheck + Test + Build grün, im Browser verifiziert, bei Daten mit RLS an *(bestehende Definition)*
- [ ] Stufe A: alle Akzeptanzkriterien bestanden
- [ ] Stufe B: Playwright-Test existiert und läuft grün (Dateiname aus der Spec)
- [ ] Status in Spec + `INDEX.md` aktualisiert
- [ ] Story von dir an Tor 2 abgenommen

**Warum maschinenprüfbar:** Menschlicher Review gehört an die Tore (Inhalt), nicht in die Formalprüfung (Vollständigkeit). Was eine Checkliste prüfen kann, soll nie deine Zeit kosten — und der Orchestrator kann ein unvollständiges Paket ablehnen, ohne dich zu fragen.

---

## 6. Mehrere Produkte, gemeinsame Ressourcen: der Shared Kernel

**Was:** Wenn eine Applikation mehrere Produkte/Module hat (z. B. BPA-Interviews und ein künftiges Discovery-Kit), die gemeinsame Fundamente nutzen (User-Verwaltung, Auth, Datenbank-Kern), gelten drei Regeln:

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
4. **`/orchestrate` erweitern:** DoR-Prüfung vor Tor 1 (unvollständige Pakete ablehnen), Design-Wellen als Wellentyp, Retro-Abschnitt nach Tor 2, Shared-Kernel-Regel (§6) in die Zerlegungsregeln.
5. **`features/INDEX.md` erweitern:** eine Epic-Spalte und eine Epic-Tabelle (jedes Feature gehört zu genau einem Epic). Kein neuer Status nötig: „Wireframed" wird im Kit erst nach deiner Freigabe gesetzt und ist damit bereits der maschinenprüfbare Design-Abnahme-Nachweis.

**Wie bei den letzten Bausteinen gilt:** Diese Änderungen betreffen `.claude/` (für dich schreibgeschützt in Cowork) — sie werden als installationsfertige Kopien in `docs/agenten-bausteine/` bereitgestellt und von dir mit einem Copy-&-Paste-Block installiert.

---

## Die Kernaussagen auf einen Blick

```
1. Story = Arbeitspaket (§3.2 + Story-Zeile). Eine Sprache von der
   Anforderung bis zum Test — keine Übersetzungsverluste.
2. Scrumban mit Wellen: kein Sprint-Takt, dein Tor-Rhythmus ist der Takt.
3. Fünf Tore: 0 Scope · D Design · 1 Wellenplan · 2 Abnahme · R Release.
   Dazwischen: autonom. Struktur-Entscheidungen (Epics, Priorität, Scope)
   bleiben immer bei dir.
4. Echo + Challenge vor jeder Freigabe: Der Agent beweist Verständnis
   und widerspricht einmal ernsthaft, bevor du entscheidest.
5. DoR/DoD sind maschinenprüfbar — Formalprüfung kostet nie deine Zeit.
6. Refinement nur für 1–2 Wellen im Voraus — nie auf Vorrat.
7. Shared Kernel: sequenziell und exklusiv. Produkte parallel,
   Fundamente nie. Ein Orchestrator für alles.
8. Retro nach jeder Welle: Gelerntes wandert in CLAUDE.md/rules —
   das System wird mit jedem Durchlauf besser.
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
- **UAT** — User Acceptance Test: dein kompletter Probelauf vor dem Release (Tor R).
- **Retro(spektive)** — der kurze Rückblick nach jeder Welle: Was verbessern wir am System selbst?
- **Scrumban** — Backlog-Disziplin wie Scrum, aber kontinuierlicher Fluss statt fester Sprint-Zeitboxen.
