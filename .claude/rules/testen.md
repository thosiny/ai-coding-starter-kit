## Testregeln T1–T13 (v3.1 — verbindlich)

Gilt für ALLE Agenten, die Arbeit planen, bauen, prüfen oder übergeben: Orchestrator,
Spec-Writer, Architekt, Builder, Tester A (`/qa-explore`), Tester B (`/qa`), Quality-Auditor.
Ergänzt — ersetzt nicht — die Entscheidungen der Architektur-Notiz vom 21.07.2026
(Story als Rückgrat, Given/When/Then, echte Testdaten, Mehrwert-Check).

**Begriffe (v3.9, B2):** Je Meilenstein entscheidet der Mensch genau zweimal: **Start Mx**
(Freigabe des Arbeitsplans) und **Abnahme Mx** (Ende des Meilensteins). Freigabe und Abschluss
einer Bauwelle innerhalb eines Meilensteins heißen **Wellen-Prüfung** und macht der Product
Manager selbst. Früher hießen diese Punkte „Tor 1" und „Tor 2"; Definitionen in `docs/Glossar.md` §4.

**Warum es diese Regeln gibt.** Die Methodik war am 21.07. bereits entschieden und die Vorlage
lag vor — trotzdem blieben Testpläne leere Skelette, der Testumfang wurde nicht vorgeschlagen,
und Anforderungen aus Testrunden versickerten in Fließtext. Belege aus dem Repo (Stand 25.07.):
`docs/tests/PROJ-35-*.md` enthält noch `_TBD_`; über 17 Feature-Specs werden nur **6
verschiedene** Anforderungs-Nummern überhaupt zitiert; es gibt **neun** „Feedback-Runde"-
Abschnitte in Specs und **keiner** davon trägt eine Anforderungs-Nummer.

**Ursache: Die Kette Anforderung → Story → Testfall → Ergebnis war nirgends geschlossen, und
die Rückleitung vom Test in die Anforderungen fehlte ganz.** T1–T10 schließen genau das.

---

# Block 1 — Vor dem Bau

### T1 — Eine Nummernkette, vier Glieder

Jedes Artefakt trägt seine Nummer **maschinenlesbar in einer eigenen Zeile**. Nur so lässt sich
der Abdeckungs-Report (T2) ohne Zusatzdokument erzeugen.

| Glied | Nummer | Wohnort (die einzige Quelle) |
|---|---|---|
| Anforderung | `REQ-<Phase>-<Nr>`, z. B. `REQ-P2-04` | `docs/requirements.md` |
| Feature | `PROJ-<n>` | `features/INDEX.md` |
| User Story / Arbeitspaket | `PROJ-<n>/PKT-<m>` | Feature-Spec `features/PROJ-<n>-*.md` |
| Testfall | `TC-<n>-<lfd>`, z. B. `TC-35-01` | Testdokument `docs/tests/PROJ-<n>-*.md` |
| Befund | `BUG-<xx>` | `docs/Bug-Tracker.md` (einzige Nummernvergabe) |

**Pflichtzeilen (genau dieses Format, sonst greift der Report nicht):**

```markdown
### Paket PKT-2: <Kurzname>
- **Story-ID:** PROJ-35/PKT-2
- **Story:** Als <Rolle> möchte ich <Ziel>, um <Nutzen>.
- **Anforderungen:** REQ-P2-04, REQ-P2-05
```

```markdown
### TC-35-01 — <Kurzname>
- **Story:** PROJ-35/PKT-2 · **Anforderungen:** REQ-P2-04 · **Kriterium:** AC2
- **Status:** offen | bestanden (<Datum>) | gefallen → BUG-<xx>
```

**Zwei harte Regeln:**
- **Keine Story ohne Anforderungs-Bezug.** Findet sich keine passende Anforderung, ist entweder
  die Anforderung nicht geschrieben (dann nachtragen) oder die Story nicht begründet (dann streichen).
- **Kein Testfall ohne Story-Bezug.** Ein Testfall, der zu keiner Story gehört, prüft etwas,
  das niemand bestellt hat.

### T2 — Abdeckungs-Report statt Extra-Dokument

Es gibt **kein** drittes Verzeichnis und keine gepflegte Story-Tabelle. Die Frage „ist jede
Anforderung umgesetzt und getestet?" wird **auf Zuruf als Report erzeugt**, indem die drei
Quellen über die Nummern aus T1 verbunden werden:

| Anforderung | Klartext | Story | Testfälle | Ergebnis |
|---|---|---|---|---|
| REQ-P2-04 | <…> | PROJ-35/PKT-2 | TC-35-01, TC-35-03 | 2/2 bestanden |
| REQ-P2-07 | <…> | **— keine Story —** | — | **Lücke** |
| — | — | PROJ-35/PKT-4 | TC-35-06 | **Story ohne Anforderung** |

Der Report zeigt genau die drei Lückenarten: **Anforderung ohne Story**, **Story ohne Testfall**,
**Testfall ohne Ergebnis** — plus verwaiste Stories ohne Anforderung.

