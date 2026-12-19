# Blaupause: Entwicklungsprozess von der Anforderung bis zum Release

*Idealtypische Struktur für Requirements- und Build-Phase — generisch mit Hinweisen, wo ein Agentensystem andocken kann.*

---

## 1. Das große Bild in einem Satz

Anforderungen werden **top-down zerlegt** (Vision → Epic → Feature → User Story → Task) und **bottom-up in Sprints geliefert**. Die eine Achse ist die *Struktur der Anforderungen* (was gebaut wird), die andere die *Zeitachse der Umsetzung* (wann gebaut wird). Sprints sind Zeitboxen, die sich quer durch die Struktur ziehen.

```
STRUKTUR (Was)                          ZEITACHSE (Wann)
─────────────────                       ─────────────────
Produktvision                           Discovery / Design-Sprints
   └─ Epic                              Development-Sprints (1..n)
        └─ Feature                        └─ jeder Sprint zieht Stories
             └─ User Story                    aus dem Backlog
                  └─ Task                 Test / Hardening
                                          Release
```

---

## 2. Die Artefakt-Hierarchie (Struktur-Achse)

| Ebene | Was es ist | Größe / Horizont | Typische Frage | Wer besitzt es |
|-------|-----------|------------------|----------------|----------------|
| **Vision / Produktziel** | Warum es das Produkt gibt | Quartale–Jahre | Welches Problem lösen wir? | Product Owner / PM |
| **Epic** | Großes Vorhaben, liefert erkennbaren Nutzen, zu groß für einen Sprint | Wochen–Monate | Welche große Fähigkeit bauen wir? | PM |
| **Feature** | Konkrete Funktionalität innerhalb eines Epics | 1–mehrere Sprints | Was kann der Nutzer danach? | PM / PO |
| **User Story** | Kleinster nutzenstiftender Baustein, in 1 Sprint machbar | Stunden–Tage | Was braucht *ein* Nutzer konkret? | PO + Team |
| **Task / Sub-Task** | Technischer Umsetzungsschritt einer Story | Stunden | Wie bauen wir es? | Entwickler |

**Merksatz:** Epic = *Thema*, Feature = *Fähigkeit*, Story = *Nutzenversprechen aus Anwendersicht*, Task = *technischer Handgriff*.

**User-Story-Format:**
> Als *[Rolle]* möchte ich *[Ziel]*, um *[Nutzen]*.

Ergänzt um **Akzeptanzkriterien** (Given/When/Then) — sie machen die Story testbar und sind die Brücke zur Abnahme.

**INVEST** als Qualitätscheck einer Story: **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable.

---

## 3. Der Prozess-Fluss (Zeit-Achse)

### Phase A — Anforderungsaufnahme (Discovery / Inception)
Rohmaterial sammeln: Stakeholder-Interviews, Marktinput, Support-Tickets, Business-Ziele. Ergebnis ist noch unstrukturiert — Probleme, Wünsche, Constraints.
**Output:** Problem-Statements, grobe Epics, erste Priorisierung.

### Phase B — Strukturierung & User Stories
Aus den Rohanforderungen werden Epics → Features → User Stories geschnitten und ins **Product Backlog** gelegt.
**Output:** priorisiertes, grob geschätztes Backlog.

### Phase C — Anforderungsdetaillierung (Backlog Refinement / Grooming)
Laufende Aktivität (kein einmaliges Event): Stories für die nächsten 1–2 Sprints werden verfeinert — Akzeptanzkriterien, Edge Cases, Abhängigkeiten, Schätzung (Story Points). Ziel: „Ready" nach **Definition of Ready (DoR)**.
**Output:** umsetzungsreife Stories „oben" im Backlog.

### Phase D — Design-Sprint(s)
Vorgelagert oder parallel: UX/UI, Architektur, technische Spikes, Prototypen. Klärt *wie* etwas aussehen/funktionieren soll, bevor gebaut wird. Klassischer Design-Sprint (Google) = ~5 Tage von Idee zu getestetem Prototyp.
**Output:** validierte Designs, Architekturentscheidungen, geklärte Unbekannte.

### Phase E — Development-Sprint(s)
Zeitbox (meist 2 Wochen). Team zieht „Ready"-Stories in den Sprint (Sprint Planning), baut, integriert. Ergebnis jedes Sprints = potenziell auslieferbares Inkrement nach **Definition of Done (DoD)**.
**Output:** funktionierendes, integriertes Inkrement.

