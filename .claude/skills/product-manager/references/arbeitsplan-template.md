# Arbeitsplan <Mx> — <Name des Meilensteins>

<!-- Pflichtvorlage (v3.9, B12): gilt 1:1 für jeden Strang und jeden Meilenstein. Alle Abschnitte mit
„(Pflicht)" bleiben in dieser Reihenfolge und Nummerierung stehen; trifft einer nicht zu, steht dort
„entfällt, weil …". Die Vorprüfung (scripts/kit-checks/nachweis_vorpruefung.py) prüft die Pflichtabschnitte
an ihren Überschriften — Überschriften nicht umbenennen. Planungsbegriffe nur: Gate, Meilenstein, Epic,
Feature, Paket, Welle. -->

**Stand:** <Datum> · **Status:** Entwurf | freigegeben am <TT.MM.JJJJ HH:MM> (Start Mx, Wortlaut: „…") · **Verantwortlich:** Product Manager · **Strang:** <Name>
**Fortschritt:** <x> % (<abgeschlossene Plan-Stunden> von <Plan-Stunden gesamt>) · zuletzt aktualisiert <Datum, Uhrzeit> · **Startbereitschaft:** bereit | bereit außer <…>
**Rückfragen außerhalb Start/Abnahme:** <n> (Ziel 0 — Liste in §8)

Worum es hier geht:
- <KÜRZEL> — <Klartext> — <was du damit tust>

## 0 Entscheidungspaket Start Mx (Pflicht)
Vorlage: `docs/templates/Entscheidungsvorlage-Template.md` — hier eingebettet oder verlinkt: `<Pfad>`.
- Entscheidungen E1 … E<n> mit Empfehlung, Kosten, Folgen, Einwegtür ja/nein
- Prüfbudget-Rahmen je Checkpoint (§5)
- **Folgeaktionen mit Freigabe** (wörtlich, F1 … F<n>) — der PM zitiert die Zeile bei jeder Aktion
- Antwort des Menschen: <Wortlaut exakt> · <TT.MM.JJJJ HH:MM> · eingetragen in <Specs>

## 1 Ziel und Umfang (Pflicht)
- **Ziel:** <ein Satz>
- **Features und Pakete:** <PROJ-n (Klartext): PKT-1, PKT-2 …>
- **Anforderungen:** <REQ-…>
- **Abschluss durch:** <Abnahme Mx / POC-Gate aus Meilensteine.md> — **muss vorher erledigt sein (Approved):** <Features>
- **Nicht im Umfang:** <was bewusst fehlt, warum>

## 1a Team-Aufstellung — wer arbeitet in dieser Phase (Pflicht)
| Agent (Rolle) | Modell | Aufgabe in dieser Phase | Pakete | geplante Stunden | aktiv in Welle | warum dieses Modell |
|---|---|---|---|---|---|---|
| Product Manager | <…> | plant, entscheidet im Rahmen, berichtet | – | – | alle | – |
| Researcher (Blickwinkel …) | opus | Recherche vor dem Plan | – | | 0 | |
| Synthese-Moderator | opus | Übernehmen-oder-Bauen, E1…En | – | | 0 | |
Summe Bau-Stunden: <…> · **Vorschlag MAX_PARALLEL_BUILDERS für diesen Meilenstein:** <n> — Begründung: <…> (Entscheidung in §0)

## 1b Welle 0 — Vorbereitung und Umgebungs-Probe (Pflicht)
| Punkt | Art (Agent / nur du / Einwegtür) | wer | spätestens | Status |
|---|---|---|---|---|
| Netz-Probe: erreicht die Bauumgebung <Dienst A, B, C>? sonst Live-Tests über CI-Test-Läufer | Agent | | | |
| Werkzeug-/CLI-Versionen festgeschrieben (<Datei>) | Agent | | | |
| Checkpoint-Tabelle gegen Test-Läufer abgeglichen (jede Prüfung hat einen Läufer) | Agent | | | |
| Budgets/Limits aller Dienste gelesen (bei Tarif- oder Dienstewechsel) → `docs/Budget-und-Dienste.md` | Agent | | | |

Reihenfolge vor jeder Mensch-Aufgabe: Connector → Claude in Chrome (lesen) → erst dann du.
**Setup-Block für dich** (gebündelt, nummeriert, je Punkt A-Nummer aus `docs/Mensch-Aufgaben.md` · Startpunkt · was tun · „Das solltest du sehen"):

## 1c Abhängigkeiten (Grundlage der Wellen) (Pflicht)
| # | Tätigkeit | muss vorher fertig sein | Art der Abhängigkeit | kann parallel laufen zu |
|---|---|---|---|---|
Art: Ergebnis · Nahtstelle · Datei-Konflikt · Voraussetzung durch dich (siehe `docs/Glossar.md` §6)

**Kritischer Pfad:** <A → B → C>, <x> h — bestimmt die Mindestdauer.
**Könnte früher laufen, wenn …:** <Tätigkeit — Bedingung>
**Testwerkzeug vor Funktion:** <Prüfmittel-Paket> vor <Paket, das es misst>

## 1d Recherche (Pflicht)
| Thema | Auslöser (Projektstart / Epic-Start / Neuland / Befundklasse zum 3. Mal) | Blickwinkel A · B · C | Auftragsdateien | Budget | Synthese bis |
|---|---|---|---|---|---|
Quellen des Menschen (Mails, Newsletter, Links), vorab gesammelt und in die Aufträge gelegt: <…>

## 2 Team und Reihenfolge (Baseline — eingefroren bei Start Mx) (Pflicht)
| Welle | Paket (Klartext) | Agent (Rolle) | Modell | Läuft | hängt ab von | Erwartetes Ergebnis | geplante Dauer |
|---|---|---|---|---|---|---|---|

**Parallel: höchstens <n> von maximal <MAX_PARALLEL_BUILDERS> Buildern.**
Warum sequenziell, wo sequenziell: <Begründung>. Was bei anderem Schnitt parallel laufen könnte: <…>.
Nutzungslimits: Wellen so geschnitten, dass kein langer Lauf über eine Limitgrenze reicht; bei Limit geplanter Wiedereinstieg statt Abbruch.

## 2a Parallelität auf einen Blick (Pflicht)
| Welle / Zeitfenster | Builder gleichzeitig | welche | Testagenten parallel | Dauer |
|---|---|---|---|---|
**Spitze:** <n> von maximal <MAX_PARALLEL_BUILDERS> · **Durchschnitt:** <x>

## 2b Aktueller Plan (darf sich ändern — jede Änderung unten in 8a) (Pflicht)
Zu Beginn identisch mit der Baseline. Status je Paket: offen · in Arbeit · ✓ fertig.

## 2c Beschleunigungsmöglichkeiten (Pflicht)
| Option | spart | kostet / Risiko | entscheidet |
|---|---|---|---|
| | | | Product Manager (eingeplant) / du (Entscheidungspaket §0) |

## 3 Prüfung am Ende (Checkpoint <CPx>) (Pflicht)
| Prüfung | Testagent | Stufe | M/H | Bestanden wenn |
|---|---|---|---|---|
Von <N> Testfällen prüft die Maschine <m>, du <h>: <welche, warum>.

**Gestufter Ablauf:** Probelauf (6–8 Zellen, prüft Testaufbau, Testdaten, Kontingent) → volle Matrix → Nachprüfung nur der gefallenen. Messänderung nie in derselben Runde wie Produktänderung. Lauftag-abhängige Testdaten geprüft (Feiertage/Wochenende) oder feste Testuhr; Feiertagsfenster ohne Prüfläufe: <…>.
**Regelprüfung (fester Planposten):** Vorprüfung + Quality-Audit am <Datum> — **vor** der letzten Prüfrunde. Bericht als Datei `docs/tests/<Mx>-Quality-Audit-<YYYY-MM-DD>.md`.

## 4 Deine Aufgaben (nur du) (Pflicht)
| A-Nr (`docs/Mensch-Aufgaben.md`) | Aufgabe | spätestens | Dauer | warum nur du (Geheimnis / Zahlung / Identität / Konto auf dich / H-Test) |
|---|---|---|---|---|

## 5 Budget (T11) (Pflicht)
| Topf | Einheit | Szenario | erwartet | Richtwert | Obergrenze | harter Abbruch |
|---|---|---|---|---|---|---|
| Bau (Modellkosten Agenten) | | | | | | |
| Recherche | Recherche-Lauf (2–3 Researcher + Synthese) | | | | | |
| Prüfbudget-Rahmen CP<x> (2–3 volle Läufe + Nachprüfungen, exakte Laufzahl) | Eval-Lauf | | | | | |
| Dienste / Infrastruktur (aus `docs/Budget-und-Dienste.md`) | Monat | | | Warnschwelle 75 % | | |
Schätzgrundlage: letzter gemessener Lauf (`docs/Kosten-Kompendium.md` Zeile …), nicht Annahme.

## 6 Entscheidungen, die ich selbst treffe (Pflicht)
- <offene Frage> → entscheide ich in Welle <n> nach <Kriterium>

## 7 Risiken und Schwachstellen (mindestens eine) (Pflicht)
| Risiko | Wahrscheinlichkeit | Wirkung | Gegenmaßnahme |
|---|---|---|---|

## 8a Planänderungen (bewusste Entscheidungen — Tagesordnungspunkt bei Abnahme Mx) (Pflicht)
| Datum | Was | Grund (schneller / Qualität / Risiko) | erwartete Wirkung | tatsächliche Wirkung (bei Abschluss) |
|---|---|---|---|---|

## 8 Abweichungsprotokoll (was passiert ist, ohne dass es geplant war) (Pflicht)
| Datum | Was hat sich geändert | Warum | Wirkung auf Umfang / Zeit / Kosten | entschieden von |
|---|---|---|---|---|

**Rückfragen an dich außerhalb Start/Abnahme (V1 — Ziel 0):**
| Nr | Datum Uhrzeit | Frage | Listenpunkt (Budget / Umfang / Einwegtür / Geheimnis-Zahlung-Identität / Bedingung gebrochen / > 25 %) | Begründung |
|---|---|---|---|---|

**Aktionen unter „Folgeaktionen mit Freigabe":**
| Datum Uhrzeit | Aktion | zitierte Zeile (F<n>) | Ergebnis (Lauf-Nr., Version live?) |
|---|---|---|---|
