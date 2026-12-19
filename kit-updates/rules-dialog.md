## Dialogregeln D1–D14 (v1.1 — verbindlich)

> **Profil `dialog`** (v3.10). Im Projekt installiert unter `.claude/rules/dialog.md`; gilt nur in Projekten,
> deren `CLAUDE.md` die Zeile `Profile: dialog` (bzw. `dialog, voice`) trägt. Bei zwei oder mehr Kanälen
> zusätzlich `.claude/rules/mehrkanal.md` (MK1–MK4).

Gilt für **jedes zielgeführte Gespräch**, das eine Anwendung mit einem Menschen führt: ein
Einrichtungs-Assistent, ein Interview, eine geführte Prüfung. Ergänzt — ersetzt nicht — die
Testregeln T1–T11 und die Kommunikationsregeln K1/K2.

**Zielgeführt** heißt: Das Gespräch hat ein Ergebnis, das am Ende vorliegen muss, und einen
Weg dorthin, den das System kennt. Ein offener Chat ist nicht gemeint.

---

### Warum es diese Regeln gibt

In einem realen Projekt wurde ein solches Gespräch von null aufgebaut. Innerhalb von zwei Tagen
traten **sieben** Fehler auf, bei denen der Ablauf stehenblieb, obwohl Code und Prompt sich nicht
geändert hatten. Jeder wurde einzeln gefunden, einzeln diagnostiziert, einzeln behoben — und der
folgende Fehler war jedes Mal die nächste Schale derselben Zwiebel.

**Ursache: Es gab keine Schicht, in die die Antworten gehört hätten.** Ein zielgeführtes Gespräch
besteht aus drei Schichten, und das Projekt hatte nur zwei davon als Ort im Code:

| Schicht | Frage | Wo sie im Projekt lebte |
|---|---|---|
| **Zustand** | Was ist wahr? | in der Datenbank — vorhanden |
| **Politik** | Was ist jetzt fällig? | **nirgends — sie steckte im Prompt** |
| **Sprache** | Wie sage ich es? | im Prompt — vorhanden |

Jeder der sieben Fehler war ein **Politik**-Fehler. Repariert wurde jedes Mal in der **Sprache** —
mit einem weiteren Satz im Prompt, der bei jedem Gesprächszug erneut bezahlt wird und der beim
nächsten Mal wieder nicht griff. D1–D14 geben der mittleren Schicht einen Ort und eine Vorschrift.

---

# Block 1 — Der Aufbau

### D1 — Drei Schichten, drei Orte

**Zustand**, **Politik** und **Sprache** liegen in getrennten Dateien und werden getrennt geprüft.

- **Zustand** — aus der Ablage abgeleitet, nie geraten. Eine Funktion, die aus dem gespeicherten
  Stand sagt, was gilt.
- **Politik** — aus dem Zustand abgeleitet, nie vom Modell entschieden. Eine Funktion, die sagt,
  welche Handlung jetzt fällig ist.
- **Sprache** — der Prompt. Er formuliert; er entscheidet nicht.

**Der Prüfsatz:** Wenn du eine Verhaltenskorrektur schreiben willst, frage zuerst, in welche der
drei Schichten sie gehört. Landet sie zum dritten Mal in der Sprache, liegt der Fehler in der
Politik.

### D2 — Jeder Schritt hat eine Systemtatsache, die ihn abschließt

Vor dem Bau steht je Schritt fest: **Woran erkennt der Server, dass dieser Schritt erledigt ist?**
Gibt es darauf keine Antwort, ist der Schritt nicht gebaut, sondern gehofft.

*Belegt:* Ein Modell erklärte im Gespräch eine Verteilung für „bestätigt", während der Systemstand
weiter „eingeladen" lautete — und glaubte danach der eigenen Aussage. Der Fehler wurde mit einer
Prompt-Regel geschlossen und kehrte unter neuer Nummer zurück.

**Folgeregel: „angezeigt" und „bestätigt" sind zwei verschiedene Tatsachen.** Zwischen ihnen liegt
die Arbeit des Menschen. Wer sie zusammenfasst, muss aus dem Verhalten des Modells raten, ob der
Mensch fertig ist.

### D3 — Der Zustand kommt aus der Ablage, nie aus dem Gesprächsverlauf

Fortschritt, Auswahl, Zwischenstände werden aus gespeicherten Daten abgeleitet, nicht aus der Zahl
oder dem Inhalt der Nachrichten.

*Belegt:* Der Fortschritt wurde anfangs aus der Zahl der getippten Nachrichten geschätzt. Jede
Rückfrage des Menschen zählte ihn falsch weiter.

### D4 — Ein Werkzeug-Ergebnis trägt einen Auftrag, keine Quittung