**Stufe 1 (ab sofort):** Der Orchestrator erzeugt den Report auf Zuruf aus den Dateien.
Kein Bauaufwand, sofort verfügbar.
**Stufe 2 (später):** ein Skript `scripts/abdeckungs-report.ts` mit Knopfdruck — erst, wenn die
Nummerndisziplin aus T1 nachweislich hält. *Warum in dieser Reihenfolge:* Ein Skript gegen
lückenhafte Nummern erzeugt einen Report, der Lücken übersieht statt sie zu zeigen — und
niemand merkt es. Erst die Disziplin, dann die Automatik.

### T3 — Testbereitstellung ist Bringschuld der Maschine

Der Mensch bekommt eine **arbeitsfertige Testumgebung** und nichts zu basteln:

- **Eine anklickbare, vollständige URL** — nie Bausteine zum Zusammensetzen, nie „ersetze `<id>`".
- **Zugang** benannt (Rolle, E-Mail; das Passwort tippt der Mensch selbst).
- **Testdaten angelegt** und der **Ausgangszustand sauber** — über den Datenbank-Zugang (MCP)
  vom Orchestrator hergestellt.
- **Aufräumen macht die Maschine.** Der Mensch löscht **niemals** Sessions oder Testdaten und
  schreibt **niemals** SQL, weder zum Vorbereiten noch zum Aufräumen.
- **Testdaten hängen am Lauftag (v3.9, F3).** Datumsabhängige Testdaten („am Freitag",
  „morgen um 10") werden vor jedem Lauf gegen den Lauftag geprüft (Feiertage, Wochenende,
  Monatswechsel) — oder der Test setzt eine **feste Bezugszeit** (Testuhr). Feiertagsfenster
  stehen im Arbeitsplan als „keine Prüfläufe". *Belegt:* In einem realen Projekt fielen
  Wunschtermine vom Lauftag aus auf einen Feiertag; der Lauf maß den Testaufbau statt den Agenten.
  **Prüfsatz:** Ein Prüflauf ohne Vermerk „Lauftag geprüft" oder „feste Bezugszeit" ist nicht auswertbar.

**Eine Testübergabe, die den Menschen SQL tippen oder eine URL zusammensetzen lässt, ist nicht
übergabefähig** — genauso wie ein Verstoß gegen die Klartext-Regeln K1/K2.

### T4 — Teststrategie wählt der Mensch, der Orchestrator schlägt vor

Mit dem Arbeitsplan zu **Start Mx** legt der Product Manager je Welle **drei Stufen mit Kosten
und Nutzen** vor, plus eine Empfehlung mit Begründung. Der Mensch wählt dort **einmal** für den
Meilenstein. Kommt später eine Welle hinzu, wählt der PM in der Wellen-Prüfung innerhalb des
freigegebenen Rahmens selbst und meldet die Wahl im Abschlussbericht.

| Stufe | Was läuft | Dein Zeitaufwand | Wann sinnvoll |
|---|---|---|---|
| **Schlank** | nur Maschine (Logik-, UI-, Zugriffstests, ggf. Verhaltens-Eval) | ~0 | interne Änderung, kein neues Nutzererlebnis, Anforderungen stabil |
| **Standard** | Maschine + du prüfst den Kernpfad (die 2–3 wichtigsten Testfälle) | 10–20 Min | übliche Feature-Welle |
| **Voll** | Maschine + du prüfst alle H-Testfälle + **Explorationsrunde** (T6) | 30–60 Min | neues, sichtbares Feature; dialog- oder gestaltungslastig; Anforderungen noch weich |

Der Vorschlag nennt immer beides: **was die gewählte Stufe nicht findet** und **was die nächsthöhere
zusätzlich fangen würde.** Ohne diesen Satz ist der Vorschlag nicht entscheidungsreif.

**Kostenangabe ist Pflicht (ergänzt 26.07.).** Je Stufe nennt der Vorschlag die **erwarteten
API-Kosten in Dollar** — nicht nur den Zeitaufwand des Menschen. Grundlage ist die Telemetrie
`llm_usage` vergleichbarer Läufe, nicht eine Schätzung aus dem Gefühl. Nach dem Testlauf meldet
der Orchestrator die **tatsächlichen** Kosten dazu (Soll-Ist).
*Warum diese Regel entstanden ist:* In einem realen Projekt kostete ein einziger Live-Testtag **rund 14 USD**,
weil bei jedem Gesprächszug die gesamte Unterhaltung erneut voll bezahlt wurde. Niemand hat das
vorher angesagt, und es fiel erst auf der Rechnung auf. Eine Teststufe ohne Preisschild ist
keine Entscheidungsgrundlage.

**Kostenbremse:** Überschreitet ein Testlauf die im Vorschlag genannte Größenordnung deutlich,
bricht der Orchestrator ab und meldet — er läuft nicht still weiter.

### T5 — Vorher-Abgleich: Anforderungen und Stories vor dem Bau durchgehen

**Bevor** gebaut wird, legt der Product Manager mit dem Arbeitsplan zu **Start Mx** den
fachlichen Stand zur Durchsicht vor (für eine nachträglich eingeplante Welle: in der
Wellen-Prüfung, mit Rückfrage nur bei geändertem Umfang) —
nicht den Bauplan, sondern **was gebaut werden soll**:

1. **Je Story:** die Story in Klartext, die Anforderungen, die sie erfüllt, und die
   Abnahmekriterien in Alltagssprache.
