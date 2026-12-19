# Befundliste — PROJ-<n> <Klartext-Name> (Sicht auf den Bug-Tracker, T8)

> **Vorlage** nach `.claude/rules/testen.md` **T8** (Befunde und Nachweis). Ablage:
> `docs/tests/PROJ-<n>-befunde.md`, zu Wellenbeginn **leer** anlegen.
> **Diese Datei ist nur eine abgeleitete Sicht** (v3.9, B21): Sie zeigt die Einträge aus
> `docs/Bug-Tracker.md` (Vorlage `Bug-Tracker-Template.md`), deren Spalte „Feature" PROJ-<n> nennt.
> Status, Ursache, Fix und Nachtest werden **nur im Bug-Tracker** gepflegt; diese Sicht wird daraus
> erzeugt oder im selben Commit nachgezogen — nie getrennt bearbeitet (D10). Nummern vergibt nur der
> Bug-Tracker (nie ein zweiter Nummernkreis).
> **Kein Fix ohne Eintrag. Keine Abnahme Mx mit offenen Einträgen** — außer der Mensch verschiebt einen
> ausdrücklich (Vermerk mit Datum).
> **Sprache:** Klartext (K1) — der Mensch muss jede Zeile ohne Rückfrage verstehen.

**Worum es hier geht**
- PROJ-<n> — <Klartext-Name> — nichts
- BUG-<xx> — Befund-Nummer aus dem Bug-Tracker — nichts (du meldest nur Abweichungen)
- TC-<n>-<lfd> — Testfall, bei dem der Befund auffiel — nichts

## Kopf
- **Feature:** PROJ-<n> — <Klartext-Name>
- **Testfälle:** `docs/tests/PROJ-<n>-<feature>.md`
- **Stand:** <Datum> · offen: <n> · behoben: <n> · verschoben: <n> · erzeugt aus `docs/Bug-Tracker.md` Stand <Commit>

## Befunde
(leer — je Befund ein Block nach dem Muster unten, Inhalt wie im Bug-Tracker)

### BUG-<xx> — <Kurztitel in Klartext>
- **Testfall:** TC-<n>-<lfd> (bei dem er auffiel) · **Stufe:** Stufe A (Maschine) | Stufe A (Mensch) | Stufe B | Verhaltens-Eval | Explorationsrunde · **Schwere:** hoch | mittel | niedrig · **Gefunden von:** <Rolle, Datum>
- **Soll:** <was hätte passieren müssen — Alltagssprache>
- **Ist:** <was tatsächlich passiert ist>
- **Ursache:** <X>. Diese Änderung entfernt X durch <Y>. *(Pflicht vor dem Fix; ohne benennbares X weiter suchen.)*
- **Fix:** <Datei(en)> · Commit <hash>
- **Automatischer Test (Einmal-Regel T7):** <Datei::Testname oder Eval-Kriterium> — ohne ihn gilt der Fix als unfertig
- **Nachtest:** offen | bestanden (<Datum>) | gefallen
- **Status:** OFFEN · IN FIX · BEHOBEN (<Datum>) · VERSCHOBEN (<Datum>, vom Menschen freigegeben)

## Übersicht (für die Abnahme Mx und die Wellen-Prüfung)

| ID | Kurztitel | Testfall | Status | Automatischer Test |
|---|---|---|---|---|
| BUG-<xx> | <…> | TC-<n>-<lfd> | BEHOBEN (<Datum>) | <Datei> |

## Neue Anforderungen aus dieser Runde (keine Fehler — T6)

| Beobachtung | Neue Anforderung | Paket | Testfälle |
|---|---|---|---|
| <…> | REQ-<…> | PROJ-<n>/PKT-<m> | TC-<n>-<lfd> |

---
**Abnahmeregel:** Die Abnahme Mx ist gesperrt, solange ein Eintrag „OFFEN" oder „IN FIX" ist. Geprüft wird
dabei der **Bug-Tracker**, nicht diese Sicht — weicht die Sicht ab, ist das selbst ein Befund (D14).