Was das Modell nach einem Werkzeugaufruf zurückbekommt, benennt die **nächste fällige Handlung**,
abgeleitet aus dem tatsächlichen Zustand. `{ok:true}` ist keine Rückmeldung — es ist eine Quittung,
und auf eine Quittung antwortet ein Modell mit einer Quittung.

*Belegt:* Nach `{ok:true, step:3}` antwortete das Modell „Notiert." und stellte die nächste Frage
nicht. Mit dem Auftrag im Ergebnis fragte es weiter.

### D5 — Ein Auftragstext sagt, was zu tun ist, in Reihenfolge — nie, was zu unterlassen ist

Verbote werden befolgt, indem das Verbotene entfällt — auch dort, wo es erwünscht gewesen wäre.

*Zweimal belegt, gleiche Bauart:*
- „Drucke die Liste nicht aus", unmittelbar unter der druckreifen Liste → das Modell druckte sie
  in drei verschiedenen Formaten binnen 90 Sekunden, bei identischem Code und Prompt.
- „Bestätige nicht bloß" → das Modell bestätigte gar nicht mehr und sprang wortlos weiter.

**Richtig ist die positive Reihenfolge:** „Bestätige zuerst in einem Satz, was du erfasst hast.
Rufe danach das Widget auf."

**Wächter (Pflicht):** Ein automatischer Test spielt alle erzeugten Auftragstexte gegen mehrere
Zustände durch und schlägt bei „nicht", „nie", „kein", „do not", „never" an. Deterministisch,
kostenlos, findet den nächsten Fall vor dem Testtag.

---

# Block 2 — Der einzelne Gesprächszug

### D6 — Arbeit und Abschluss sind zwei Ressourcen

Ein Zug, in dem das Modell arbeitet (Werkzeuge ruft), braucht am Ende einen Zug, in dem es
**spricht**. Beides aus demselben Kontingent zu bezahlen heißt: **Je mehr ein Zug leistet, desto
sicherer endet er stumm.**

**Der Abschluss wird reserviert, nicht budgetiert.** Die Obergrenze gilt für die Arbeitsphase.
Endet sie an der Grenze, folgt **ein** Aufruf ohne Werkzeuge — außerhalb des Kontingents. Ohne
Werkzeuge kann ein Modell nur sprechen; die Garantie hängt damit an der **Form des Aufrufs**, nicht
an einer Bitte im Prompt.

*Belegt:* Ein Zug, der vier Angaben aus einem Dokument eintrug, verbrauchte alle vier Arbeitsrunden
und endete mit „Ausgezeichnetes Dokument!" — ohne Frage. Der Mensch musste selbst nachfragen. Dieser
Reparatur-Zug kostete **62 %** des ursprünglichen Zuges; ein reservierter Abschlussaufruf hätte
**rund ein Viertel davon** gekostet. Die Lösung ist billiger als der Fehler.

### D7 — Eine Wiederholung ist keine Arbeit

Trägt das Modell etwas ein, das vor diesem Zug bereits stand, verbraucht das kein Kontingent. Die
Wiederholung wird ausgeführt (Korrekturen müssen möglich bleiben), sie zählt nur nicht — **und das
Ergebnis benennt sie ausdrücklich**, damit sie aufhört.

*Belegt:* Das Modell trug bei jedem Zug alle bisherigen Schritte erneut ein und hatte das Kontingent
verbraucht, bevor es zum Fragen kam.

### D8 — Der letzte Ausweg braucht kein Modell

Jeder Zug hat einen erzwungenen Ausgang. Die letzte Schicht darf **nicht** von einem weiteren
Modellaufruf abhängen, denn genau der kann ausfallen.

**Drei Schichten, jede billiger als die davor:**

| Schicht | Was sie tut | Art |
|---|---|---|
| 1 | Das Modell spricht selbst | guter Weg |
| 2 | Reservierter Abschlussaufruf ohne Werkzeuge | guter Weg |
| 3 | **Vom Server gehaltene Rückfallantwort je Schritt** | **Sperre** |

Nur Schicht 3 ist eine Sperre. Die ersten beiden sind Wahrscheinlichkeiten. Verwechsle sie nicht.

### D9 — Eine Sperre kann in zwei Richtungen irren

Jede Server-Sperre wird gegen den **Normalfall** geprüft, nicht nur gegen den Fehlerfall, den sie
verhindern soll. Und: Löscht eine Sperre eine Nachricht vollständig, wird sie **nicht** angewendet
und der Fall laut gemeldet — eine leere Antwort sieht für den Menschen aus, als sei die Anwendung
kaputt, und das ist schlimmer als das Symptom.

