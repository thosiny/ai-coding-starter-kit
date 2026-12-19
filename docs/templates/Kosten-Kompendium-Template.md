# Kosten-Kompendium — was wir über die Betriebskosten wissen

> **Zweck:** Die **eine** Datei, in der alle Messungen, Ableitungen und Entscheidungen zu den
> Betriebskosten der Anwendung stehen. Ohne sie verteilt sich dieses Wissen auf Chatverläufe,
> Übergabedokumente und Commit-Nachrichten — und Chatverläufe gehen verloren.
>
> **Wann anlegen:** Sobald die Anwendung ein KI-Modell im Betrieb aufruft. Nicht später.
> **Wer pflegt sie:** Der Orchestrator, bei **jeder** Kostenmessung — nicht erst nach einer Abnahme.
>
> **Verhältnis zu den Regeln (wichtig, sonst entsteht Doppelpflege):**
> - `.claude/rules/testen.md` §T11 ist die **Vorschrift** — wie gemessen und gemeldet wird.
> - Diese Datei ist das **Gedächtnis** — was gemessen wurde und was daraus folgte.
> - Bei Widerspruch: **T11 für das Verfahren, diese Datei für die Zahlen.**
> - **Zahlen stehen nur hier.** Keine zweite Messstand-Tabelle in den Regeln.
>
> **Für Neuzugänge:** Abschnitt 1 und 2 genügen zum Mitreden. Abschnitt 5 ist der wertvollste Teil.

---

## 1. Die Einheiten — ohne sie ist jede Zahl wertlos

„Das kostet 4 Dollar" ist keine Aussage. Fünf Einheiten, von klein nach groß:

| Einheit | Was es ist | Wofür man sie nimmt |
|---|---|---|
| **API-Aufruf** | ein einzelner Modellaufruf = eine Zeile in der Verbrauchstabelle | technische Vergleiche |
| **Nutzerzug** | **eine vom Menschen getippte Nachricht** — löst mehrere API-Aufrufe aus | **die Einheit für Gespräche mit dem Menschen** |
| **Dialogdurchlauf** | ein vollständiger Ablauf von Anfang bis Abschluss | Testplanung |
| **Eval-Lauf** | N Dialogdurchläufe desselben Szenarios plus Schiedsrichter-Aufrufe | die Einheit, die ein Budget bekommt |
| **Live-Testtag** | was ein Mensch an einem Tag von Hand durchklickt | Tagesbeobachtung |

**Der Umrechnungsfaktor Nutzerzug → API-Aufruf wird je Lauf gemessen, nie angenommen.**
Er steigt mit der Zahl der Werkzeugaufrufe und ändert sich mit jeder Welle. Eine hinterlegte
Spanne lädt dazu ein, mit dem falschen Wert hochzurechnen.

**Zwei Kostentöpfe, die nie vermischt werden dürfen:**

| Topf | Was ihn auslöst | Wer ihn spürt |
|---|---|---|
| **Betriebskosten** | ein echter Endnutzer benutzt die Anwendung | skaliert mit Nutzerzahl — die geschäftskritische Größe |
| **Entwicklungskosten** | Testläufe, Eval-Läufe, Agenten-Arbeit | fällt beim Bauen an, hört irgendwann auf |

*Warum die Trennung zählt:* Solange nur das Team testet, misst man **Entwicklungskosten** und nennt
sie versehentlich Betriebskosten. Ein Testender kennt den Ablauf und klickt zügig; ein echter
Nutzer liest, überlegt und macht Pausen — er erzeugt **mehr Kaltstarts** und damit höhere Kosten
je Nutzerzug. **Jede Messung vermerkt, aus welchem Topf sie stammt.**

**Preise (Modell `<…>`, Stand `<Datum>`), je Million Token:**

| | Preis | Faktor |
|---|---|---|
| Eingabe, normal | `<…>` | 1× |
| Eingabe, aus dem Vorhalt gelesen | `<…>` | 0,1× |
| Eingabe, in den Vorhalt geschrieben (kurzes Fenster) | `<…>` | 1,25× |
| Eingabe, in den Vorhalt geschrieben (langes Fenster) | `<…>` | 2,0× |
| Ausgabe | `<…>` | `<…>` |

> Preise nie aus dem Gedächtnis eintragen — immer aus der Preisliste des Anbieters, mit Datum.

---