2. **Anforderungen, die dieses Feature betreffen, aber in keiner Story dieser Welle vorkommen** —
   je Zeile die Einordnung „bewusst später" oder „übersehen".
3. **Mindestens ein offener Punkt oder eine Schwäche, die der Orchestrator selbst sieht.**
   Pflicht, nicht Kür. „Alles klar" ist keine zulässige Antwort — ein Orchestrator, der nie einen
   Schwachpunkt findet, hat nicht hingesehen.
4. **Die Frage:** „Hast du Ergänzungen?"

Ergänzungen des Menschen werden **vor dem Bau** zu Anforderungen (`REQ-`) und Stories — nie zu
Notizen im Chat. *Warum dieser Zeitpunkt:* Neun „Feedback-Runde"-Blöcke in den Specs sind der Beleg,
dass fachliche Klärung heute **nach** dem Bau passiert. Das ist die teuerste Reihenfolge.

# Block 2 — Beim Testen

### T6 — Explorationsrunde und die Rückleitung neuer Anforderungen

**Was:** Der Mensch sieht sich den fertigen Build **frei** an — ohne Testfälle, ohne Klickpfad —
um Anforderungen nachzuschärfen.

**Wann:** Sie ist Teil der Stufe „Voll" (T4) und wird damit **vor** dem Bau eingeplant.
Zusätzlich **muss** der Orchestrator sie **nach** dem Bau erneut anbieten, wenn einer dieser
Auslöser eintritt — mit Begründung, auch wenn vorher „schlank" gewählt wurde:
- Das Feature ist neu und für Nutzer sichtbar, und der Mensch hat es noch nie live gesehen.
- Es ist dialog- oder gestaltungslastig (dort sind geschriebene Anforderungen erfahrungsgemäß unvollständig).
- Der Bau ist von der Spec abgewichen, oder der Architekt musste fachlich raten.
- In Stufe A gab es auffällig viele Befunde — ein Zeichen, dass die Anforderungen unklar waren.

**Die Rückleitung (der eigentliche Zweck):** Alles, was in der Explorationsrunde auffällt, wird
**getrennt** und **beides bekommt eine Nummer**:

| Art | Wohin | Ergebnis |
|---|---|---|
| **Fehler** — gebaut, funktioniert aber nicht wie vereinbart | zentraler Bug-Tracker (T8) | `BUG-xx` |
| **Neue Anforderung** — funktioniert wie vereinbart, aber so wollen wir es nicht mehr | `docs/requirements.md` | neue `REQ-`, daraus eine Story, daraus Testfälle |

**Es gibt keinen Fließtext-Abschnitt „Feedback-Runde" mehr.** Was keine Nummer bekommt,
existiert nicht — es wird sonst weder gebaut noch getestet noch wiedergefunden.

### T7 — Maschine vor Mensch

**Abdeckung.** Jeder Testfall trägt eine Spur: **M** (Maschine) oder **H** (Mensch).
**Voreinstellung ist M.** „H" braucht eine Begründung in einem Satz, und nur vier Gründe sind
zulässig: Sprach-/Dialogqualität · visuelles Zusammenspiel · echter Login end-to-end ·
ausdrückliche Ansage des Menschen. Der Orchestrator **legt vor, er fragt nicht.**
Klartext bei Start Mx: „Von 12 Testfällen prüft die Maschine 10, du prüfst 2 — hier sind die zwei und warum."

**Der Schnitt — immer Maschine:**

