# Arbeitsplan <Mx> — <Name des Meilensteins>

**Stand:** <Datum> · **Status:** Entwurf | freigegeben am <Datum> (Gate 1) · **Verantwortlich:** Product Manager
**Fortschritt:** <x> % (<abgeschlossene Plan-Stunden> von <Plan-Stunden gesamt>) · zuletzt aktualisiert <Datum, Uhrzeit> · **Startbereitschaft:** bereit | bereit außer <…>

Worum es hier geht:
- <KÜRZEL> — <Klartext> — <was du damit tust>

## 1 Ziel und Umfang
- **Ziel:** <ein Satz>
- **Features und Pakete:** <PROJ-n (Klartext): PKT-1, PKT-2 …>
- **Anforderungen:** <REQ-…>
- **Abschluss durch:** <Gate aus Meilensteine.md> — **muss erledigt sein:** <Features>
- **Nicht im Umfang:** <was bewusst fehlt, warum>

## 1a Team-Aufstellung — wer arbeitet in dieser Phase
| Agent (Rolle) | Modell | Aufgabe in dieser Phase | Pakete | geplante Stunden | aktiv in Welle | warum dieses Modell |
|---|---|---|---|---|---|---|
| Product Manager | <…> | plant, steuert, berichtet | – | – | alle | – |
Summe Bau-Stunden: <…> · gleichzeitig höchstens <n> Builder.

## 1b Welle 0 — Vorbereitung (Tool-Setup)
| Punkt | Art (Agent / nur du / Einwegtür) | wer | spätestens | Status |
|---|---|---|---|---|

**Setup-Block für dich** (gebündelt, nummeriert, je Punkt: Startpunkt · was tun · „Das solltest du sehen"):

## 1c Abhängigkeiten (Grundlage der Wellen)
| # | Tätigkeit | muss vorher fertig sein | Art der Abhängigkeit | kann parallel laufen zu |
|---|---|---|---|---|
Art: Ergebnis · Nahtstelle · Datei-Konflikt · Voraussetzung durch dich (siehe `docs/Glossar.md` §6)

**Kritischer Pfad:** <A → B → C>, <x> h — bestimmt die Mindestdauer.
**Könnte früher laufen, wenn …:** <Tätigkeit — Bedingung>

## 2 Team und Reihenfolge (Baseline — eingefroren bei Freigabe)
| Welle | Paket (Klartext) | Agent (Rolle) | Modell | Läuft | hängt ab von | Erwartetes Ergebnis | geplante Dauer |
|---|---|---|---|---|---|---|---|

**Parallel: höchstens <n> von maximal <MAX_PARALLEL_BUILDERS> Buildern.**
Warum sequenziell, wo sequenziell: <Begründung>. Was bei anderem Schnitt parallel laufen könnte: <…>.

## 2b Aktueller Plan (darf sich ändern — jede Änderung unten in 8a)
Zu Beginn identisch mit der Baseline. Status je Paket: offen · in Arbeit · ✓ fertig.

## 2a Parallelität auf einen Blick
| Welle / Zeitfenster | Builder gleichzeitig | welche | Testagenten parallel | Dauer |
|---|---|---|---|---|
**Spitze:** <n> von maximal <MAX_PARALLEL_BUILDERS> · **Durchschnitt:** <x>

## 2c Beschleunigungsmöglichkeiten
| Option | spart | kostet / Risiko | entscheidet |
|---|---|---|---|
| | | | Product Manager (eingeplant) / du (Gate 1) |

## 3 Prüfung am Ende (Checkpoint <CPx>)
| Prüfung | Testagent | Stufe | M/H | Bestanden wenn |
|---|---|---|---|---|
Von <N> Testfällen prüft die Maschine <m>, du <h>: <welche, warum>.

## 4 Deine Aufgaben (nur du)
| Aufgabe | spätestens | Dauer | warum nur du |
|---|---|---|---|

## 5 Budget (T11)
| Einheit | Szenario | erwartet | Richtwert | Obergrenze | harter Abbruch |
|---|---|---|---|---|---|

## 6 Entscheidungen, die ich selbst treffe
- <offene Frage> → entscheide ich in Welle <n> nach <Kriterium>

## 7 Risiken und Schwachstellen (mindestens eine)
| Risiko | Wahrscheinlichkeit | Wirkung | Gegenmaßnahme |
|---|---|---|---|

## 8a Planänderungen (bewusste Entscheidungen — Tagesordnungspunkt im Gate-Review)
| Datum | Was | Grund (schneller / Qualität / Risiko) | erwartete Wirkung | tatsächliche Wirkung (bei Abschluss) |
|---|---|---|---|---|

## 8 Abweichungsprotokoll (was passiert ist, ohne dass es geplant war)
| Datum | Was hat sich geändert | Warum | Wirkung auf Umfang / Zeit / Kosten | entschieden von |
|---|---|---|---|---|