*Belegt:* Eine Sperre gegen ausgedruckte Listen entfernte Blöcke ab drei Listenzeilen. Das Modell
hängte seine nächste Frage direkt unter zwei erledigte Schritte — drei Zeilen am Stück. Die Frage
fiel mit. Beim Menschen kam eine leere Blase an, während die Telemetrie 90 erzeugte Token auswies.

---

# Block 3 — Kosten und Wahrheit

### D10 — Nie zwei Wahrheitsquellen über dieselbe Sache

Weichen zwei Darstellungen desselben Sachverhalts voneinander ab, glaubt das Modell — oder der
Mensch — womöglich der falschen. Daraus folgt konkret:

- **Keine Zusammenfassung neben dem Zustand.** Was gilt, steht an einer Stelle.
- **Keine zwei sichtbaren Antworten auf eine getippte Nachricht.**
- **Kein Nacherzählen von Inhalten, die die Oberfläche ohnehin zeigt** — stattdessen dorthin
  verweisen.

### D11 — Der veränderliche Zustandsblock trägt Zustand, nicht Inhalt

Der Block, der dem Modell bei jedem Zug den Stand mitteilt, steht **hinter** dem Caching-Haltepunkt
und enthält **nur, was das Modell für den aktuellen Zug braucht**:

- Volltext **nur** für den aktiven Schritt,
- für alle übrigen: Nummer, Bezeichnung, „gefüllt/leer", Herkunft — **kein Text**,
- eine Anzeige-Obergrenze je Eintrag, unabhängig von der Speichergrenze.

*Belegt, zweifach:* (a) Ein veränderlicher Block **vor** dem Haltepunkt brach den Vorhalt bei jedem
Zug — 40 von 70 Aufrufen legten den ganzen Verlauf neu an und trugen **80 %** der Kosten des
Durchlaufs. (b) Der Volltext aller Einträge im Block wächst unbemerkt: bei einer Speichergrenze von
2.000 Zeichen je Schritt und sieben Schritten sind das rund **3.500 Token je Zug**, ohne dass
irgendetwas es begrenzt.

### D12 — Ein großer Inhalt geht genau einmal mit

Ein hochgeladenes Dokument, ein langer Bericht, eine Datenliste: Der Volltext geht in **einen**
Modellaufruf. Dauerhaft bleiben wenige kleine Angaben — Name, Inhaltsangabe, Fundstelle —, damit
das Modell die Quelle bei Bedarf gezielt erneut anfordern kann.

**Der Server entscheidet aus dem Zustand, wann „einmal" vorbei ist, nicht das Modell.**

*Belegt:* Solange der Abschluss des Lesevorgangs davon abhing, dass das Modell ein Werkzeug ruft,
schrieb es den Aufruf einmal als Fließtext — und der Volltext ging bei **jedem** Folgezug erneut
mit: 0,037 statt 0,005 USD je Zug.

### D13 — Jede Verhaltenskorrektur im Prompt wird bei jedem Zug bezahlt

Bevor eine Regel in den Prompt geschrieben wird, gilt die Reihenfolge: **serverseitig erzwingbar?**
→ Sperre. **Erzwingbarer Schatten vorhanden?** (die Qualität einer Handlung ist nicht messbar, ihr
*Stattfinden* oft schon) → Schatten sperren, Rest messen. **Regel steht schon da und wirkt nicht?**
→ keine Wiederholung, sondern die Form ändern, die zum falschen Verhalten einlädt. **Wirklich neu
und nicht erzwingbar?** → Prompt-Regel zulässig, **aber nur mit einem Messkriterium**.

*Belegt:* Weil jede Korrektur eine neue Prompt-Regel wurde, stieg die Eingabe je Zug in drei Tagen
von 3.462 auf 18.000 Token — eine Verfünffachung, die bei jedem einzelnen Zug bezahlt wird.

### D14 — Eine Lücke wird gemeldet, nie stillschweigend gefüllt

Trifft ein Zug auf etwas, das nicht zusammenpasst — eine Quelle liefert nichts, ein Schlüssel
trifft nicht, eine Vorgabe ist unvollständig —, dann ist der einzige zulässige Ausgang
**leer plus Befund**, nie **plausibel plus Schweigen**. Das gilt für das Modell und für den Code
gleichermaßen:

- Findet ein Nachschlag nichts, bleibt das Feld **leer** und trägt „nicht gefunden". Es wird nicht
  mit dem nächstbesten Treffer belegt.
- Kann das Modell einen Schritt aus den vorliegenden Daten nicht abschließen, **hält es an und sagt
  das**. Es erzeugt keinen eigenen Inhalt, der wie ein Ergebnis aussieht.