| Prüfart | Womit | Wann |
|---|---|---|
| Prompt-Struktur (Regel steht im Prompt) | Vitest-Prompt-Test | jede Prompt-Änderung |
| Server-/Datenbanklogik | Vitest-Integrationstest (echte DB) | jede Routen-/Aktions-Änderung |
| Verhaltens-Adhärenz des KI-Dialogs (nur mit Profil `dialog`, v3.10) | Verhaltens-Eval (`evals/`, Vorlage aus dem Profil), harte Kriterien als **pass^k** (in allen k Läufen bestanden, nie nur „mindestens einmal") | vor der abschließenden Wellen-Prüfung jeder Welle, die Prompt oder Werkzeuge berührt |
| UI-Rauchtest | Playwright | jede UI-Änderung |
| Zugriffsschutz / RLS | Integrationstest mit eingeschaltetem Zugriffsschutz | jede Datenänderung |
| Regression | vollständiger Testlauf | vor jedem Push |

**Nur noch Mensch:** finale Dialogqualität und Tonfall · visuelles Zusammenspiel ·
Explorationsrunde (T6) · **ein** vollständiger End-to-End-Durchlauf mit echtem Login je Release ·
begründete H-Fälle.

**Einmal-Regel:** Was der Mensch findet, findet er **genau einmal**. Zu jedem menschlichen
Befund entsteht im selben Fix-Zug ein automatischer Test (Vitest, Playwright oder Eval-Kriterium),
der ihn künftig fängt. Ein Fix ohne diesen Test gilt als unfertig.

**Modellwahl des Testers (Tokenmodell R3):** Jeder Testfall trägt `skriptfähig` (fester Klickpfad
→ Tester auf **Haiku**, ein Fehlversuch eskaliert auf Sonnet) oder `explorativ` (adaptives Klicken
→ **Sonnet**). Ausgearbeitete Testfälle machen das Prüfen deterministisch — genau der Fall, für
den R3 das kleine Modell vorsieht. Diese Regeln sollen das Testen **billiger** machen, nicht teurer.

### T8 — Befunde und Nachweis

- **Zentraler Bug-Tracker ist Pflicht (v3.9, B21):** Alle Befunde stehen in **einer** Datei,
  `docs/Bug-Tracker.md` — sie ist die einzige Quelle (D10). Eine Befundliste je Feature
  (`docs/tests/PROJ-<n>-befunde.md`, Vorlage `docs/templates/Befundliste-Template.md`) ist nur
  noch eine **abgeleitete Sicht** (gefiltert oder erzeugt), nie eine zweite gepflegte Liste.
  *Belegt:* In einem realen Projekt führte ein Strang Listen je Feature und vergaß zwei; die
  Regelprüfung fiel genau daran. **Prüfsatz:** Jede BUG-Nummer, die irgendwo zitiert wird, steht
  im Tracker; eine Sicht, die vom Tracker abweicht, ist selbst ein Befund.
- Je Befund: **BUG-ID** · **Testfall-ID**, bei dem er auffiel · Soll vs. Ist in Klartext ·
  Root-Cause-Zeile („Ursache: X. Diese Änderung entfernt X durch Y.") · Fix · der automatische
  Test aus der Einmal-Regel · Nachtest-Ergebnis.
- **Learning ist Pflicht (v3.11):** Jeder nicht bestandene Testfall bekommt drei Angaben: **Ist-Ergebnis** ·
  **Learning** (ein Satz: was wissen wir jetzt, das wir vorher nicht wussten?) · **Fließt ein in** (der Ort im Repo).
  Der Fall wird erst geschlossen, wenn die Änderung dort steht und der Nachtest bestanden ist.

  | Ursache | Ort im Repo |
  |---|---|
  | Regel falsch angewendet | Code, mit automatischem Test |
  | Wort oder Begriff nicht verstanden | Wortliste oder Konfiguration |
  | Ausgabe des Modells unpassend | Prompt oder Beispiel — Neues ersetzt Schwächeres, der Text wächst nicht unbegrenzt |
  | Anforderung war unklar | `docs/requirements.md`, danach neuer Testfall |
  | Vorgehen war falsch | Vorschlag für `/kit-update` |
- **Eine Nummernvergabe:** IDs kommen aus `docs/Bug-Tracker.md`. Nie ein zweiter Nummernkreis.
- **Der Testfall-Status ist der Abnahmenachweis.** Ein Testfall wird abgearbeitet, bis er
  **geschlossen** ist (bestanden mit Datum). Das Briefing zur Abnahme Mx zitiert Testfall-Zeilen — keine Prosa.
- **Rückmeldung nur der Abweichungen:** Der Mensch meldet nur die nicht bestandenen Testfälle plus
  das beobachtete Ist-Verhalten — nie das ganze Protokoll.
- **Kein Fix ohne Eintrag. Keine Abnahme Mx (und kein Wellen-Abschluss) mit offenen Einträgen
  im Bug-Tracker** für die betroffenen Features — außer der Mensch verschiebt einen ausdrücklich
  (Vermerk mit Datum und Wortlaut).

### T11 — Kostenmaßstab: Einheiten, Budget, Eskalation

Kostenaussagen sind nur vergleichbar, wenn die Einheit dabeisteht. Deshalb gelten **fünf
Einheiten**, von klein nach groß. Jede Kostenangabe nennt ihre Einheit **und** das Szenario —
„das kostet 4 Dollar" ohne Einheit ist keine Aussage.

| Einheit | Definition | Wie gemessen |
|---|---|---|
| **Zug (API-Aufruf)** | **Ein** Modellaufruf = **eine** Zeile in `llm_usage`. Die atomare technische Einheit. | direkt aus der Telemetrie |
| **Nutzerzug** | **Eine** vom Menschen getippte Nachricht — kann **mehrere** API-Aufrufe auslösen, weil jeder Werkzeugaufruf eine Fortsetzung erzeugt. **Das ist die Einheit, in der dem Menschen Kosten genannt werden** („was kostet es, wenn der Mitarbeiter etwas tippt"). | Aufrufe geteilt durch getippte Nachrichten aus der Nachrichtentabelle |

**Der Umrechnungsfaktor wird je Lauf gemessen, nie angenommen** (Schärfung 27.07.). Beobachtet wurden in einem realen Projekt **1,53** und einen Tag später **1,97** — er steigt, wenn die Persona mehr Werkzeuge
nutzt, und ändert sich damit mit **jeder** Welle. Eine hinterlegte Spanne lädt zum Hochrechnen mit
dem falschen Wert ein: Wer mit 1,5 statt 1,97 rechnet, unterschätzt die Kosten je getippter
Nachricht um gut ein Viertel. **Jede Kostenmeldung nennt den Faktor des jeweiligen Laufs mit.**
*Gleiche Logik wie beim Warm-Schwellwert: keine feste Zahl für etwas, das mit dem System driftet.*
Ein **steigender** Faktor ist selbst ein Befund — er bedeutet mehr Werkzeugaufrufe je Nachricht und
treibt die Kosten auch bei perfektem Vorhalt.
| **Dialogdurchlauf** | **Ein** vollständiges Skript-Gespräch von Start bis zum definierten Endzustand. Trägt immer den Szenarionamen und die erwartete Zahl der Züge. | Summe der Züge eines Durchlaufs |
| **Eval-Lauf** | **N Dialogdurchläufe desselben Szenarios** plus die zugehörigen Judge-Aufrufe. **Das ist die Einheit, die ein Budget bekommt.** | Summe aller Züge + Judge |
| **Wellen-Testlauf (Stufe A)** | **Alle maschinellen Testfälle einer Welle, einmal durchlaufen.** Enthält kostenlose Anteile (Playwright, Logik-Tests ohne Modell) und ggf. Dialog-Testfälle. | Summe der modellbasierten Anteile |
| **Live-Testtag** | Was der Mensch an einem Tag von Hand durchklickt. Wird **nicht** je Lauf budgetiert, sondern je Tag beobachtet. | Tagessumme aus `llm_usage` |

**Die Vergleichsgröße über alles hinweg sind die Kosten je Zug.** Sie hängen nicht von der
Szenariolänge ab und sind deshalb die einzige Zahl, mit der man Äpfel mit Äpfeln vergleicht.
Wird ein Lauf teurer, muss der Orchestrator sagen **welche** Einheit gewachsen ist: mehr Züge
oder teurere Züge. Das sind zwei völlig verschiedene Ursachen.

**Drei Schärfungen der Messvorschrift (nach einer realen Fehlmessung in einem Caching-Paket):**

1. **Jede Kostenmeldung nennt Nutzerzüge UND API-Aufrufe getrennt.** Eine Zahl „je Zug" ohne
   Angabe, welcher Zug gemeint ist, gilt als nicht gemeldet. *Anlass: „70 Züge" waren 70 API-Aufrufe
   und nur rund 40 Nutzerzüge — die Kosten je getippter Nachricht lagen dadurch um **76 % höher**
   als berichtet (0,041 statt 0,0233 USD).*
2. **„Warm" ist nicht `cache_read > 0`.** Ein Aufruf, der nur den unveränderlichen Vorspann
   wiedererkennt und den ganzen Rest neu bezahlt, ist **nicht** warm. Verbindliche Definition:
   **Ein Zug gilt als warm, wenn `cache_read_input_tokens` größer ist als der unveränderliche
   Vorspann** (System-Prompt plus Werkzeugdefinitionen). Der Schwellwert wird **nicht als feste
   Zahl** hinterlegt — er ändert sich mit jeder Prompt-Änderung — sondern je Lauf aus der aktuellen
   Vorspann-Größe berechnet.
   *Anlass: Nach der alten Definition galten 98,6 % der Aufrufe als warm, während 80 % der Kosten
   aus genau diesen Aufrufen kamen. Eine Messvorschrift, die einen Kostenanstieg als Erfolg
   ausweist, ist schlimmer als keine.*
3. **Der aussagekräftigste Nachweis ist Wachstum, nicht ein Anteil.** Greift der Vorhalt über einen
   Zug hinaus, **wächst** `cache_read_input_tokens` mit dem Gespräch. Bleibt der Wert konstant, wird
   nur der Vorspann wiederverwendet. Diese Prüfung ist deterministisch, kostet nichts und ist
   fälschungssicher — sie gehört in jede Caching-Abnahme.

**Zwei Zahlen, die man nie vermischen darf (Schärfung 26.07.):**

- Der **Zielwert** sagt, was ein Lauf kosten **darf**, damit er sich lohnt. Er ist eine
  Nutzenentscheidung und wird **nicht** nachgezogen, wenn der Verbrauch steigt.
- Der **Messstand** sagt, was ein Lauf gerade **kostet**. Er wird bei **jeder** Messung mit Datum
  fortgeschrieben.

*Warum die Trennung:* Zöge man den Zielwert am Messstand nach, wäre das Budget nie überschritten —
es würde jede Verteuerung nachträglich legitimieren. Der Abstand zwischen beiden **ist** die
Information. Wächst er, ist das ein Befund, kein Grund zum Anpassen.

**Wo die Zahlen stehen — nicht hier:** Diese Regel ist die **Vorschrift** —
wie gemessen und gemeldet wird. Die **Zahlen** (Messstand, Vergleichsbasis, entschiedene Fragen,
gemachte Messfehler) leben in **`docs/Kosten-Kompendium.md`** (anzulegen nach Vorlage: `docs/templates/Kosten-Kompendium-Template.md`), gepflegt bei jeder Messung.
*Warum getrennt:* In einem realen Projekt stand die Messstand-Tabelle **zweimal** — hier und im Kompendium.
Genau die Doppelpflege, die diese Regeln sonst überall verhindern. Bei Widerspruch gilt: **diese
Datei für das Verfahren, das Kompendium für die Zahlen.**

**Zielwert je Eval-Lauf — bleibt bei einem Messstand-Update unverändert:**

| Schwelle | Betrag | Herleitung |
|---|---|---|
| **Richtwert** | `<Betrag>` | Ein Eval-Lauf soll vor jeder prompt-berührenden Welle laufen können, ohne dass jemand darüber nachdenkt. |
| **Obergrenze** | `<Betrag>` | Was ein Lauf kosten darf, damit er sich bei der erwarteten Wellenfrequenz lohnt. Zugleich die Ausgangsmessung abzüglich der im Caching-Paket **garantierten** Mindest-Ersparnis. |
| **Harter Abbruch** | `<doppelte Obergrenze>` | doppelte Obergrenze — hier läuft etwas grundsätzlich falsch |

*Der Zusammenhang zum Caching-Paket ist Absicht:* Dessen Abnahmeschwelle wird so gewählt, dass der
Eval-Lauf **gerade noch** unter die Obergrenze fällt. Verfehlt es sein Ziel, wird der Eval
automatisch zu teuer — man kann nicht eine der beiden Zahlen still aufweichen.

**Eskalationsstufen:**
- **Unter dem Richtwert** → laufen lassen, Kosten hinterher im Bericht nennen. Keine Rückfrage.
- **Zwischen Richtwert und Obergrenze** → laufen lassen, aber im Bericht **auffällig markieren**
  mit einem Satz, welche Einheit gewachsen ist.
- **Über der Obergrenze** → **vor dem Lauf anhalten und um Erlaubnis fragen.** Die Begründung
  muss dreierlei nennen: (1) welche Einheit gewachsen ist — mehr Züge oder teurere Züge,
  (2) warum, (3) welche billigere Alternative es gäbe (weniger Durchläufe? kürzeres Szenario?
  günstigeres Modell für den Judge?). „Es ist eben teurer" ist keine Begründung.
- **Über dem harten Abbruch** → **mitten im Lauf abbrechen**, nicht still weiterlaufen, und
  melden (Kostenbremse).

**Schätzung und Freigabetext (v3.9, B35/F4/F5):**
- **Die Kostenschätzung vor einem Lauf kommt aus dem letzten gemessenen vergleichbaren Lauf**
  (Kosten je Zug bzw. je Dialogdurchlauf × geplante Anzahl), **berechnet im Werkzeug**, das den
  Lauf startet — nicht aus Annahmen und nicht von Hand im Chat. Fehlt ein gemessener Lauf, sagt
  das Werkzeug „Schätzung ungeeicht" (D14) statt einer Zahl. *Belegt:* Eine ungeeichte Schätzung
  (8,32 USD) ließ die Kostenbremse einen Lauf vor dem ersten Gespräch anhalten; gemessen
  kostete er 2,73 USD.
- **Eine Freigabe nennt die exakte Anzahl** der Durchläufe **inklusive** Zusatzfälle und möglicher
  Teilläufe (z. B. Wiederholung nach Ratenbegrenzung) und den Betrag dafür. *Belegt:* Freigegeben
  waren 48 Durchläufe; die Matrix hatte 48 + 6 Zusatzfälle plus einen Teillauf → +14 %.
- **Prüfsatz:** Die Freigabezeile und die Laufzeile im Kosten-Kompendium nennen dieselbe Anzahl;
  weicht sie ab, ist das ein Befund.

**Dienste- und Plattformkosten (v3.9, B9/F1):** T11 regelt Modellkosten je Lauf. Rechenzeit,
Hosting, Telefonie und andere Dienste stehen in `docs/Budget-und-Dienste.md` (Vorlage
`docs/templates/Budget-und-Dienste-Template.md`) mit Monatsbudget, Hochrechnung und Warnschwelle
75 % — Verfahren im Vorgehensmodell §10. Die Hochrechnung verantwortet Claude, nicht der Mensch.

**Nacheichung ist Pflicht — aber nur des Messstands.** Der Orchestrator trägt bei **jeder**
Kostenmessung eine neue Zeile in die Messstand-Tabelle ein, mit Datum und Grundlage; nicht erst
nach einer Abnahme. **Der Zielwert bleibt dabei unberührt.** Liegt der Messstand über der
Obergrenze, ist das der auslösende Befund — er wird gemeldet, nicht wegdefiniert. Eine Änderung
des Zielwerts ist eine Entscheidung des Menschen und braucht eine eigene Begründung.

**Eine Prompt-Regel ist keine Sperre .** Wurde dieselbe Lücke schon
einmal mit einer Prompt-Regel geschlossen und ist erneut aufgetreten, gilt die Prompt-Regel als
gescheitert: Die Sperre gehört in den Server. Ein Verhaltens-Eval kann **messen**, ob ein Modell
eine Regel befolgt — er kann nicht erzwingen, dass es sie befolgen **muss**. Ein Eval-Kriterium
ersetzt daher nie ein Gate im Code; es ergänzt es.

**Dieselbe Logik gilt für den Wellen-Testlauf:** Der Teststrategie-Vorschlag (T4) nennt je Stufe
die erwarteten Kosten; überschreitet der Lauf sie um mehr als die Hälfte, gilt dieselbe
Eskalation.

### T12 — Prüfrunden-Übersicht nach jeder Testrunde (Pflicht)

Ergänzt 16.12.2026 auf ausdrücklichen Wunsch des Menschen („die möchte ich ab jetzt immer sehen,
sobald eine Testrunde abgeschlossen ist“).

**Wann:** Nach **jeder** abgeschlossenen Testrunde, die Kennzahlen misst (Prüfrunde/Checkpoint,
Anrufer-Matrix, Eval-Lauf, Wellen-Testlauf mit Kennzahlen, gezielte Nachprüfung).

**Was:** Die erste Meldung an den Menschen nach der Runde enthält — direkt nach dem Kopf-Block
„Worum es hier geht“ (K2) — diese Tabelle, **vor** jeder Erklärung:

| Kennzahl | Ziel | Runde N−1 | Runde N |
|---|---|---|---|
| KZ1 Anliegen erkannt | ≥ 90 % | 97,9 % | 95,8 % ✓ |
| KZ2 richtige Aktion | ≥ 90 % | 93,8 % | **89,6 % ✗** |

**Kennzahl-Kürzel (v3.9, B10):** Neue Projekte nummerieren Kennzahlen mit **KZ1, KZ2, …** — „K1/K2"
sind die Kommunikationsregeln. Laufende Projekte behalten ihre Kürzel, damit Berichte über die
Runden vergleichbar bleiben; der Kopf-Block (K2) erklärt sie dort.

**Regeln:**
- Je Kennzahl eine Zeile: Kürzel **und** Klartext-Name (Regel K1), Zielwert mit Einheit, Wert der
  **vorigen vergleichbaren** Runde und der aktuellen Runde.
- In der aktuellen Spalte steht hinter jedem Wert **✓** (Ziel erreicht) oder **✗** (verfehlt).
  Verfehlte Werte der vorigen Runde tragen ebenfalls ✗.
- **Fett** ist jeder Wert, dessen Ziel-Status sich gegenüber der vorigen Runde geändert hat
  (erreicht ↔ verfehlt) — so sieht der Mensch auf einen Blick, was sich bewegt hat.
- Nicht gemessene Kennzahlen stehen als „nicht gemessen“ mit Grund, nie weggelassen (D14).
  Gibt es keine vorige Runde: „—“.
- Darunter: **„Was das heißt“** in 2–4 Klartext-Punkten (Ursache, belegt oder als Vermutung
  gekennzeichnet), eine **Kostenzeile** nach T11 (Einheit, Nutzerzüge und API-Aufrufe,
  Abweichung zur Freigabe) und der **nächste Schritt**.
- Dieselbe Tabelle steht im Analyse- bzw. Ergebnisdokument der Runde (`docs/tests/…`), damit sie
  ohne Chat wiederzufinden ist.
- **Kombinierte Kennzahl nach einer Nachprüfung (v3.9, F10):** Wird nur ein Teil der Fälle
  nachgeprüft, darf der kombinierte Wert gezeigt werden — nach dieser Ersetzungsregel: ein
  nachgeprüfter Fall **ersetzt** genau seinen Fall der Hauptrunde (gleiches Szenario, gleiche
  Variante); nicht nachgeprüfte Fälle zählen mit ihrem Hauptrunden-Ergebnis. Die Spalte heißt
  „Runde N kombiniert" und steht **neben** der Spalte der Hauptrunde — **beide Werte werden
  gezeigt**, nie nur der kombinierte. Zwischen Hauptrunde und Nachprüfung darf sich nur das
  geändert haben, was die Nachprüfung prüfen soll; sonst ist es eine neue Runde.
- **Jede Kennzahl hat eine Gegenprobe, die rot werden kann (v3.9, B20).** Bevor eine Kennzahl in
  eine Gate-Empfehlung eingeht, wird einmal ein Fall gebaut oder gewählt, bei dem sie **verfehlt**
  sein muss — zeigt sie dann trotzdem „erreicht", misst sie nicht. **Messung aus Nutzersicht
  beginnt beim Nutzer:** Wartezeiten und Kosten werden ab der Handlung des Nutzers gezählt (inkl.
  Kaltstart) und als bezahlte Aufrufe, nicht aus Sicht eines Hilfsmittels. *Belegt, dreifach:* eine
  Sprachverhaltens-Kennzahl zählte Soll = Ist als Erfolg, ohne zu messen; API-Aufrufe wurden aus
  Simulatorsicht statt bezahlt gezählt; eine Latenzmessung begann erst nach dem Verbindungsaufbau
  und versteckte den Kaltstart.

### T13 — Kein Test durch den Menschen ohne freigegebenes Soll (v3.11)

*Warum es diese Regel gibt:* T1 und die Testfall-Vorlage verlangten Anforderung und Soll längst. In einem realen
Projekt wurde trotzdem eine Testsitzung ohne Soll und mit nicht freigegebenen Anforderungen angeboten — die Sperren
griffen nur bei Start und Abnahme eines Meilensteins, nicht vor der einzelnen Sitzung. Deshalb ist T13 eine
**Sperre per Skript**, keine weitere Bitte.

**Ablauf jeder Testsitzung mit dem Menschen, immer in dieser Reihenfolge:**

| Schritt | Wer | Weiter erst, wenn |
|---|---|---|
| 1. Anforderungen freigeben | Mensch | jeder Testfall hat eine freigegebene Anforderung |
| 2. Testfälle mit Gegeben / Wenn / Dann (Soll), „Darf nicht“ und „Soll im System“ | Test-Lead | der Mensch hat das Soll freigegeben |
| 3. Vorabprüfung jedes Falls ohne den Menschen | Maschine | jeder Fall bestanden |
| 4. Sperre | Skript | `testsitzung_bereit.py` meldet „BEREIT“ |
| 5. Test nach Plan | Mensch | alle Fälle durchgeführt |
| 6. Soll-Ist-Vergleich, Learning, Ziel im Repo | Test-Lead | `testsitzung_bereit.py --abschluss` meldet „BEREIT“ |
| 7. Korrektur, alle bisherigen Fälle erneut prüfen | Builder | Nachtest bestanden |

- **Ablage:** `docs/tests/Testplan-Sitzung-<n>.md`, Testfälle im Format von `docs/templates/Testfaelle-Template.md`.
- **Nichts außer der Reihe:** In der Sitzung laufen nur Fälle aus dem Plan. Was unterwegs auffällt, wird zuerst
  Anforderung und Testfall und kommt in die nächste Sitzung. Die freie Explorationsrunde (T6) bleibt möglich, wird
  aber als solche angekündigt und liefert kein „bestanden“.
- **Ein geändertes Soll braucht eine neue Freigabe** — nur für die geänderten Fälle.
- **Der Mensch liefert nur sein Urteil,** das Protokoll führt der Test-Lead.
- **Prüfsatz:** Eine Test-Anleitung an den Menschen ohne „BEREIT“ des Skripts ist nicht übergabefähig.
- **Grenze:** Das Skript erkennt, ob ein Soll da ist, nicht ob es stimmt. Das prüft der Mensch bei der Freigabe.

# Block 3 — Betrieb

### T9 — Team-Ausweis vor jedem Bauvorhaben

Vor jeder Welle und vor jedem größeren Bauvorhaben nennt der Orchestrator **unaufgefordert**
sein Team:

| Agent (Rolle) | Paket | Modell | Läuft | Erwartetes Ergebnis |
|---|---|---|---|---|

Dazu eine Pflichtzeile: „**Parallel: <n> von maximal <MAX_PARALLEL_BUILDERS> Buildern.**"
Läuft die Welle sequenziell, muss der Orchestrator **begründen, warum nicht parallel**
(Fundament-/Shared-Kernel-Arbeit, gemeinsame Dateien, Abhängigkeit, Frozen Files) — und nennen,
was bei anderem Schnitt parallel laufen **könnte**. In der abschließenden Wellen-Prüfung folgt
der Soll-Ist-Abgleich (zusammengefasst im Abschlussbericht zur Abnahme Mx):
welches Team wirklich lief, wie viele Fix-Runden je Paket, welche Reißleine nah war.

### T10 — Zwei Spuren: der Mensch wartet nie

Die Denkarbeit des Menschen läuft **parallel** zur Bauarbeit der Agenten.

- **Bau-Spur:** Agenten bauen Welle N.
- **Denk-Spur:** Mensch und Spec-Writer verfeinern die Wellen N+1 und N+2.

Pflichten des Orchestrators:
1. **Immer 2–3 Stories im Verfeinerungs-Zustand halten**, damit der Mensch nie auf den Bau wartet.
2. **Jede Statusmeldung endet mit „Woran du jetzt parallel arbeiten kannst:"** — konkret, mit
   Datei und Frage. Ein Statusbericht ohne diesen Abschluss ist unvollständig.
3. **Die nächste Welle darf in der Wellen-Prüfung freigegeben werden, während die aktuelle noch baut** — sofern
   keine gemeinsamen Dateien und keine Shared-Kernel-Arbeit betroffen sind.

**Ehrliche Grenze:** Der Input des Menschen darf beliebig vorauslaufen. Das **Bauen** bleibt bei
`MAX_PARALLEL_BUILDERS` gedeckelt, und Fundament-Arbeit bleibt sequenziell (Vorgehensmodell §6).

---

### Durchsetzung

- **Start Mx** (und die Wellen-Prüfung zum Start einer nachträglich eingeplanten Welle) ist
  gesperrt ohne: Vorher-Abgleich mit mindestens einem selbst benannten Schwachpunkt (T5) ·
  Teststrategie-Vorschlag mit drei Stufen (T4) · Testfälle mit Story- und Anforderungs-Bezug (T1/T2) ·
  Abdeckungs-Spuren M/H mit begründeten H-Fällen (T7) · Team-Ausweis (T9).
- **Abnahme Mx** (und die abschließende Wellen-Prüfung) ist gesperrt ohne: Prüfrunden-Übersicht
  der letzten Testrunde (T12) · alle Testfälle geschlossen (T8) · **keine offenen Einträge im
  zentralen Bug-Tracker** für die betroffenen Features (T8) · bei prompt-berührenden Wellen den
  Eval-Bericht · neue Anforderungen aus der Explorationsrunde als `REQ-` + Story erfasst (T6).
- **Jede Testsitzung mit dem Menschen** ist gesperrt, bis `python3 scripts/kit-checks/testsitzung_bereit.py <Testplan>`
  „BEREIT“ meldet (T13).
- Der **Quality-Auditor** prüft T1–T8 und T13 als eigene Kategorie „Testnachweis"; ein Verstoß ist ein
  FAIL und blockiert die Abnahme Mx.
- Alle Ausgaben an den Menschen folgen zusätzlich K1/K2 (`.claude/rules/kommunikation.md`).
- Die DoR-/DoD-Häkchen in `docs/Agenten-Vorgehensmodell.md` §5 sind die **Prüfstelle**, diese
  Datei ist die **Quelle** — bei Abweichung gilt diese Datei.
