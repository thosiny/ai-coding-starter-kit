# Verhaltens-Eval — <KI-Persona> (Vorlage)

> **Zweck:** Automatisch prüfen, ob eine KI-Persona im **echten Gespräch** ihre Regeln
> **befolgt** — nicht nur, ob die Regeln im Prompt stehen. Diese Lücke ist bei
> dialoglastigen Produkten die Hauptquelle wiederkehrender Fehler, und sie wird sonst
> ausschließlich durch manuelles Testen gefunden.
> **Wann diese Vorlage nutzen:** sobald ein Produkt eine KI-Persona hat, deren Verhalten
> Anforderungen unterliegt (Reihenfolge, Erklärpflichten, Werkzeugaufrufe, Abbruch-Gates).
> **Wann nicht:** für reine Server-/UI-Logik — dafür genügen Vitest und Playwright.

## Worum es hier geht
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
| **Hart** (Gate-Kriterien) | Werkzeugaufruf erfolgt · kein Übergang ohne Freigabe · Reihenfolge eingehalten | **5/5** | Ein Gate, das in 4 von 5 Fällen hält, ist kaputt. |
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
| K1 | BUG-<xx> | <…> | Hart/Sprache | Zusicherung / Judge |

**Schnitt der ersten Ausbaustufe:** Kriterien wählen, die **in einem Gesprächsverlauf** liegen
— dann genügt ein Skript und ein Lauf. Kriterien aus anderen Dialogen kommen in Stufe 2.

## 6. Bericht

| Bug-ID | Kriterium in Klartext | Klasse | Ergebnis (x/k) | pass^k | Zitat aus dem schlechtesten Lauf |
|---|---|---|---|---|---|

- Gefallenes Kriterium mit Bug-ID → „**BUG-xx erneut aufgetreten**", Eintrag im Tracker wird
  **wieder geöffnet**.
- Neue Abweichung ohne ID → nächste freie Nummer im Tracker.
- Die Zeilen wandern in die Befundliste des Bauvorhabens — kein eigener Meldekanal.

---
**Grenze, ehrlich benannt:** Der Eval prüft **Adhärenz**, nicht Gesprächsqualität. Ob sich ein
Dialog gut anfühlt, bleibt beim Menschen (Testregel T3).