### Phase F — Test-Sprint(s) / kontinuierliches Testen
**Idealfall:** Testen ist *in* jeden Dev-Sprint eingebettet (Unit, Integration, automatisiert, „shift-left"). Ein separater **Test-/Hardening-Sprint** kommt nur vor größeren Releases dazu (System-, Last-, Regressions-, UAT-Tests).
**Output:** verifiziertes, release-fähiges Produkt.

### Phase G — Abnahme & Release
**Anforderungs-Abnahme** passiert auf zwei Ebenen:
- *Story-Ebene:* Akzeptanzkriterien erfüllt → PO akzeptiert (fortlaufend, im Sprint).
- *Release-Ebene:* User Acceptance Test (UAT) durch Business/Kunde → Freigabe.
**Output:** abgenommenes Release, Sprint Review + Retrospektive schließen die Schleife.

---

## 4. Wie alles zusammenhängt (der rote Faden)

```
Anforderungsaufnahme
        │  (Rohanforderungen)
        ▼
Epics ──► Features ──► User Stories ──► Tasks        ← Struktur/Backlog
        │                    │
        │            Refinement + Akzeptanzkriterien   ← Detaillierung
        │                    │  (Definition of Ready)
        ▼                    ▼
   Design-Sprint  ────►  Development-Sprint  ────►  Test (im Sprint)
   (UX/Arch/Spike)       (Bauen, DoD)              + Hardening-Sprint
                                 │                        │
                                 ▼                        ▼
                         Story-Abnahme (PO)         Release-Abnahme (UAT)
                                 │                        │
                                 └───► Sprint Review / Retro ───► nächster Zyklus
```

**Kernbeziehungen:**
- Eine **Story** gehört zu genau einem **Feature**, ein **Feature** zu einem **Epic**.
- Ein **Sprint** enthält Stories aus *verschiedenen* Epics/Features — Sprints schneiden quer durch die Struktur.
- **Akzeptanzkriterien** verbinden Detaillierung (Phase C) mit Abnahme (Phase G) und Test (Phase F) — sie sind das gemeinsame Vokabular.
- **DoR** ist die Eingangsprüfung *in* den Sprint, **DoD** die Ausgangsprüfung *aus* dem Sprint heraus.

---

## 5. Zwei gängige Betriebsmodelle

**Scrum (Zeitbox-getrieben):** feste Sprints (2 Wo), Planning → Daily → Review → Retro. Gut, wenn Anforderungen in Wellen kommen und Planbarkeit zählt.

**Kanban (Fluss-getrieben):** kein Sprint-Takt, kontinuierlicher Fluss mit WIP-Limits. Gut für Support/Wartung oder wenn Arbeit unregelmäßig eintrifft.

Viele Teams fahren **Scrumban**: Backlog-Struktur + Refinement wie oben, aber kontinuierlicher Fluss statt starrer Zeitboxen. Für ein Agentensystem oft der pragmatischere Rahmen (siehe unten).

---

## 6. Andockpunkte für ein Agentensystem

Hier greifen typischerweise spezialisierte Agenten — jeder Prozessschritt erzeugt ein klar definiertes, maschinenlesbares Artefakt, das der nächste Agent als Input nimmt.

| Prozessschritt | Agenten-Rolle | Input → Output |
|----------------|---------------|----------------|
| Anforderungsaufnahme | **Requirements-Agent** | Roh-Input (Text, Tickets) → strukturierte Problem-Statements |
| Strukturierung | **Backlog-Agent** | Problem-Statements → Epics/Features/Stories im einheitlichen Schema |
| Detaillierung | **Refinement-Agent** | Story → Akzeptanzkriterien (Given/When/Then), Edge Cases, Schätzung |
| Design | **Design/Architektur-Agent** | „Ready"-Story → UI-Skizze, API-Kontrakt, technischer Plan |
| Development | **Coding-Agent(s)** | Story + Design → Code + Unit-Tests |
| Test | **QA/Test-Agent** | Code + Akzeptanzkriterien → Testfälle, Testlauf, Report |
| Abnahme | **Review/Verifikations-Agent** | Inkrement → Abgleich gegen Akzeptanzkriterien, Abnahme-Vorschlag |

**Entwurfsprinzipien, damit das trägt:**
- **Ein Schema pro Artefakt-Ebene.** Epic, Feature, Story, Akzeptanzkriterium als feste, validierbare Datenstruktur (z. B. JSON/YAML mit Pflichtfeldern). Das ist der „Vertrag" zwischen den Agenten.
- **Akzeptanzkriterien sind der Dreh- und Angelpunkt.** Sie sind zugleich Test-Input, Abnahme-Maßstab und Definition of Done. Wenn ein Agent sie sauber generiert, können Test- und Review-Agent voll automatisiert prüfen.
- **DoR / DoD als Gates.** Jeder Übergang zwischen Agenten braucht ein maschinenprüfbares Gate (Story hat alle Pflichtfelder? Tests grün? Kriterien erfüllt?). Menschlicher Review bevorzugt an den Gates, nicht in jedem Schritt.
- **Human-in-the-loop an den Struktur-Entscheidungen.** Epic-Schnitt und Priorisierung bleiben Mensch/PM; die Zerlegung nach unten und die Umsetzung eignen sich stark für Automatisierung.
- **Traceability by design.** Jede Story trägt Referenzen nach oben (Feature/Epic) und nach unten (Tasks, Commits, Tests). So bleibt „warum existiert dieser Code" jederzeit rückverfolgbar — für ein Agentensystem entscheidend für Nachvollziehbarkeit und Debugging.

---

## 7. Kurz-Glossar

- **Backlog** — geordnete Liste aller offenen Anforderungen.
- **Refinement/Grooming** — laufendes Verfeinern von Backlog-Items.
- **Definition of Ready (DoR)** — Checkliste, wann eine Story in einen Sprint darf.
- **Definition of Done (DoD)** — Checkliste, wann Arbeit als fertig gilt.
- **Akzeptanzkriterien** — konkrete, testbare Bedingungen pro Story.
- **Story Points** — relatives Aufwandsmaß.
- **Increment** — auslieferbares Ergebnis eines Sprints.
- **UAT** — User Acceptance Test, Abnahme durch Business/Kunde.
- **Spike** — zeitlich begrenzte Untersuchung zur Klärung von Unbekannten.
