# Budget und Dienste — <Projektname>

> **Vorlage** für `docs/Budget-und-Dienste.md` (v3.9, B9 + F1). Anlegen in Welle 0 — **vor** dem ersten
> bezahlten Dienst, nicht nach der ersten Sperre.
> **Verantwortung:** Hochrechnungen und Annahmen verantwortet **Claude** (der Product Manager oder ein
> Budget-Autor in seinem Auftrag). **Zielwerte und Budgets setzt nur der Mensch** — wo keiner gesetzt ist,
> steht „offen — Entscheidung Mensch".
> **Verhältnis zu anderen Dateien:** Messwerte zu Modellkosten stehen im `docs/Kosten-Kompendium.md` (T11);
> diese Datei übernimmt sie mit Datum und verweist dorthin — keine zweite Messstand-Tabelle.
> **Lücken:** Fehlt ein Beleg, steht „zu bestätigen" — nichts wird aufgefüllt (D14). „Unbelegt" in einer
> Kostenrechnung ist ein **offener Punkt, kein Wert**.
> *Beleg (aus einem realen Projekt):* Die Rechenzeit der automatischen Prüfungen (CI) war als „gratis,
> nicht berechnet" geführt und stoppte den Bau zweimal. Beim zweiten Mal war nach einem Tarifwechsel das
> Ausgabenbudget auf der Voreinstellung 0 USD geblieben, und das Inklusiv-Kontingent galt je Kalendermonat
> mit dem bereits verbrauchten Anteil — die Sperre kam trotz „bezahltem Tarif".

**Worum es hier geht**
- <Kürzel aus Aufgabenliste, Meilensteinen, Diensten — K2> — <Klartext> — <was du damit tust>

## 1. Dienste — bezahlt, gratis, geplant

### 1a Bezahlt
| Dienst | Zweck im Projekt | Tarif | seit | fester Monatspreis | nutzungsabhängig (Einheit, Preis) | **Inklusiv-Kontingent** (Zeitraum!) | **Limits / Ausgabenbudget im Dienst** | Abrechnungstag | Quelle | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| _(…)_ | | | | | | _(z. B. 3.000 Min. je Kalendermonat)_ | _(z. B. Budget 10 USD, Warnung 75/90 %)_ | | _(Einstellungsseite gelesen am …)_ | belegt / zu bestätigen |

### 1b Gratis-Tarife in Nutzung
| Dienst | Zweck | Tarif | Grenze, die uns betrifft (Kontingent, Pause, Nutzungsbedingung) | Quelle | Status |
|---|---|---|---|---|---|

### 1c Geplant, noch nicht bestellt
| Dienst | Zweck | wann (Meilenstein / Aufgabe) | erwartete Kosten | Quelle | Status |
|---|---|---|---|---|---|

## 2. Monatsbudget je Topf

| Topf | Was dazu gehört | Budget €/Monat (Mensch) | Messstand <Monat> | Anteil | Quelle |
|---|---|---|---|---|---|
| Entwicklung | _(Abos der Agenten, CI-Rechenzeit, Testläufe)_ | offen — Entscheidung Mensch | | | |
| <Strang/Produkt A> | _(Modellkosten, Hosting)_ | | | | Kosten-Kompendium Zeile … |
| <Strang/Produkt B> | | | | | |
| **Summe** | | | | | |

## 3. Hochrechnung (verantwortet Claude)

**Annahmen (offen gelegt, je Zeile prüfbar):**
1. _(Arbeitstage, Sitzungen, Prüfläufe je Meilenstein mit Kosten aus dem letzten gemessenen Lauf)_
2. _(Kontingente: gelten sie je Kalendermonat oder ab Tarifwechsel? Was ist bereits verbraucht? — gelesen am …)_
3. _(angekündigte Preisänderungen mit Datum)_

| Posten | Topf | Rest <Monat> | <nächster Monat> | Annahme Nr. | Budget |
|---|---|---|---|---|---|
| | | | | | |
| **Summe** | | | | | |

Eine Annahme, die die Hochrechnung entscheidet, wird **vor** der Meldung geprüft — nicht als „unbelegt"
stehen gelassen.

## 4. Tägliche Kontrolle und Warnschwelle

- **Täglich** (in der Übergabe am Sitzungsende): Verbrauch je Dienst mit Kontingent oder Budget —
  Stand, Anteil am Monatsbudget, Tage bis Monatsende.
- **Warnschwelle 75 %** des Monatsbudgets oder Kontingents eines Dienstes → Meldung an den Menschen mit
  Hochrechnung bis Monatsende und Vorschlag (Budget erhöhen, Verbrauch senken, günstigere Alternative).
- **90 %** → zusätzlich Plan prüfen: welche Läufe verschieben?
- Im Dienst selbst eingestellte Warnungen (z. B. 75 % / 90 %) sind eingetragen in Spalte „Limits".

**Prüfsatz:** Jede Übergabe nennt den Stand der Dienste mit Kontingent; fehlt er zwei Tage in Folge, ist das
ein Befund.

## 5. Pflichtschritt bei Tarif- oder Dienstewechsel (v3.9, F1)

Bei **jedem** Tarifwechsel, neuen Dienst oder gekündigten Dienst — vor der Meldung „erledigt":
1. **Alle** Budgets, Ausgabenlimits und Kontingente des Dienstes auf der Einstellungsseite **lesen**
   (Connector oder Claude in Chrome — der Mensch sucht nichts, V2).
2. Feststellen: Gilt das Kontingent je Kalendermonat? Was ist schon verbraucht? Welche Voreinstellung hat
   das Budget nach dem Wechsel?
3. Die nötigen Einstellungen dem Menschen **als Einstellung vorlegen** (Wert, Ort, Folge) — ändern nur nach
   ausdrücklichem Ja.
4. Tabelle §1 und Änderungslog §7 nachführen.

## 6. Lücken und Risiken
| Nr | Lücke oder Risiko | Wirkung | Vorschlag |
|---|---|---|---|

## 7. Änderungslog
| Datum | Änderung | von |
|---|---|---|
| <Datum> | Erstfassung | Claude (PM) |
