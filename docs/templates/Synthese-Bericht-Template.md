# Synthese-Bericht — <Thema> — <Datum>

> **Vorlage** (v3.9, V3). Die Synthese ist ein **eigener Auftrag** nach den 2–3 parallelen Recherchen
> (`Research-Auftrag-Template.md`): Ein Moderator führt die Blickwinkel zusammen, macht Widersprüche
> sichtbar und übergibt nummerierte Entscheidungen an die Entscheidungsvorlage (V1).
> **Ablage:** `docs/research/<thema>-synthese-<datum>.md` — Auftrags-Kopf wie im Research-Auftrag
> (Budget, Schreibbereich „## Ergebnis"), Ergebnis nach der Gliederung unten.
> **Grundlage:** nur die Ergebnisse der Teilaufträge und die genannten Projektdateien. Neue Websuche nur,
> wenn ein Widerspruch ohne neuen Beleg nicht auflösbar ist (kleines Budget, z. B. höchstens 5 Abrufe).
> Belegstärke aus den Teilaufträgen übernehmen, **nicht aufwerten**.
> **Prüfsatz:** Jede Architekturentscheidung des Projekts zeigt auf eine Zeile der
> Übernehmen-oder-Bauen-Tabelle (Spalte „Bezug" im ADR); der Quality-Auditor prüft das.

**Worum es hier geht**
- A, B, C — die Teil-Recherchen mit ihrem Blickwinkel — nichts
- E1 … E<n> — Entscheidungen, die an die Entscheidungsvorlage gehen — entscheiden (dort)
- M1 … M<n> — Messungen für Werte, die keine Quelle belegt — nichts (Teil des Plans)
- <weitere Kürzel — K2>

## 1. Kurzfassung (5–8 Punkte)
- _(Was wir übernehmen, was wir selbst bauen, die wichtigste offene Entscheidung, die größte Lücke)_

## 2. Quellenlage je Blickwinkel
| Auftrag | Blickwinkel | Quellen gelesen | Stärkste Belege (A/B) | Beleglage | Lücken |
|---|---|---|---|---|---|
| A | _(…)_ | _(n)_ | _(…)_ | gut / mittel / dünn | _(…)_ |
| B | | | | | |

## 3. Übernehmen-oder-Bauen-Tabelle (Kernstück)
| Baustein | Gibt es schon? | Quelle (Datum/Link, Auftrag-Nr.) | Was funktionierte / was nicht | **übernehmen / anpassen / selbst bauen** | Begründung | Belegstärke |
|---|---|---|---|---|---|---|
| _(z. B. Befugnisstufen je Handlung)_ | ja — _(Framework X, Plattform Y)_ | [A-5], [B-Q11] | _(…)_ | anpassen | _(was wir ändern und warum)_ | B |
| _(…)_ | nein | — | — | selbst bauen | _(warum es das noch nicht gibt)_ | D |

**Regel:** „selbst bauen" braucht eine Begründung, warum nichts Vorhandenes passt. „Kopieren ist die
sicherste Innovation" — die Voreinstellung ist übernehmen oder anpassen.

## 4. Widersprüche zwischen den Blickwinkeln
| Nr | Widerspruch | Seite 1 (Quelle) | Seite 2 (Quelle) | Empfehlung (Research) | wird zu |
|---|---|---|---|---|---|
| W1 | _(…)_ | _(A: …)_ | _(C: …)_ | _(…)_ | E<x> / Messung M<y> / ohne Entscheidung bereinigt |

Widersprüche offen benennen, nicht glätten (D14). Widersprüche im **eigenen Projekt** (Code, Spec,
Konfiguration gegeneinander) stehen hier ebenfalls, als W-a, W-b … — sie brauchen oft keine Entscheidung,
nur eine Bereinigung (D10).

## 5. Entscheidungen E1 … E<n> (Übergabe an die Entscheidungsvorlage)
| Nr | Frage | Optionen | Empfehlung (Research) | Folgen | Einwegtür? | Beleg |
|---|---|---|---|---|---|---|
| E1 | | | | | ja / nein | |

Die Zeilen werden 1:1 in `Entscheidungsvorlage-Template.md` §2 übernommen; der PM ergänzt dort Kosten,
Folgeaktionen und Prüfbudget.

## 6. Messplan für unbelegte Werte
| M | Unbelegter Wert | Messung (mit vorhandenen Testmitteln) | Kriterium (Vorschlag) | Spur M/H | Kosten (Einheit, T11) |
|---|---|---|---|---|---|
| M1 | _(z. B. Grenzwert, Länge, Schwelle)_ | _(…)_ | _(…)_ | M | _(…)_ |

Ein Wert ohne Quelle ist eine **Setzung** (D) — er bekommt eine Messung oder bleibt als Annahme markiert.

## 7. Vorschläge für Anforderungen und Testfälle
- **REQ-Vorschläge (ohne Nummer — Vergabe durch den PM in `docs/requirements.md`):**
  1. _(…)_
- **Testfälle (Arbeitstitel — Nummern nach T1 durch den PM):**
  - _(… inkl. Gegenprobe für den Normalfall, D9)_

## 8. Offene Fragen
- _(Frage · wer kann sie beantworten · bis wann · was hängt daran)_

## 9. Eigene Schwachstellen dieser Synthese (Pflicht)
- _(mindestens eine: z. B. Schlüsselstudie nur als Pressetext gelesen; Beleglage für Region/Kanal dünn;
  Repo nur teilweise gelesen)_
- **Verbrauch:** <n> von <n> Abrufen; gelesene Dateien.