## 2. Messstand — jüngste Messung zuerst

| Datum | Lauf (Art) | Topf | USD je API-Aufruf | **USD je Nutzerzug** | Faktor | Summe USD | Freigabe USD | Grundlage |
|---|---|---|---|---|---|---|---|---|
| `<Datum>` | Probelauf / volle Runde N / **Nachprüfung zu Runde N** / Eval-Lauf | Entwicklung / Betrieb | `<…>` | `<…>` | `<…>` | `<…>` | `<…>` | `<Aufrufe / Nutzerzüge, Lauf-Nr., Teilläufe, Besonderheiten>` |

**Jeder bezahlte Lauf bekommt eine Zeile — auch Probeläufe, Nachprüfungen und abgebrochene Teilläufe**
(v3.9, B40). *Beleg (aus einem realen Projekt):* Für eine Nachprüfung und eine fünfte Runde fehlten die
Zeilen; die Summe der Prüfrunden eines Meilensteins war dadurch nur rekonstruierbar, nicht ablesbar.
Die Spalte „Freigabe USD" nennt den freigegebenen Betrag; die Freigabe selbst nennt die **exakte Zahl der
Läufe bzw. Anrufe einschließlich Zusatzläufen und möglicher Teilläufe** (v3.9, F4) — sonst liegt die
Abweichung schon in der Frage.

**Kombinierte Kennzahl nach einer Nachprüfung (v3.9, F10).** Wird nach einer vollen Runde N nur ein Teil
der Fälle nachgeprüft, gilt:
1. **Ersetzungsregel:** Ein nachgeprüfter Fall ersetzt **genau** seinen Fall aus Runde N; alle anderen
   Fälle bleiben aus Runde N. Kein Fall zählt doppelt, keiner fällt weg.
