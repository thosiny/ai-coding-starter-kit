## Dialogregeln Sprache S1–S4 und Übertragung D1–D14 (v0.1 — Hypothesen, noch nicht bewiesen)

> **Ergänzung zu `.claude/rules/dialog.md` (D1–D14) — ersetzt nichts.** Gilt zusätzlich für jedes
> zielgeführte Gespräch, das **gesprochen** geführt wird: Telefon-Agent, Sprach-Widget im Browser,
> WhatsApp-Anruf. Für Text-Dialoge gilt weiterhin nur `dialog.md`.
>
> **Status: unbewiesen.** D1–D14 sind in einem **Text-Chat** mit Claude belegt (Projekt bpa-agent,
> Juli/August 2026). Für **Sprache** (Speech-to-Speech, z. B. Gemini 3.8 Live über LiveKit) ist
> **keine** dieser Regeln und **keine** der neuen Regeln S1–S4 belegt. Alles in dieser Datei ist eine
> Hypothese, bis der Voice-Agent-POC sie bestätigt oder widerlegt. Jede Regel trägt deshalb einen
> **Prüfweg** — eine Regel ohne Messkriterium darf nicht als „bewiesen" geführt werden (D13).
>
> Erstellt 10.12.2026. Nach dem POC: belegte Regeln mit Beleg versehen und Status auf
> „verbindlich" setzen, widerlegte streichen. Versionsnummer dann auf v1.0.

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

---

### Durchsetzung (vorläufig)

- Ein Sprach-Gespräch braucht zusätzlich zum Dialog-Entwurf (`dialog.md`) je Schritt eine Angabe zu
  **S1** (Latenzbudget des Werkzeugs) und **S3** (welche Angaben der Server normalisiert).
- Der Quality-Auditor prüft diese Datei als Teil der Kategorie „Dialogführung", **meldet Verstöße
  aber bis v1.0 nur als Hinweis, nicht als FAIL** — eine unbewiesene Regel darf keine Abnahme blockieren.
- Nach dem POC: je Regel eine Zeile „Beleg: …" (Datum, Testfall, Ergebnis) oder Streichung.
