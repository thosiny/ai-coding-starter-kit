# Epic-Intake: <Titel der Erweiterung>

> **Wann dieses Template?** Für jede GRÖSSERE Erweiterung (Epic-Niveau), BEVOR `/write-spec` Features schneidet. Es ersetzt nicht das Paket-Format (Blaupause §3.2) — es ist die Ebene darüber. Basis: eine standardisierte Requirements-Vorlage aus einem realen Projekt (17.07.2026), ergänzt um die Kit-Zuordnung.
> **Prozess-Zuordnung:** Recherche (= 2–3 Research-Aufträge + Synthese-Bericht, V3) → Requirements Specification (= dieses Dokument; bei Projektbeginn Teil von **Start Projekt**) → Entscheidungsnotizen (= `docs/adr/ADR-<nnn>-*.md`, Vorlage `docs/templates/ADR-Template.md`) → Entscheidungsvorlage + Arbeitsplan (= **Start Mx**) → Prüfbericht und Abschlussbericht (= **Abnahme Mx**). Wellen innerhalb des Meilensteins prüft der Product Manager selbst (Wellen-Prüfung).

**Worum es hier geht**
- EPIC-<n> — <Klartext-Name> — Umfang freigeben (über die Entscheidungsvorlage)
- <weitere Kürzel — K2>

0. **Recherche (Pflicht, v3.9 V3)** — Verweis auf den Synthese-Bericht (`docs/research/<thema>-synthese-<datum>.md`, Vorlage `docs/templates/Synthese-Bericht-Template.md`) mit Übernehmen-oder-Bauen-Tabelle. Ohne ihn ist das Epic für Start Mx nicht entscheidungsreif.

1. **Executive Summary** — 2–3 Sätze: Was und warum.
2. **Ziele** — beobachtbare Ergebnisse, keine Lösungen.
3. **Nicht-Ziele** — was ausdrücklich NICHT gebaut wird (Scope-Schutz).
4. **Funktionale Anforderungen** — was das System können muss.
5. **Nicht-funktionale Anforderungen** — Performance, Sicherheit/Datenschutz, Sprachen, Kosten.
6. **UX-Anforderungen** — Nutzererlebnis, Design-System-Bezug.
7. **Architekturhypothesen** — Annahmen, die der Architekt per Alternativenvergleich bestätigen/verwerfen muss (je Entscheidung ein ADR mit mindestens zwei Alternativen und Ausstiegsweg, B22).
8. **Toolchain und Integrationen** — externe Dienste, Provider-Fragen; neue bezahlte Dienste gehen in `docs/Budget-und-Dienste.md`.
9. **Offene Fragen** — als `- [ ]`, jede bekommt im Refinement einen Besitzer.
10. **Risiken und Annahmen** — je Risiko: Auswirkung + Gegenmaßnahme.
11. **Erfolgskriterien** — messbar; werden zu Abnahmekriterien verfeinert.
12. **MVP-Umfang** — kleinster Wurf, der das Kernversprechen beweist.
13. **Roadmap** — Ausbaustufen nach dem MVP.