- Jede Zeile, die in eine Ablage geht, trägt ihre **Herkunft** (welche Quelle, oder „vom Modell
  erzeugt"). Eine Zeile ohne Herkunft ist selbst ein Befund.
- Die Prüfung sitzt an der **Eingangsschwelle des Schrittes, in dem die Lücke entsteht** — nicht an
  einer späteren Sperre. Eine Sperre drei Schritte weiter meldet zwar, aber sie meldet den falschen
  Schritt, und der Mensch sucht den Fehler dort, wo er nicht ist.

*Warum das eine eigene Regel ist:* D2 verlangt je Schritt eine abschließende Systemtatsache, D9
warnt vor Sperren, die in zwei Richtungen irren. **D14 betrifft den Moment davor** — in dem noch
gar keine Sperre nötig wäre, weil das System die Lücke bereits selbst zugeschüttet hat.

*Belegt, viermal:*

1. **BUG-45** — die Maske erfand still einen Rahmen, statt „keine Vorlage" zu melden.
2. **BUG-53** — eine Sitzung wurde ohne Prozesse angelegt; auffällig wurde es erst Schritte später.
3. **BUG-61** — die Vorlagen trugen erfundene Kennungen; die Beschreibungssuche lieferte dadurch
   zu 217 von 222 Knoten die Beschreibung eines *anderen* Prozesses: fachlich sauber formuliert,
   plausibel zu lesen, am falschen Knoten.
4. **13.08.2026** — Adam schrieb den Rahmen komplett selbst: 8 Kategorien, 10 Prozessgruppen,
   **null** Unterprozesse, deutsche Namen, eigene Beschreibungen. Er hat die vorhandenen
   (schlechten) Vorlagen nicht einmal geöffnet. Gemeldet hat es die Sperre aus PKT-2 — **bei
   Schritt 10**, nicht bei Schritt 3, wo der Rahmen entstand.

> **Eine fehlende Beschreibung sieht man. Eine falsche glaubt man.**

**Zwei Bauarten, die diese Regel ausdrücklich mitmeint:**

- **Eine Vorbelegung auf einem Feld, das eine Sachaussage trägt** (nicht bloß einen
  Anzeige-Zustand), braucht eine Begründung an Ort und Stelle. Ohne sie ist sie ein Verstoß gegen
  diese Regel. *Belegt: **BUG-54** war genau diese Konstruktion — `processes: []` als stille
  Voreinstellung, und aus fünf Kategorien wurden fünf Gruppen mit null Prozessen. Ohne diese
  Klausel verbietet D14 das Symptom, nicht die Bauart.*
- **Ein Prüfmittel, das seine Voraussetzung nicht hat, meldet das** — es meldet nicht Erfolg. Sonst
  füllt es „ungeprüft" mit „in Ordnung" auf, derselbe Fehler eine Ebene höher. *Belegt: Der
  Nachweis, dass `pcf_id` über Modelle hinweg dasselbe Element bezeichnet, geht erst mit dem
  zweiten Modell. Bis dahin ist er offen, nicht bestanden.*

*Messkriterium (Pflicht nach D13):* Eine Abfrage auf Zeilen ohne Herkunftsangabe in den
Ergebnistabellen des Gesprächs läuft als Regressionstest mit. Sie ist die Gegenprobe zu dieser
Regel — und sie wird einmal absichtlich rot gemacht, bevor sie als Wächter gilt.

---

### Durchsetzung

- **Vor dem Bau** eines Gesprächs liegt ein ausgefüllter **Dialog-Entwurf**
  (`docs/templates/Dialog-Entwurf-Template.md`) vor: Ziel, Schritte, je Schritt die abschließende
  Systemtatsache (D2), und die Trennung „Server erzwingt / Prompt bittet" (D13).
  **Ohne ihn ist das Gespräch nicht baureif.**
- **Der Wächter aus D5** ist ein Pflichttest, kein Vorschlag.
- Der **Quality-Auditor** prüft D1–D14 als eigene Kategorie „Dialogführung"; ein Verstoß blockiert
  die Abnahme.
- Existiert dasselbe Gesprächsmuster ein **zweites** Mal im Code, ist das ein Befund: Ein Fehler,
  der in einer Kopie behoben wurde, kehrt in der anderen zurück. *So ist es tatsächlich passiert —
  die Werkzeug-Schleife war in einem Gespräch längst gelöst und wurde in das zweite nicht
  mitgenommen.* Zusammenziehen ist **Shared-Kernel-Arbeit**: eigene, sequenzielle Welle.
- Läuft ein Gesprächskern über mehrere Kanäle, gelten zusätzlich MK1–MK4 (`.claude/rules/mehrkanal.md`).
- Alle Ausgaben an den Menschen folgen zusätzlich K1/K2.
