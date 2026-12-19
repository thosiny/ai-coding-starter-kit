# ADR-<nnn> — <Titel der Entscheidung>

> **Vorlage** für Entscheidungsnotizen (Architecture Decision Record, ADR) (v3.9, E10 + B22).
> Jede Architektur- und Anbieterentscheidung bekommt eine nummerierte Datei
> `docs/adr/ADR-<nnn>-<kurzname>.md`. Nummern fortlaufend, nie wiederverwendet; eine abgelöste
> Entscheidung bleibt stehen und bekommt den Status „ersetzt durch ADR-<mmm>".
> **Regel (B22):** Architektur erst **nach** einem Alternativenvergleich mit festen Kriterien, und **kein
> Lock-in** bei Cloud- oder Modellanbieter: Der Ausstiegsweg steht vor der Entscheidung fest. Builder
> legen höchstens „Vorschlag, umkehrbar" fest — eine Einwegtür entscheidet der Mensch über die
> Entscheidungsvorlage. *Beleg (aus einem realen Projekt):* Der Bezugsweg eines Modells war „aus
> Bequemlichkeit" gewählt und scheiterte später an fehlendem Kontingent; an anderer Stelle entschieden
> Builder im Nachtbetrieb eine Architektur mit.
> **Prüfsatz:** Ein ADR ohne zwei bewertete Alternativen, ohne Ausstiegsweg oder ohne Bezug zur
> Übernehmen-oder-Bauen-Tabelle ist nicht entscheidungsreif (Quality-Auditor, Kategorie Architektur).

**Worum es hier geht**
- ADR-<nnn> — Entscheidungsnotiz „<Titel>" — <entscheiden (Einwegtür) / nichts (PM entscheidet, umkehrbar)>
- <weitere Kürzel — K2>

## Kopf
| Feld | Inhalt |
|---|---|
| Nummer | ADR-<nnn> |
| Status | Vorschlag · entschieden · ersetzt durch ADR-<mmm> · verworfen |
| Art | Einwegtür (Mensch entscheidet) · umkehrbar (PM entscheidet, meldet) |
| Betrifft | _(Epic / Feature / Paket, Anforderungen REQ-…)_ |
| Bezug Recherche | _(Synthese-Bericht §3, Zeile „<Baustein>")_ |

## 1. Kontext
_(Welches Problem, welche Randbedingungen, was ist heute gebaut? 3–6 Sätze, Klartext.)_

## 2. Kriterien (feste Liste, je Projekt gewichtet)
| Kriterium | Gewicht (hoch/mittel/niedrig) | Was „gut" heißt |
|---|---|---|
| EU-Verarbeitung / Datenstandort | | _(Verarbeitung und Speicherung in der EU, belegt durch Vertrag/Dokumentation)_ |
| Kosten (laufend und einmalig) | | _(mit Einheit, T11; Preis ab Datum X?)_ |
| Verfügbarkeit (für uns, heute) | | _(Konto, Kontingent, Freischaltung — gemessen, nicht angenommen)_ |
| Umbauaufwand | | _(Stunden für Einbau und für einen späteren Wechsel)_ |
| Anbieterbindung (Lock-in) | | _(eigene Schnittstelle? Standardformat? Datenexport?)_ |
| Sicherheit | | _(Schlüssel, Zugriffsschutz, Auftragsverarbeitung)_ |
| _(projektspezifisch)_ | | |

## 3. Alternativen (mindestens zwei, plus „nichts ändern", wo sinnvoll)
| Kriterium | Alternative A: <…> | Alternative B: <…> | Alternative C: <…> |
|---|---|---|---|
| EU-Verarbeitung | [belegt] … | | |
| Kosten | | | |
| Verfügbarkeit | [gemessen] … | | |
| Umbauaufwand | | | |
| Anbieterbindung | | | |
| Sicherheit | | | |
| **Gesamt** | | | |

Kennzeichnung je Zelle: [belegt] Quelle · [gemessen] eigener Lauf · [Einschätzung Claude].
Ausgeschlossene Optionen mit einem Satz Grund darunter.

## 4. Entscheidung
- **Gewählt:** Alternative <X> — _(ein Satz warum)_
- **Entschieden von:** Mensch / PM · **wann:** <Datum, Uhrzeit> · **Wortlaut:** „<exakte Antwort>"
- **Über Entscheidungsvorlage:** <Datei, E-Nummer> _(bei Einwegtür Pflicht)_

## 5. Folgen
- **Positiv:** _(…)_
- **Negativ / Kosten:** _(…)_
- **Was jetzt gebaut oder geändert wird:** _(Pakete, Migrationen, Konfiguration)_

## 6. Ausstiegsweg (Pflicht)
- **Wie wechseln wir den Anbieter?** _(z. B. eigene Schnittstelle; neuer Anbieter = ein Baustein von ca. n Zeilen;
  anderes Modell = eine Einstellung)_
- **Zweiter aktiver Anbieter** hinter derselben Schnittstelle? ja / nein — _(wenn nein: warum, und ab wann)_
- **Daten mitnehmen:** _(Export, Format, Aufwand)_
- **Aufwand eines Wechsels:** _(Stunden, Kosten)_ · **Auslöser für einen Wechsel:** _(Preis, Ausfall, Region …)_

## 7. Bezug zur Übernehmen-oder-Bauen-Tabelle
| Baustein (Zeile im Synthese-Bericht) | Einordnung dort | Wie dieser ADR sie umsetzt |
|---|---|---|
| _(…)_ | übernehmen / anpassen / selbst bauen | _(…)_ |
