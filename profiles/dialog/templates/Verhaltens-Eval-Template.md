# Verhaltens-Eval — <KI-Persona> (Vorlage)

> Vorlage aus dem Profil `dialog` (v3.10); im Projekt unter `docs/templates/Verhaltens-Eval-Template.md`.

**Worum es hier geht**
- KR<n> — ein Kriterium dieses Evals (Präfix „KR", damit es nicht mit den Kommunikationsregeln K1/K2 verwechselt wird) — nichts
- BUG-<xx> — Befund im Bug-Tracker, den das Kriterium künftig fängt — nichts
- pass^k — in **allen** k Läufen bestanden — nichts, nur lesen

> **Zweck:** Automatisch prüfen, ob eine KI-Persona im **echten Gespräch** ihre Regeln
> **befolgt** — nicht nur, ob die Regeln im Prompt stehen. Diese Lücke ist bei
> dialoglastigen Produkten die Hauptquelle wiederkehrender Fehler, und sie wird sonst
> ausschließlich durch manuelles Testen gefunden.
> **Wann diese Vorlage nutzen:** sobald ein Produkt eine KI-Persona hat, deren Verhalten
> Anforderungen unterliegt (Reihenfolge, Erklärpflichten, Werkzeugaufrufe, Abbruch-Sperren).
> **Wann nicht:** für reine Server-/UI-Logik — dafür genügen Vitest und Playwright.

## Begriffe
- **Kriterium** — eine einzelne prüfbare Verhaltensregel.
- **Runner** — das Skript, das ein Gespräch mit der Persona führt.
- **Judge** — ein zweites Modell, das nur beurteilt, ob eine Sprachregel eingehalten wurde.

## 1. Aufbau (empfohlene Voreinstellung)

```
Skript-Gegenüber        Persona (echtes Modell)      Prüfung
(feste Antworten aus ─> Produktionsmodell über  ─>  a) harte Zusicherung: Werkzeugaufrufe
 den Testplan-Schritten)  den LLM-Adapter               + Zustandsänderungen
                                                    b) Judge: Sprachkriterien
                                                        ──> Bericht je Kriterium mit Bug-ID
```

**Runner: feste Skript-Antworten, kein zweites Modell als Gegenüber.** Ein Test mit
schwankender Eingabe ist als Regressionsschutz wertlos — fällt ein Kriterium durch, muss der
Befund auf die Persona zeigen, nicht auf einen ungünstig antwortenden Simulanten. Ein Modell
als Gegenüber kommt später als **separater Robustheits-Lauf** dazu, nie als Ersatz.

**Eine Quelle:** Die Skript-Antworten stammen aus den Given/When/Then-Schritten des
Testplans (`docs/tests/<PROJ>-<feature>.md`) — nicht aus frei erfundener Prosa. Sonst
entsteht eine zweite Anforderungswahrheit.

**Prüfung, zweistufig:**
- **Werkzeugaufrufe und Zustandsänderungen** → harte Zusicherung im Code. Deterministisch,
  kostenlos, kein Judge.
- **Sprachkriterien** → Judge auf einem **mittleren Modell**. Der Judge klassifiziert gegen
  eine Rubrik; das stärkste Modell wäre hier reine Kostensteigerung.

**Judge-Leitplanken (verbindlich):**
1. Der Judge sieht **nur** den zu bewertenden Zug plus die Rubrik — **nie** die erwartete
   Musterantwort. Sonst bestätigt er die Erwartung, statt zu prüfen.
2. Der Judge muss die Textstelle **zitieren**, auf die er sein Urteil stützt. Urteil ohne
   Zitat = unbrauchbar.
3. **Der Judge wird selbst geeicht,** bevor seine Urteile zählen: 20 von Hand bewertete Züge
   (10 gut, 10 schlecht), ≥ 18 richtig eingeordnet. Scheitert er, wird die **Rubrik**
   geschärft — nie der Schwellwert gesenkt. Ein ungeprüfter Judge automatisiert eine
   unbelegte Meinung.

## 2. Ort

```
evals/
  README.md                  Start, Kosten, Deckel
  <persona>/
    kriterien.yaml           die Kriterien, maschinenlesbar
    dialoge/                 Skript-Antworten je Szenario
    judge-rubrik.md          Rubrik + die 20 Eichbeispiele
  report/                    Berichte je Lauf (datiert)
```

Neben `tests/` und `e2e/` — es ist lauffähiger Code, keine Methodik. Die **Kriterien** stehen
zusätzlich in der Abdeckungs-Tabelle des Testplans (Spur „M — Verhaltens-Eval").

## 3. Modell, Budget, Kostenbremse

- Die Persona läuft im Test auf dem **Produktionsmodell**. Ein billigeres Modell zu testen
  prüft das falsche Ding.
- Jeder Lauf wird in der Kosten-Telemetrie mit der Kennung `eval` verbucht.
- **Nie bei jedem Commit.** Der Eval läuft (a) vor der Abnahme jeder Welle, die Prompt oder
  Werkzeuge der Persona berührt hat, und (b) auf Zuruf. Deckel: <n> Kriterien × <N> Läufe;
  bei Überschreitung abbrechen und melden, nicht still weiterlaufen.

## 4. Schwellwerte

**N = 5 Läufe je Kriterium.** Zwei Klassen:

| Klasse | Was | Bestanden ab | Warum |
|---|---|---|---|
| **Hart** (Sperr-Kriterien) | Werkzeugaufruf erfolgt · kein Übergang ohne Freigabe · Reihenfolge eingehalten | **5/5** | Eine Sperre, die in 4 von 5 Fällen hält, ist kaputt. |
| **Sprache** | Beispiele genannt · nachgefragt · vorher erklärt | **4/5** | Formulierungen dürfen schwanken; der Sinn muss ankommen. |

**4/5 bei einem harten Kriterium** ist kein Teilerfolg, sondern der Befund „unzuverlässig" —
schlechter als ein sauberes Durchfallen, weil er sich im Handtest versteckt.

**Zuverlässigkeit ausweisen: pass^k statt pass@k (v3.8).** Zwei Maße, die man nie verwechseln darf:

| Maß | Bedeutung | Wofür |
|---|---|---|
| **pass@k** | in **mindestens einem** von k Läufen bestanden | zeigt nur, dass das Verhalten *möglich* ist — für Entwicklung und Fehlersuche |
| **pass^k** | in **allen** k Läufen bestanden | zeigt, dass es *zuverlässig* passiert — **das Maß für jede Abnahme** |

- Harte Kriterien werden **nur** als pass^k berichtet (k = N = 5 → „5/5"). pass@k allein ist für
  ein hartes Kriterium kein Abnahmenachweis.
- Sprachkriterien tragen den Anteil (z. B. 4/5) **und** pass^k (ja/nein) — so bleibt sichtbar,
  ob ein Ausreißer jedes Mal derselbe ist.
- Wächst k (z. B. 5 → 10 für die Abnahme eines Meilensteins), wird pass^k strenger. Den Wert von k
  immer mitnennen: „pass^5", nie nur „bestanden".
- *Warum:* Bei Gesprächen mit echten Kunden, vor allem am Telefon, zählt „jedes Mal", nicht
  „meistens": Ein Agent, der in 4 von 5 Anrufen bucht, verliert jeden fünften Kunden.
  *(Begriffe nach ECC `eval-harness`, MIT.)*

## 5. Kriterien (ausfüllen)

| # | Bug-ID | Kriterium (Klartext) | Klasse | Wie geprüft |
|---|---|---|---|---|
| KR1 | BUG-<xx> | <…> | Hart/Sprache | Zusicherung / Judge |

**Präfix (v3.9, B10):** Kriterien heißen KR1, KR2 … — nie K1, K2 (Kollision mit den
Kommunikationsregeln). Laufende Projekte mit bestehender Zählung behalten sie, damit Vergleiche Runde
N−1/N nicht brechen.

**Schnitt der ersten Ausbaustufe:** Kriterien wählen, die **in einem Gesprächsverlauf** liegen
— dann genügt ein Skript und ein Lauf. Kriterien aus anderen Dialogen kommen in Stufe 2.

## 5a. Szenarien gehören zum Paket, das das Verhalten ändert (v3.9, K-T5)

Ein Paket, das ein Werkzeug oder ein Verhalten **einführt oder ändert**, sucht im **selben Commit** alle
Szenarien und Kriterien mit der **alten** Erwartung (z. B. „kein Werkzeug, Rückruf anbieten") und passt
sie an. Die Liste der geänderten Szenarien steht im Paketbericht.

*Beleg (aus einem realen Projekt):* Ein Paket machte „Termin verschieben" möglich; 16 Szenarien
erwarteten weiter „kein Werkzeug, Rückruf" und fielen erst in der großen Prüfrunde — als scheinbare
Fehler des Agenten.

**Prüfsatz:** Die Wellen-Prüfung eines verhaltensändernden Pakets nennt die Suche (Suchbegriff, Treffer,
angepasst ja/nein). Fehlt sie, ist das Paket nicht fertig.

## 6. Bericht

| Bug-ID | Kriterium in Klartext | Klasse | Ergebnis (x/k) | pass^k | Zitat aus dem schlechtesten Lauf |
|---|---|---|---|---|---|

- Gefallenes Kriterium mit Bug-ID → „**BUG-xx erneut aufgetreten**", Eintrag im Tracker wird
  **wieder geöffnet**.
- Neue Abweichung ohne ID → nächste freie Nummer im Tracker.
- Die Zeilen wandern in den Bug-Tracker (`docs/Bug-Tracker.md`) — kein eigener Meldekanal.

---
**Grenze, ehrlich benannt:** Der Eval prüft **Adhärenz**, nicht Gesprächsqualität. Ob sich ein
Dialog gut anfühlt, bleibt beim Menschen (Testregel T7, „Nur noch Mensch").
