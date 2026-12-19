## Dialogregeln Sprache S1–S6 und Übertragung D1–D14 (v0.2 — Hypothesen, Belegstand 19.12.2026)

> **Profil `voice`** (setzt Profil `dialog` voraus). Im Projekt installiert unter `.claude/rules/dialog-voice.md`.
> **Ergänzung zu `.claude/rules/dialog.md` (D1–D14) — ersetzt nichts.** Gilt zusätzlich für jedes
> zielgeführte Gespräch, das **gesprochen** geführt wird: Telefon-Agent, Sprach-Widget im Browser,
> WhatsApp-Anruf. Für Text-Dialoge gilt weiterhin nur `dialog.md`.
>
> **Status: unbewiesen.** D1–D14 sind in einem **Text-Chat** mit Claude belegt (Projekt bpa-agent,
> Juli/August 2026). Für **Sprache** (Speech-to-Speech, z. B. Gemini 3.8 Live über LiveKit) ist
> zunächst **keine** dieser Regeln und **keine** der neuen Regeln S1–S6 belegt. Alles in dieser Datei ist eine
> Hypothese, bis der Voice-Agent-POC sie bestätigt oder widerlegt. Jede Regel trägt deshalb einen
> **Prüfweg** — eine Regel ohne Messkriterium darf nicht als „bewiesen" geführt werden (D13).
>
> Erstellt 10.12.2026. v0.2 (19.12.2026, v3.10): erste Belege aus einem realen Sprach-POC nachgetragen
> (Abschnitt „Belegstand"), neue Hypothesen S5 und S6, Abschnitt „Bekannte Fallen". Nach dem POC-Gate:
> belegte Regeln auf „verbindlich" setzen, widerlegte streichen. Versionsnummer dann auf v1.0.

---

### Warum es diese Datei gibt

Im Chat kann der Server eine fertige Antwort noch abfangen, bevor der Mensch sie liest (so arbeitete
die Sperre in D9). **Am Telefon ist das Gesagte gesagt.** Alles, was verhindert werden muss, lässt
sich nur **vor oder in einem Werkzeugaufruf** sperren — also in der Politik-Schicht auf dem Server.
D1 und D13 werden dadurch zu den tragenden Regeln; einige andere brauchen eine andere Umsetzung,
und für einige stimmt die Begründung (Kosten über Caching der Anthropic-API) nicht mehr.

---

# Teil 1 — Übertragung von D1–D14 auf Sprache

Spalte **Übertragbar:** *direkt* = gilt unverändert · *anders* = Ziel gilt, Umsetzung ändert sich ·
*testen* = offen, ob die Regel bei Sprache überhaupt stimmt.

| Regel | Übertragbar | Was sich bei Sprache ändert | Prüfweg im POC |
|---|---|---|---|
| **D1** Drei Schichten | direkt | Politik (Öffnungszeiten, Einmal-Code, Arbeitszeit für Übergabe) im MCP-Server, nie im Prompt | Code-Review: keine Geschäftsregel nur im Prompt |
| **D2** Systemtatsache je Schritt | anders | „angezeigt vs. bestätigt" wird „zurückgelesen vs. bestätigt". Der Server hört das „Ja" nicht → zwei Werkzeuge: `termin_vorschlagen` liefert Kennung, erst `termin_bestaetigen(kennung)` bucht | Testfall: Buchung ohne vorherigen Vorschlag wird vom Server abgelehnt |
| **D3** Zustand aus der Ablage | direkt | Erfasste Angaben (Name, Zeit, Sprache) per Werkzeug speichern, nie aus dem Gesprächsverlauf ableiten | Testfall: Meinungswechsel mitten im Gespräch |
| **D4** Ergebnis trägt Auftrag | direkt | Werkzeug-Ergebnis sagt, was jetzt zu **sagen** ist („Lies Name, Tag und Uhrzeit zurück und frag nach einem Ja") | Eval: Anteil Züge mit Folgefrage nach Werkzeugaufruf |
| **D5** Positive Reihenfolge, keine Verbote | **testen** | Googles Leitfaden für Gemini Live empfiehlt ausdrücklich einen Teil „Was es nie tun darf". Widerspruch zu D5 | A/B-Versuch: 8 Szenarien, je 5 Durchläufe, Verbots- vs. positive Fassung, Deutsch |
| **D6** Arbeit und Abschluss getrennt | anders | Wird zu „nie Stille" (siehe S1). Nach jedem Werkzeug-Ergebnis muss gesprochen werden; Gemini Live steuert das über `tool_response_scheduling` (noch nicht getestet) | Messung: Stille nach Werkzeugaufruf in Sekunden |
| **D7** Wiederholung ist keine Arbeit | direkt | Bei kurzen Anrufen selten relevant | nur beobachten |
| **D8** Letzter Ausweg ohne Modell | anders | Der Ausweg liegt auf Telefonie-Ebene: aufgenommene Ansage plus Weiterleitung oder Rückruf-Ticket — ohne Modellaufruf | Testfall: Modell-Verbindung bricht ab → Ansage + Ticket |
| **D9** Sperre irrt in zwei Richtungen | anders | Gesprochenen Text filtern ist unmöglich. Gilt nur noch für Werkzeug-Sperren (z. B. Öffnungszeiten-Sperre lehnt gültige Buchung um 18:59 ab) | Testfall je Sperre im Normalfall und im Grenzfall |
| **D10** Nie zwei Wahrheitsquellen | anders | Keine Oberfläche zum Verweisen. Neue Form: nie zwei Stimmen gleichzeitig (Modell und Server-Ansage überlappen nicht) | Testfall: Fallback-Ansage während Modell spricht |
| **D11** Zustandsblock klein | **testen** | Begründung beruhte auf Anthropic-Caching. Eine Live-Sitzung hält den Kontext selbst; Kosten und Latenz entstehen anders | Messung: Tokens und Latenz je Zug über die Gesprächsdauer |
| **D12** Großer Inhalt genau einmal | direkt | Katalog, lange FAQ über Werkzeug abrufen, nicht in die System Instruction | Code-Review |
| **D13** Prompt-Korrektur kostet jeden Zug | anders | Reihenfolge (erst Sperre im Server, dann Prompt) gilt verschärft. Ob längere Anweisungen Kosten **und Latenz** treiben, ist offen | Messung wie D11, plus Latenz bei 2 Prompt-Längen |
| **D14** Lücke melden, nie auffüllen | direkt | Fehlt ein Preis oder eine Öffnungszeit in der Konfiguration, sagt der Agent das und bietet Rückruf an — erfindet nichts | Testfall: Frage nach nicht konfigurierter Leistung |

---

# Teil 2 — Neue Regeln nur für Sprache

### S1 — Nie Stille: jeder Werkzeugaufruf hat ein Latenzbudget

Vor jedem Werkzeugaufruf sagt der Agent kurz, was er tut. Jedes Werkzeug hat eine Zeitgrenze
(Vorschlag: 1,5 s). Wird sie überschritten, folgt ein Zwischensatz — ausgelöst vom Server, nicht
erhofft vom Modell. *Annahme dahinter:* Eine Sekunde Stille wirkt am Telefon wie ein Abbruch.
**Prüfweg:** Stille-Dauer nach Werkzeugaufruf je Anruf messen; Ziel: kein Fall über 2 s.

### S2 — Wahr ist, was der Anrufer gehört hat

Wird der Agent unterbrochen, gilt nur der tatsächlich gesprochene Teil. Ein abgebrochener Satz ist
keine Zusage, keine Bestätigung und keine erteilte Information. Zusagen hängen deshalb immer an einer
Systemtatsache (D2), nie an einem Satz. **Prüfweg:** Testfall mit Unterbrechung genau während der
Bestätigung; Transkript (`interrupted`) und Buchungsstand müssen übereinstimmen.

### S3 — Zahlen, Uhrzeiten und Daten normalisiert der Server

Das Modell übergibt, was der Anrufer gesagt hat; der Server übersetzt sprachtypische Angaben
(„halb fünf", „a las cinco y media", „un quart de cinc") in eine eindeutige Uhrzeit und liefert die
Form zum Zurücklesen in der Gesprächssprache. Das Modell rechnet nicht selbst. **Prüfweg:**
Unit-Tests der Normalisierung je Sprache plus Datengenauigkeit ≥ 95 % in der POC-Testmatrix.

### S4 — Die Gesprächssprache ist Zustand

Die Sprache wird beim ersten Erkennen gespeichert und bei einem Wechsel per Werkzeug aktualisiert —
nicht in jedem Zug neu geraten. Zusammenfassungen an die Firma gehen in der Sprache des Inhabers,
unabhängig von der Gesprächssprache. **Prüfweg:** Kriterium „Sprachverhalten ≥ 95 %" der
POC-Testmatrix, inklusive Wechsel Spanisch ↔ Katalanisch.

### S5 — Hören vor Sprechen (v3.10, B32, F9)

Die meisten Restfehler eines Sprach-Agenten sind **Hörfehler**, keine Handlungsfehler: falsch gehörte
Uhrzeiten („halb fünf" als 17:30), Namen unter Lärm, eine Verneinung, die in der Mitschrift zum „Ja"
wird. Darum gilt — **vor** dem Ausbau auf weitere Sprachen oder Kanäle:

1. **Ersterkennung und Korrekturfähigkeit getrennt messen.** Zwei Kennzahlen statt einer: „beim ersten
   Mal richtig verstanden" und „nach Korrektur des Anrufers richtig". Eine einzige Kennzahl pendelt je
   nachdem, ob der Testanrufer korrigiert, und sagt dann nichts.
2. **Rückfragen baut der Server, nicht der Prompt:** zweite Lesart anbieten, wenn eine Angabe mehrdeutig
   ist („halb fünf — also 16:30?"); nach der zweiten Verneinung desselben Werts ums **Buchstabieren**
   bitten und den buchstabierten Wert im Server zusammensetzen (S3); eine **Verneinung** in der
   Antwort auf eine Rücklesung erkennt der Server und bucht dann nicht (D2, S2).
3. **Rauschfilter und andere Eingangs-Einstellungen per Messversuch mit Gegenprobe** entscheiden
   (gleiche Anrufe mit und ohne Filter), nicht mit einer weiteren vollen Prüfrunde ins Blaue.
4. **Grenze der Spracherkennung ist eine eigene Befundklasse** (F9): Entscheidet der Server auf einer
   falschen Mitschrift richtig, ist das kein Fehler des Agenten und keiner des Testaufbaus. Die Analyse
   jedes gefallenen Anrufs ordnet ihn genau einer Klasse zu: **Agent · Testaufbau · Grenze Spracherkennung**.

*Annahme dahinter:* Jede neue Sprache multipliziert die Hörfehler; erst wenn die Korrekturwege tragen,
lohnt der Ausbau. **Prüfweg:** Je Prüfrunde beide Kennzahlen aus Punkt 1 getrennt ausweisen; je
Rückfrage-Weg aus Punkt 2 ein Testfall im Anrufer-Test mit absichtlich falsch gehörtem Wert;
Messversuch aus Punkt 3 mit Gegenprobe dokumentiert; jeder gefallene Anruf trägt eine der drei Klassen.

### S6 — Was das Modell nicht zuverlässig liefert, bearbeitet der Server nach; Klang wird gehört, nicht beschrieben (v3.10, F8)

D13 gilt auch für Ton und Klang: Eine Eigenschaft, die das Modell trotz Anweisung nicht zuverlässig
liefert (Sprechtempo, Lautstärke, Pausen), wird **deterministisch nachbearbeitet** — z. B. eine
Zeitdehnung je Ansage, gespeichert als Faktor, angewendet vor der Prüfung — statt die Anweisung zu
verschärfen. **Klangentscheidungen** (Stimme, Tempo, Tonfall) legt der Agent dem Menschen als
**Hörvarianten A/B/C/D** vor, nicht als Schleife „etwas schneller bitte".
*Beleg:* Die Anweisung „zügig" änderte die gemessenen Silben je Sekunde nicht; drei Hörproben-Runden
mit geänderten Anweisungen blieben ohne Entscheidung, eine Runde mit vier Hörvarianten entschied sie.
**Prüfweg:** Die nachbearbeitete Größe wird gemessen (z. B. Silben/s je Ansage) und liegt im Zielband;
jede Klangentscheidung im Entscheidungslog verweist auf die gewählte Hörvariante.

---

### Belegstand (v0.2, 19.12.2026 — aus einem realen Sprach-POC, v3.10, B33)

Eine Belegzeile macht eine Regel **nicht** verbindlich — das entscheidet erst das POC-Gate (v1.0).
Sie zeigt, wo die Hypothese schon geprüft wurde und mit welchem Ergebnis.

| Regel | Stand | Beleg |
|---|---|---|
| **S3** Server normalisiert Uhrzeiten | **belegt** | Das Modell rechnete „halb fünf" selbst in 17:30 um und übergab die Uhrzeit fertig; seit der Server Tag und Uhrzeit aus der Mitschrift liest, ist der Fehler geschlossen. Lehre: S3 gehört von Anfang an in den Werkzeug-Eingang, nicht in den Prompt (Abschlussbericht M1, Delta 1). |
| **D5** positive Fassung vs. Verbots-Teil | **teilweise geprüft** | A/B-Versuch 9 Szenarien × 5 Durchläufe: beide Fassungen 45/45, Verbots-Fassung 6 % teurer und langsamer. **Grenze:** Deckeneffekt (beide 100 %) und Näherungsmodell im Text-Test statt Live-Modell — ein Vorteil einer Fassung in schweren Gesprächen ist nicht ausgeschlossen. Positive Fassung bleibt Betriebsfassung. |
| **D8** letzter Ausweg ohne Modell | **belegt** | Verabschiedet sich der Anrufer und legt das Modell nicht auf, beendet der Server das Gespräch nach 2 s selbst; Gegenfall: bei offenem Rückruf hält eine Server-Sperre das Gespräch offen (D9 in beide Richtungen geprüft). |
| **S1** nie Stille über 2 s | **nur das Messverfahren belegt — Ziel weiter verfehlt** | Die Stille-Messung stimmt erst, seit der Beginn der Stille rückdatiert und gleiche Größen verglichen werden (Abweichung Protokoll/Kontrolle vorher bis 6 s). Das Ziel „kein Fall über 2 s" wurde in **jeder** Prüfrunde verfehlt (letzte Runde 3 Fälle, Nachprüfung 2). S1 bleibt Hinweis, kein Abnahme-Blocker. |
| **S5** Hören vor Sprechen | Hypothese, Indizien | In einer Prüfrunde waren alle 6 Fehler bei „Angaben richtig erfasst" falsch gehörte Uhrzeiten oder Namen; 8 von 9 gefallenen Anrufen lagen unter Lärm oder Unterbrechung. Ein Rauschfilter-Messversuch hob die bestandenen Lärm-Anrufe von 5/16 auf 10/16. |

---

### Bekannte Fallen (Werkzeug-Hinweise, keine Regeln — v3.10, B37)

Stand Dezember 2026, Stack LiveKit Agents + Gemini Live. Vor jedem Einsatz gegen die aktuelle
Werkzeugversion prüfen; eine Falle, die nicht mehr auftritt, wird gestrichen, nicht stehen gelassen.

| Falle | Woran man sie erkennt | Was hilft |
|---|---|---|
| **CLI-Anmeldeschalter** | Nach einem Versionswechsel der LiveKit-Befehlszeile bricht das Bereitstellen ab | Den von der neuen Version verlangten Anmeldeschalter im CI-Lauf setzen; Werkzeugversion festschreiben (B16). Prüfschritte („gibt es den Agenten schon?") brechen bei Fehler ab statt ihn zu verschlucken. |
| **Agent-Adresse ohne `wss://`** | Gehosteter Agent startet nicht, eigene Prüfung lehnt die Adresse ab | Alle Adress-Schemata zulassen, die das SDK selbst akzeptiert — eine engere eigene Prüfung ist eine Annahme, keine Sicherheit. |
| **„Inference region restriction"** | Im EU-Projekt sind nur EU-verfügbare Modelle erreichbar | Im Dashboard ablesen und im Entscheidungslog festhalten; antwortet der EU-Weg im Live-Test, ist der Datenstandort empirisch belegt. |
| **Kaltstart im Gratis-/Build-Tarif** | Begrüßung nach ~15 s statt ~2,5 s nach Leerlauf | Kaltstart getrennt messen und melden; Kriterium „Begrüßung in 3 s" nur auf warmem Agenten werten oder Tarif mit Mindestinstanz. |
| **Rauschfilter (z. B. Krisp)** | Kurze Äußerungen unter Dauerrauschen bleiben ohne Reaktion | Per Messversuch mit Gegenprobe einschalten (S5 Punkt 3). |
| **Kein Textmodus mit Werkzeugen im Live-Modell** | Der Text-Test kann das Live-Modell nicht nutzen | Text-Test mit einem Näherungsmodell derselben Familie, Ergebnisse als „Näherungswert" kennzeichnen (D14). |
| **Stille-Messung über Kontinente** | Kontrollmessung des Testanrufers weicht von der Agenten-Messung ab | Rückdatierte Agenten-Messung zählt; Übertragungsweg des Test-Läufers (z. B. Runner in den USA ↔ Agent in der EU) als Rest-Abweichung ausweisen. |
| **Kontingent des Anrufer-Modells** | Prüfrunde bricht mitten in der Matrix ab | Kontingent vor der Runde prüfen und im Budget führen; Teilläufe im Bericht kennzeichnen. |

---

### Durchsetzung (vorläufig)

- Ein Sprach-Gespräch braucht zusätzlich zum Dialog-Entwurf (`dialog.md`) je Schritt eine Angabe zu
  **S1** (Latenzbudget des Werkzeugs), **S3** (welche Angaben der Server normalisiert) und **S5**
  (welche Server-Rückfrage greift, wenn die Angabe falsch gehört wurde).
- Prüfberichte des Anrufer-Tests ordnen jeden gefallenen Anruf einer Befundklasse zu
  (Agent · Testaufbau · Grenze Spracherkennung, S5 Punkt 4).
- Der Quality-Auditor prüft diese Datei als Teil der Kategorie „Dialogführung", **meldet Verstöße
  aber bis v1.0 nur als Hinweis, nicht als FAIL** — eine unbewiesene Regel darf keine Abnahme blockieren.
- Nach dem POC-Gate: je Regel eine Zeile im Belegstand (Datum, Testfall, Ergebnis) oder Streichung.
