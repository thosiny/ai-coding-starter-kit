# Dialog-Entwurf — <Name des Gesprächs> (PROJ-<n>)

> **Zweck:** Der Entwurf eines zielgeführten Gesprächs, **bevor** eine Zeile Code entsteht.
> **Wer füllt ihn aus:** Der Orchestrator gemeinsam mit dem Menschen — eine Frage nach der anderen,
> jeweils mit einem Vorschlag, den der Mensch bestätigt oder korrigiert.
> **Ablage:** `docs/dialog/PROJ-<n>-dialog-entwurf.md` (v3.9, B7 — ein Ordner für alle Entwürfe).
> **Grundlage:** `.claude/rules/dialog.md` (D1–D14) und, für gesprochene Gespräche, zusätzlich
> `.claude/rules/dialog-voice.md` (S1–S6, Profil `voice`); bei mehreren Kanälen `.claude/rules/mehrkanal.md`
> (MK1–MK4). Vorlage aus dem Profil `dialog` (v3.10). Die Regelnummern in Klammern sagen, warum ein Feld existiert.
>
> **Ohne ausgefüllten Entwurf ist ein Gespräch nicht baureif.** Die Felder sind genau die Fragen,
> die in einem realen Projekt sieben Fehler erzeugt haben, weil sie erst im Test gestellt wurden.
> *Beleg (aus einem realen Projekt, v3.9):* Ein Feature mit neuem Gesprächsverhalten wurde ohne Entwurf
> gebaut; die Regelprüfung des Meilensteins fiel daran, der Entwurf musste vor der Abnahme nachgeholt werden.

**Worum es hier geht**
- PROJ-<n> — <Klartext-Name> — <freigeben / nichts>
- <weitere Kürzel mit Klartext-Name und was der Mensch tut — K2>

---

## Kopf

