# PROJ-X: Feature Name

## Status: Planned
**Epic:** EPIC-X
**Created:** YYYY-MM-DD
**Last Updated:** YYYY-MM-DD

## Dependencies
- None

## User Stories
- As a [user type], I want to [action] so that [goal]

## Out of Scope
<!-- What this feature explicitly does NOT cover. Critical for developer handoffs. -->
- _Example: Bulk operations (deferred to P1 — PROJ-X)_
- _Example: Admin view of other users' data (separate admin feature)_

## Acceptance Criteria

**Format:** Angenommen [Vorbedingung] / Wenn [Aktion] / Dann [Ergebnis]

- [ ] Angenommen [Vorbedingung], wenn [Aktion], dann [Ergebnis]
- [ ] Angenommen [Vorbedingung], wenn [Aktion], dann [Ergebnis]

## Edge Cases
- What happens when...?
- How do we handle...?

## Technical Requirements (optional)
- Performance: < 200ms response time
- Security: Authentication required
- Browser Support: Chrome, Firefox, Safari

## Arbeitspakete (Stories — dispatchable units)
<!-- Added by /write-spec for the next 1–2 waves. Story = work package = same artifact.
     Format: Agenten-System-Blaupause §3.2. DoR: every field filled, criteria observable,
     UI packages need status "Wireframed" before entering a wave. -->

### Paket PKT-1: <Kurzname>
- **Story-ID:** PROJ-<n>/PKT-1  <!-- v2.8 Pflichtfeld (T1): projektweit eindeutige Story-Nummer. Der Abdeckungs-Report liest genau diese Zeile. -->
- **Anforderungen:** REQ-<…>, REQ-<…>  <!-- v2.8 Pflichtfeld (T1): welche Anforderungen aus docs/requirements.md diese Story erfüllt. KEINE STORY OHNE ANFORDERUNGS-BEZUG. Findet sich keine passende Anforderung, ist entweder die Anforderung nicht geschrieben (nachtragen) oder die Story nicht begründet (streichen). -->
- **Story:** Als <Rolle> möchte ich <Ziel>, um <Nutzen>.
- **Erwarteter Mehrwert (messbar):** <Der „um …"-Teil der Story als PRÜFBARE Aussage — woran erkennt der Mensch, dass der Nutzen eingetreten ist? Wird im Stufe-A-Test ausdrücklich abgehakt. Beispiel: „BO braucht für die Freigabe eines Prozessnamens keinen zweiten Klickpfad mehr — sichtbar am Inline-Bestätigen." (v2.7 Pflichtfeld)>
- **Funktionale Anforderungen (WAS):** <beobachtbares Verhalten, ein Satz je Anforderung>
- **Technische Anforderungen (WIE-Rahmen):** <verbindliche technische Auflagen für dieses Paket: Route/Client-Typ (user-scoped vs. service-role), Tool-Use statt Marker, RLS, Migrationen, betroffene Verträge, Performance/Sicherheit. Kein Lösungsdesign — das macht /architecture; hier nur die nicht verhandelbaren Rahmen. (v2.7 Pflichtfeld)>
- **Abnahmekriterien:** (Verweis auf die Kriterien oben oder eigene Teilmenge — jedes AC wird zu mindestens einem nummerierten Testfall `TC-<n>-<lfd>` in `docs/tests/PROJ-<n>-<feature>.md`)
- **Berührt:**
- **Datenbank:**
- **Nahtstellen:**
- **Abhängig von:**
- **Parallel-safe:**
- **Modell:**
- **Testfälle:** TC-<n>-<lfd>, TC-<n>-<lfd>  <!-- v2.8 (T1): die nummerierten Testfälle in `docs/tests/PROJ-<n>-<feature>.md` nach `docs/templates/Testfaelle-Template.md`. /write-spec legt die Köpfe an (Nummer, Story, Anforderungen, Kriterium); der Orchestrator ergänzt Testdaten, URL und Schritte vor der Wellen-Prüfung (Freigabe). Muss den Mehrwert-Check enthalten. -->
- **Stufe-B-Test:**
- **Mensch nötig für:**

> **Durchgängigkeit (v2.8):** Anforderung (REQ) → Story (PROJ/PKT) → Testfall (TC) → Ergebnis bilden EINE Nummernkette. Genau aus diesen Zeilen wird der Abdeckungs-Report auf Zuruf erzeugt — deshalb gibt es kein zusätzliches Story-Verzeichnis, aber auch keine Ausnahme vom Format. Ein Paket ohne Anforderungs-Bezug, ohne prüfbaren Mehrwert oder ohne testbare Kriterien verlässt das Refinement nicht (DoR).

## Open Questions
<!-- Unresolved questions from the spec interview. Close them in /refine when answered. -->
- [ ] Question 1

## Decision Log
<!-- Record of conscious decisions made and why. Added to by /write-spec, /architecture and the Product Manager. -->

### Entscheidungen des Menschen
<!-- v3.9 (V1, K-T9): Jede Entscheidung des Menschen, die dieses Feature betrifft, steht SOFORT hier — mit exaktem Zeitpunkt und Wortlaut, nicht nur im Chat. Nur Entscheidungen des Menschen; Lesarten eines Agenten tragen „Einschätzung Agent — zu bestätigen“. Quelle: Nummer aus dem Entscheidungspaket (E1…En) oder Chat-Zitat. -->
| Nr | Entscheidung (Wortlaut) | Zeitpunkt (TT.MM.JJJJ HH:MM) | Quelle | gilt für |
|----|-------------------------|------------------------------|--------|----------|
| _E1_ | _„alle übernehmen“ — Option B (…)_ | _19.12.2026 14:42_ | _docs/plans/M3-Entscheidungspaket.md_ | _PKT-1, PKT-2_ |

### Product Decisions
<!-- Added by /write-spec -->
| Decision | Rationale | Date |
|----------|-----------|------|
| _Example: Limit to 3 tags per item_ | _Keeps UI simple for MVP; can be raised later_ | YYYY-MM-DD |

### Technical Decisions
<!-- Added by /architecture. v3.9 (B22/E10): jede tragende Entscheidung verweist auf ihre ADR (`docs/adr/ADR-<nr>-*.md`) bzw. auf die Zeile der Übernehmen-oder-Bauen-Tabelle im Synthese-Bericht. Builder tragen hier nichts ein. -->
| Decision | Rationale | Date |
|----------|-----------|------|
| _Example: localStorage over Supabase_ | _No user accounts needed; data is device-local_ | YYYY-MM-DD |

---
<!-- Sections below are added by subsequent skills -->

## Tech Design (Solution Architect)
_To be added by /architecture_

## QA Test Results
_To be added by /qa_

## Deployment
_To be added by /deploy_
