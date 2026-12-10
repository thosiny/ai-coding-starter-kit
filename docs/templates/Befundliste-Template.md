# Befundliste — <PROJ-x / Welle> (Regel T4)

> **Zweck:** Eine Arbeitsfläche je Bauvorhaben, auf der jeder gefundene Fehler von der
> Entdeckung bis zum bestandenen Nachtest verfolgt wird. Verhindert, dass Fehler in
> Chat-Verläufen versickern oder zweimal auftauchen.
> **Wer führt sie:** der Orchestrator. **Ablage:** `docs/tests/<PROJ>-befunde.md`.
> **Nummern:** kommen aus `docs/Bug-Tracker.md` — hier wird nie neu nummeriert.
> **Sprache:** Klartext (K1) — der Mensch muss jede Zeile ohne Rückfrage verstehen.

## Kopf
- **Bauvorhaben:** PROJ-<x> — <Klartext-Name>
- **Testplan:** `docs/tests/<PROJ>-<feature>.md`
- **Stand:** <Datum> · offen: <n> · behoben: <n> · verschoben: <n>

## Befunde

> **Vorher die Gabelung (T6):** Ist es ein **Fehler** (gebaut, funktioniert aber nicht wie
> vereinbart) → hierher als `BUG-xx`. Ist es eine **neue Anforderung** (funktioniert wie
> vereinbart, aber so wollen wir es nicht mehr) → **nicht hierher**, sondern als neue `REQ-` in
> `docs/requirements.md`, daraus eine Story, daraus Testfälle. Nichts bleibt ohne Nummer.

### BUG-<xx> — <Kurztitel in Klartext>
- **Gefunden bei:** TC-<n>-<lfd> / AC<..> · Stufe <A (Mensch) | A (Maschine) | B | Verhaltens-Eval | Explorationsrunde>
- **Soll:** <was hätte passieren müssen — Alltagssprache>
- **Ist:** <was tatsächlich passiert ist>
- **Ursache:** <X>. **Diese Änderung entfernt X durch** <Y>.
- **Fix:** <Datei(en)> · Commit <hash/kurzbeschreibung>
- **Automatischer Test (Einmal-Regel T3):** <Testdatei oder Eval-Kriterium, das den Fehler künftig fängt>
- **Nachtest:** <Datum> — bestanden / gefallen
- **Status:** OFFEN · IN FIX · BEHOBEN (<Datum>) · VERSCHOBEN (<Datum>, vom Menschen freigegeben)

### BUG-<yy> — <…>
<…>

## Übersicht (für das Tor-2-Briefing)

| ID | Kurztitel | Gefunden bei | Status | Automatischer Test |
|---|---|---|---|---|
| BUG-<xx> | <…> | TC-<n>-<lfd> | BEHOBEN (<Datum>) | <Datei> |

## Neue Anforderungen aus dieser Runde (keine Fehler — T6)

| Beobachtung | Neue Anforderung | Story | Testfälle |
|---|---|---|---|
| <…> | REQ-<…> | PROJ-<n>/PKT-<m> | TC-<n>-<lfd> |

---
**Abnahmeregel:** Tor 2 ist gesperrt, solange ein Eintrag „OFFEN" oder „IN FIX" ist.
Ein Verschieben ist nur mit ausdrücklicher Freigabe des Menschen zulässig und wird hier
mit Datum vermerkt.
**Rückführung:** Jeder Eintrag wird im selben Arbeitsschritt in `docs/Bug-Tracker.md`
auf denselben Status gesetzt — eine Wahrheit, zwei Sichten.