| Feld | Inhalt |
|---|---|
| Name des Gesprächs | _(z. B. „Einrichtung durch den Administrator")_ |
| Wer spricht mit wem | _(Rolle des Menschen · Rolle des Agenten)_ |
| Anforderung(en) | _(REQ-…; kein Gespräch ohne Anforderung — T1)_ |
| Ergebnis, das am Ende vorliegen muss | _(ein Satz, prüfbar)_ |
| Sprache(n) / Form | _(Text, Sprache oder beides; was wird übersetzt, was bleibt in Originalsprache gespeichert)_ |

---

## 1. Die Schritte (D2, D3)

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

## 2. Was der Server erzwingt, was der Prompt nur bittet (D1, D13)

| Verhalten, das gelten muss | Serverseitig erzwingbar? | Umsetzung | Messkriterium |
|---|---|---|---|
| _(z. B. „jeder Bereich wird mindestens einmal angesprochen")_ | ja / nein / **Schatten** | Sperre im Code / Prompt-Regel | Test / Eval / — |

**Regel für die Spalte „Schatten":** Die *Qualität* einer Handlung ist selten prüfbar, ihr
*Stattfinden* oft schon. „Hat der Agent gründlich nachgefragt" ist nicht messbar; „wurde jeder
Bereich überhaupt angesprochen" sehr wohl. Der Schatten wird gesperrt, der Rest gemessen.

**Reihenfolge je Verhalten:** Sperre im Server → erzwingbarer Schatten → Form ändern → Prompt-Regel nur
mit Messkriterium.

**Jede Zeile mit „Prompt-Regel" braucht ein Messkriterium.** Keine neue Prompt-Regel ohne ihren
Nachweis — sonst beginnt die Anlagerung von vorn.

---

## 2a. Werkzeug-Eingänge (D1, D2, D14 — v3.9, B31)

Je Werkzeug, das das Modell aufrufen darf, **eine Zeile**. Pflicht vor dem Bau.

| Werkzeug | Eingabe (Argument) | **Welche Eingabe kann der Server selbst bestimmen?** | Herkunft jedes Werts | Was passiert bei unbekanntem Argument? |
|---|---|---|---|---|
| _(z. B. `termin_vorschlagen`)_ | _(Uhrzeit, Grund, Name)_ | _(z. B. „Uhrzeit liest der Server aus der Mitschrift; Grund folgt aus der Arbeitszeit")_ | Mitschrift / Ablage / Server / **vom Modell** | abgelehnt an **einer** Stelle mit Befund |

**Drei Pflichtangaben, warum:**
- **Selbst bestimmen statt übernehmen:** Was der Server aus Zustand, Uhr oder Mitschrift ableiten kann
  (Uhrzeit, Grund eines Rückrufs, Gesprächsende), nimmt er **nicht** vom Modell entgegen. *Beleg (aus
  einem realen Projekt):* Das Modell übergab selbst „17:30" statt der gesagten Uhrzeit, und an anderer
  Stelle einen frei gewählten Rückruf-Grund — beide wurden übernommen.
- **Unbekannte Argumente an einer Stelle ablehnen:** Eine gemeinsame Prüfung für alle Werkzeuge, nicht je
  Werkzeug eine eigene. *Beleg:* Die Argument-Prüfung kannte die Werkzeuge eines zweiten Kanals nicht —
  derselbe Fehler kehrte in der Kopie zurück (Durchsetzung „zweites Gesprächsmuster").
- **Herkunft jedes Werts mitführen** (D14): Jeder gespeicherte Wert trägt, ob er aus der Mitschrift, der
  Ablage, dem Server oder vom Modell stammt. Ein Wert ohne Herkunft ist selbst ein Befund.

**Prüfsatz:** Für jede Zeile mit Herkunft „vom Modell" steht in Abschnitt 2 eine Begründung, warum der
Server diesen Wert nicht selbst bestimmen kann.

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

| Schicht (D8) | Was passiert | Art |
|---|---|---|
| 1 | Modell spricht selbst | guter Weg |
| 2 | Reservierter Abschlussaufruf ohne Werkzeuge | guter Weg |
| 3 | Vom Server gehaltene Rückfallantwort, ohne Modell: _(Wortlaut je Schritt)_ | **Sperre** |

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

## 5a. Besonderheiten der Form

- **Nur Sprache (S1–S6, `dialog-voice.md`):** je Schritt das Latenzbudget des Werkzeugs (S1) und welche
  Angaben der Server normalisiert (S3: Uhrzeiten, Zahlen, Daten). Was gilt bei Unterbrechung als gesagt (S2)?
  Wo wird die Gesprächssprache als Zustand gespeichert (S4)? Welche Server-Rückfrage greift, wenn eine
  Angabe falsch gehört wurde — zweite Lesart, Buchstabieren, Verneinung erkannt (S5)? Welche Klang-Eigenschaft
  bearbeitet der Server nach, statt sie vom Modell zu erbitten (S6)?
- **Nur Text:** was sich gegenüber der Sprachform unterscheidet (z. B. Vorleseform einer Telefonnummer
  ist im Chat falsch).
- **Mehrere Kanäle über einen Kern (MK1–MK4, `mehrkanal.md`):** Vertragsversion je Kanal (MK1); Ausgabeform
  je Kanal für Zahlen, Uhrzeiten, Namen, Listen (MK2); in welchem Kanal wird eine neue Eigenschaft zuerst
  definiert und getestet (MK3)? Welche Daten teilen sich die Kanäle — Texte, Werkzeuge **und** Wortlisten,
  Tabellen, Konfiguration — und welcher Schnappschuss-Test je Kanal zeigt byte-gleich, dass eine Änderung
  für Kanal A Kanal B nicht verändert hat (MK4)?

---

## 6. Was schiefgehen kann — Lücken und Schwachpunkte (D14)

**Pflichtfeld, mindestens ein Eintrag.** „Nichts fällt mir ein" ist keine zulässige Antwort — wer
keinen Schwachpunkt findet, hat nicht hingesehen.

| Fall | Was der Mensch sieht | Was der Server tut |
|---|---|---|
| Der Mensch antwortet auf etwas anderes als gefragt | | |
| Der Mensch korrigiert etwas Altes | | |
| Das Modell fällt aus / antwortet nicht | | |
| _(eigener Fall)_ | | |

- **LÜCKE:** _(was in der Vorgabe noch fehlt — gemeldet, nie aufgefüllt, D14)_
- **Schwachpunkt (mindestens einer, selbst benannt):** …

---

## 7. Prüfung

- **Testfälle** _(TC-… nach T1, mit Spur M/H nach T7)_
- **Verhaltens-Eval nötig?** _(ja, sobald eine Prompt-Regel aus Abschnitt 2 ein Messkriterium
  braucht — Vorlage: `docs/templates/Verhaltens-Eval-Template.md`)_
- **Ändert dieses Gespräch ein bestehendes Verhalten?** Dann im selben Commit alle Verhaltens-Szenarien
  mit der alten Erwartung suchen und anpassen _(v3.9, K-T5; Verhaltens-Eval-Vorlage §5a)_.
- **Gibt es dieses Gesprächsmuster im Code schon einmal?** _(Wenn ja: Befund. Ein Fehler, der in
  einer Kopie behoben wird, kehrt in der anderen zurück. Zusammenziehen ist Shared-Kernel-Arbeit —
  eigene, sequenzielle Welle.)_