2. **Kennzeichnung:** Der Wert heißt „Runde N **kombiniert**" und nennt, wie viele Fälle ersetzt wurden
   („kombiniert, 7 von 48 ersetzt").
3. **Beide Werte zeigen:** In jeder Prüfrunden-Übersicht (T12) und jeder Abnahme-Empfehlung stehen
   Runde N **und** Runde N kombiniert nebeneinander. Eine Empfehlung, die nur den kombinierten Wert
   nennt, ist nicht entscheidungsreif.
*Warum:* Nachgeprüft werden nur die gefallenen Fälle — der kombinierte Wert kann deshalb nur steigen.
Ohne sichtbaren Ausgangswert sieht eine Verbesserung durch Auswahl aus wie eine Verbesserung des Agenten.

**Die Vergleichsbasis** — der Zustand, gegen den Verbesserungen gemessen werden — steht hier
**fett markiert**. Ohne sie rechnet früher oder später jemand gegen einen Zwischenstand.

**Zielwerte je Eval-Lauf — werden bei einem Messstand-Update NICHT nachgezogen:**

| Schwelle | Betrag |
|---|---|
| Richtwert | `<…>` |
| Obergrenze | `<…>` |
| harter Abbruch | `<…>` |

*Warum die Trennung:* Zöge man den Zielwert am Messstand nach, wäre das Budget nie überschritten —
jede Verteuerung würde nachträglich legitimiert. **Der Abstand zwischen beiden ist die Information.**

---

## 3. Die Kostentreiber, in der Reihenfolge ihrer Wirkung

Je Treiber: **was er kostet · woran man ihn erkennt · Status (offen / in Arbeit / behoben)**.
Diese Liste ist projektspezifisch — die folgenden fünf treten aber bei fast jedem KI-Dialog auf:

1. **Der Gesprächsverlauf wird bei jedem Zug neu bezahlt.** Erkennbar daran, dass die Eingabe je
   Zug mit dem Gespräch wächst. Gegenmittel: Vorhalt (Caching) mit stabilem Vorspann.
2. **Der Prompt wächst mit jeder Verhaltenskorrektur.** Jede neue Regel wird bei **jedem** Zug
   bezahlt. Erkennbar an der Prompt-Größe über die Zeit.
3. **Werkzeugaufrufe vervielfachen die Zahl der Anfragen.** Jeder Werkzeugaufruf erzeugt eine
   Fortsetzung. Erkennbar am Umrechnungsfaktor.
4. **Der Verlauf wächst unbegrenzt.** Ohne Kappung steigen die Kosten je Zug monoton.
5. **Pausen über die Vorhalte-Lebensdauer kosten einen Kaltstart** — und der ist **teurer** als
   ein normaler Aufruf, weil neu geschrieben wird.

---

## 4. Entschiedene Fragen — bitte nicht neu aufrollen

| Frage | Entscheidung | Begründung |
|---|---|---|
| `<…>` | `<…>` | `<…>` |

**Die Fragen, die jedes Projekt beantworten muss** (Erfahrungswerte aus einem realen Projekt —
als Startpunkt, nicht als Vorgabe; jedes Projekt misst selbst):

- **Kurzes oder langes Vorhalte-Fenster?** Hängt an der **Häufigkeit** der Schreibvorgänge, nicht
  nur an ihrem Preis. Wird bei jedem Zug ein kleiner Betrag geschrieben, verliert das lange
  Fenster, obwohl es seltener kalt wird.
- **Gleitendes Fenster für die Kappung?** In einem realen Projekt: **verboten** — es verschiebt den
  Vorspann bei jedem Zug und erzeugt einen Schreibvorgang ohne je einen Treffer. **Teurer als gar
  kein Vorhalt.** Stattdessen in Blöcken kappen (obere und untere Marke).
- **Anfang des Gesprächs dauerhaft mitführen?** Dort in einem realen Projekt **verworfen**: Die
  ersten Züge waren reines Verfahren („los geht's", „Modus B", eine Zahl) — acht Wörter für
  Tausende Token. **Position ist kein Stellvertreter für Inhalt.**
- **Beim Kappen zusammenfassen lassen?** Dort **verworfen**: Eine Zusammenfassung ist eine **zweite
  Wahrheitsquelle** neben dem Zustand aus der Datenbank. Weichen beide ab, glaubt das Modell
  womöglich der falschen — und der Fehler wandert unbemerkt in jeden weiteren Zug.
- **Auf ein günstigeres Modell wechseln?** Erst **nach** abgeschlossener Optimierung, damit die
  Messreihe sauber bleibt. Und je Zweck entscheiden, nicht global.

---

## 5. Die Messfehler, die wir gemacht haben — der wertvollste Abschnitt

Jeder dieser Fehler hat eine Verteuerung als Erfolg ausgewiesen oder umgekehrt. Sie stehen hier,
damit sie nicht wiederkehren. **Die folgenden sechs sind aus einem realen Projekt und treten
erfahrungsgemäß überall auf — prüft eure Messung dagegen, bevor ihr Zahlen meldet:**

**5.1 „Vorhalt genutzt" war als „mehr als null gelesen" definiert.** Danach galt auch ein Aufruf
als Treffer, der nur den unveränderlichen Vorspann wiedererkannte und den ganzen Rest neu bezahlte.
Gemeldet wurden über 98 % Treffer, während 80 % der Kosten aus genau diesen Aufrufen kamen.
**Richtig:** Ein Zug zählt erst als Treffer, wenn **mehr gelesen wurde als der unveränderliche
Vorspann** — Schwelle je Lauf berechnet, nicht als feste Zahl hinterlegt (sie ändert sich mit
jeder Prompt-Änderung).

**5.2 API-Aufrufe wurden als getippte Nachrichten gemeldet.** Aus 70 Aufrufen wurden „70 Züge";
tatsächlich waren es rund 40 getippte Nachrichten. Die Kosten je getippter Nachricht lagen dadurch
um **76 % höher** als berichtet. **Richtig:** Jede Meldung nennt **beide** Einheiten getrennt und
den Faktor des Laufs.

**5.3 Ein Anteil wurde als Nachweis genommen statt Wachstum.** „98 % warm" klang nach Erfolg.
**Richtig:** Der Nachweis ist, dass die gelesenen Token über das Gespräch **wachsen**. Bleibt der
Wert konstant, wird nur der Vorspann wiederverwendet. Deterministisch, kostenlos, fälschungssicher.

**5.4 Gegen die falsche Vergleichsbasis gerechnet.** Gemeldet wurden 41 % Ersparnis — gemessen
gegen einen **kaputten Zwischenstand**. Gegen den Ausgangszustand waren es 75 %. **Richtig:** Die
Vergleichsbasis steht in Abschnitt 2 fett markiert und wird nicht stillschweigend gewechselt.

**5.5 Eine alte Notiz als Tatsache verkauft.** Eine Behauptung über das Systemverhalten stammte aus
einer Aufzeichnung des Vormonats und stimmte nicht mehr. **Richtig:** Was nicht heute gemessen
wurde, wird als **Vermutung** gekennzeichnet.

**5.6 Ein Abnahmekriterium hätte einen korrekten Bau durchfallen lassen.** Es verglich zwei
Zustände, die nicht vergleichbar waren (vor und nach der ersten Kappung). **Richtig:** Kriterien
prüfen die **Eigenschaft**, um die es geht — „beschränkt statt unbegrenzt wachsend" —, nicht zwei
willkürlich gewählte Messpunkte.

**5.7 Die Auflösung einer Doppelpflege kam nie an.** Die Messstand-Tabelle stand an zwei Orten —
in der Regel und im Gedächtnis. Sie wurde in der **Vorlagen-Kopie** entfernt und als „behoben"
gemeldet; die Datei, die die Agenten tatsächlich lesen, trug die Doppelung weiter.
**Richtig:** Zahlen nur in dieser Datei, Verfahren nur in den Regeln — **und** eine Änderung an
einer Vorlage gilt erst als erledigt, wenn die installierte Datei sie trägt. *Genau wie eine
Prompt-Regel keine Sperre ist, ist ein geschriebener Baustein keine installierte Regel.*
Bester Schutz: ein **Abgleich Vorlage gegen Installation** zu Sitzungsbeginn — deterministisch,
kostenlos, und er merkt es, bevor ein Mensch es tut.

**5.8 Einen Mittelwert je Zug als Preis je Zug behandelt.** „0,024 USD je Nutzerzug" war der
**Mittelwert über ein 36-Zug-Gespräch**, kein Stückpreis. Gemessen kostete die zweite Hälfte
desselben Durchlaufs **37 % mehr** je Aufruf als die erste, allein weil der Verlauf länger war.
Wer damit einen doppelt so langen Ablauf hochrechnet, unterschätzt ihn um rund ein Drittel.
**Richtig:** Kosten je Zug sind **nur innerhalb eines Durchlaufs** vergleichbar. Jede Angabe „USD
je Nutzerzug" nennt die **Gesprächslänge**, über die sie gemittelt wurde. Über verschieden lange
Abläufe hinweg muss die Länge mitgerechnet werden — sonst skaliert man linear, was nicht linear ist.
*Umgekehrt gilt eine gute Nachricht:* **Nach einer wirksamen Kappung wird der Verlauf flach — und
damit wird lineares Hochrechnen erstmals zulässig.** Kappung senkt nicht nur die Kosten, sie macht
sie **planbar**. Das ist ein eigener Nutzen und gehört in die Begründung des Pakets.

---

## 6. Wie man selbst nachmisst

> Abfragen gegen die Verbrauchs- und Nachrichtentabellen des Projekts. Namen anpassen.

**Kostenlage eines Durchlaufs** — Summe, Mittelwert, gelesene und geschriebene Token.
**Nutzerzüge und Faktor** — getippte Nachrichten gegen Werkzeugaufrufe; Faktor =
(Nutzerzüge + Werkzeugaufrufe) / Nutzerzüge.
**Wächst der Vorhalt?** — die gelesenen Token je Aufruf in zeitlicher Reihenfolge ausgeben. Sie
müssen steigen; ein konstanter Wert bedeutet, dass nur der Vorspann wiederverwendet wird.
**Welche Werkzeuge wie oft** — Werkzeugaufrufe nach Namen gruppieren; das zeigt, welches Werkzeug
den Faktor treibt.

*Die konkreten Abfragen gehören hierher, sobald die Tabellennamen feststehen — damit niemand sie
neu erfinden muss.*

---

## 7. Offene Fragen

| Frage | Warum sie offen ist | Was sie beantworten würde |
|---|---|---|
| `<…>` | `<…>` | `<…>` |

**Eine Frage, die fast immer offen ist und oft übersehen wird:** *Was kostet die Anwendung, wenn
ein **echter** Nutzer sie bedient?* Solange nur das Team testet, stammt der gesamte Messstand von
Personen, die den Ablauf kennen und zügig klicken. Echte Nutzer machen längere Pausen — mehr
Kaltstarts, höhere Kosten je Nutzerzug. **Der Messstand aus der Entwicklung ist eine Untergrenze,
keine Vorhersage.**
