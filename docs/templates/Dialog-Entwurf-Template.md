# Dialog-Entwurf — Vorlage

> **Zweck:** Der Entwurf eines zielgeführten Gesprächs, **bevor** eine Zeile Code entsteht.
> **Wer füllt ihn aus:** Der Orchestrator gemeinsam mit dem Menschen — eine Frage nach der anderen,
> jeweils mit einem Vorschlag, den der Mensch bestätigt oder korrigiert.
> **Ablage:** `docs/dialoge/<name>-<datum>.md`
> **Grundlage:** `.claude/rules/dialog.md` (D1–D13). Die Regelnummern in Klammern sagen, warum ein
> Feld existiert.
>
> **Ohne ausgefüllten Entwurf ist ein Gespräch nicht baureif.** Die Felder sind genau die Fragen,
> die in einem realen Projekt sieben Fehler erzeugt haben, weil sie erst im Test gestellt wurden.

---

## Kopf

| Feld | Inhalt |
|---|---|
| Name des Gesprächs | _(z. B. „Einrichtung durch den Administrator")_ |
| Wer spricht mit wem | _(Rolle des Menschen · Rolle des Agenten)_ |
| Anforderung(en) | _(REQ-…; kein Gespräch ohne Anforderung — T1)_ |
| Ergebnis, das am Ende vorliegen muss | _(ein Satz, prüfbar)_ |
| Sprache(n) | _(und: was wird übersetzt, was bleibt in Originalsprache gespeichert)_ |

---

## 1. Die Schritte (D2)

Ein Schritt je Zeile. **Die dritte Spalte ist die wichtigste** — steht dort „das Modell sagt, dass
es fertig ist", ist der Schritt nicht gebaut, sondern gehofft.

| # | Was hier geklärt wird | **Woran der Server erkennt, dass der Schritt erledigt ist** | Wer darf ihn ändern |
|---|---|---|---|
| 1 | | | Mensch / Agent / beide |
| 2 | | | |
| … | | | |

**Zwei Pflichtangaben unter der Tabelle:**

- **Schritte mit einer Maske/Oberfläche:** Für jede gilt „angezeigt" **und** „bestätigt" als
  getrennte Tatsachen. Wer meldet die Bestätigung, und woran? _(D2)_
- **Vorrang bei Widerspruch:** Wenn der Mensch einen Eintrag von Hand ändert und der Agent später
  etwas anderes einträgt — wer gewinnt? _(D3)_

---

## 2. Was der Server erzwingt, was der Prompt nur bittet (D13)

| Verhalten, das gelten muss | Serverseitig erzwingbar? | Umsetzung | Messkriterium |
|---|---|---|---|
| _(z. B. „jeder Bereich wird mindestens einmal angesprochen")_ | ja / nein / **Schatten** | Sperre im Code / Prompt-Regel | Test / Eval / — |

**Regel für die Spalte „Schatten":** Die *Qualität* einer Handlung ist selten prüfbar, ihr
*Stattfinden* oft schon. „Hat der Agent gründlich nachgefragt" ist nicht messbar; „wurde jeder
Bereich überhaupt angesprochen" sehr wohl. Der Schatten wird gesperrt, der Rest gemessen.

**Jede Zeile mit „Prompt-Regel" braucht ein Messkriterium.** Keine neue Prompt-Regel ohne ihren
Nachweis — sonst beginnt die Anlagerung von vorn.

---

## 3. Der einzelne Gesprächszug (D6, D7, D8)

- **Obergrenze der Arbeitsphase:** _(wie viele Werkzeugrunden je getippter Nachricht?)_
- **Begründung der Zahl:** _(welcher Ablauf braucht das Maximum? z. B. „ein Dokument füllt bis zu
  fünf Felder auf einmal")_
- **Reservierter Abschluss:** Endet die Arbeitsphase an der Grenze → ein Aufruf **ohne Werkzeuge**,
  außerhalb des Kontingents. Bereits erzeugter Text wird **angehängt**, nicht ersetzt.
- **Rückfallantwort je Schritt (die Sperre):** _(vom Server gehaltener Text je Schritt, der greift,
  wenn auch der Abschlussaufruf ausfällt. Ohne ihn hängt der Zug an einem Modellaufruf.)_
- **Wiederholungen:** Was gilt als Wiederholung, und wie sagt das Werkzeug-Ergebnis das? _(D7)_

---

## 4. Zustand und Kosten (D11, D12)

- **Was steht im Zustandsblock bei jedem Zug?** _(Erwartete Größe in Token nennen. Volltext nur für
  den aktiven Schritt; für alle übrigen nur „gefüllt/leer" und Herkunft.)_
- **Anzeige-Obergrenze je Eintrag:** _(unabhängig von der Speichergrenze)_
- **Große Inhalte** (Dokumente, Listen, Berichte): Was geht **einmal** mit, was bleibt dauerhaft?
  **Woraus schließt der Server, dass „einmal" vorbei ist?** _(D12 — nie aus einem Werkzeugaufruf
  des Modells allein)_
- **Caching-Haltepunkt:** Wo sitzt er, und was steht garantiert dahinter? _(D11)_
- **Erwartete Kosten je getippter Nachricht:** _(mit Einheit und Gesprächslänge — T11)_

---

## 5. Auftragstexte (D5)

Die Texte, mit denen der Server dem Modell sagt, was fällig ist. **Positiv formuliert, in
Reihenfolge — nie als Verbot.**

| Zustand | Auftragstext |
|---|---|
| _(z. B. „Schritt 7 erfasst, Maske noch nicht gezeigt")_ | _(„Bestätige zuerst in einem Satz … Rufe danach …")_ |

- [ ] Der Wächter-Test gegen Verbotswörter („nicht", „nie", „kein", „do not", „never") ist angelegt.

---

## 6. Was schiefgehen kann

**Pflichtfeld, mindestens ein Eintrag.** „Nichts fällt mir ein" ist keine zulässige Antwort — wer
keinen Schwachpunkt findet, hat nicht hingesehen.

| Fall | Was der Mensch sieht | Was der Server tut |
|---|---|---|
| Der Mensch antwortet auf etwas anderes als gefragt | | |
| Der Mensch korrigiert etwas Altes | | |
| Das Modell fällt aus / antwortet nicht | | |
| _(eigener Fall)_ | | |

---

## 7. Prüfung

- **Testfälle** _(TC-… nach T1, mit Spur M/H nach T7)_
- **Verhaltens-Eval nötig?** _(ja, sobald eine Prompt-Regel aus Abschnitt 2 ein Messkriterium
  braucht — Vorlage: `docs/templates/Verhaltens-Eval-Template.md`)_
- **Gibt es dieses Gesprächsmuster im Code schon einmal?** _(Wenn ja: Befund. Ein Fehler, der in
  einer Kopie behoben wird, kehrt in der anderen zurück. Zusammenziehen ist Shared-Kernel-Arbeit —
  eigene, sequenzielle Welle.)_
