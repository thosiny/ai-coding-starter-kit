# Bug-Tracker — <Projektname> (einzige Nummernvergabe, T8)

> **Vorlage** für `docs/Bug-Tracker.md` (v3.9, B21). Der zentrale Bug-Tracker ist die **einzige Wahrheit**
> über alle Befunde eines Projekts — über alle Features, Stränge und Sitzungen hinweg. Status, Ursache,
> Fix und Nachtest stehen **nur hier**. Eine Befundliste je Feature (`docs/tests/PROJ-<n>-befunde.md`,
> Vorlage `Befundliste-Template.md`) ist nur noch eine **abgeleitete Sicht** auf diese Datei und wird
> nie von Hand parallel gepflegt (D10: nie zwei Wahrheitsquellen).
> *Beleg (aus einem realen Projekt):* Ein Strang führte alle Befunde zentral, der andere Listen je
> Feature — dort fehlten bei der Regelprüfung zwei Listen ganz. Die alte Vorlage verlangte „eine Wahrheit,
> zwei Sichten" von Hand; das hat nicht gehalten.

**Worum es hier geht**
- BUG-<xx> — Befund-Nummer, vergeben nur hier — nichts (du meldest nur Abweichungen, T8)
- TC-<n>-<lfd> — Testfall, bei dem der Befund auffiel — nichts
- PROJ-<n> — Feature, zu dem der Befund gehört — nichts

## So wird diese Datei gepflegt

1. **Nummer vergeben:** vor jeder Vergabe `git pull`; dann die Zeile „Nächste freie Nummer" unten
   hochzählen und im **selben Commit** den Eintrag anlegen. Zwei Sitzungen, die dieselbe Nummer vergeben,
   sind sonst unvermeidlich.
2. **Parallele Agenten** (mehrere Builder oder Tester gleichzeitig, zwei Stränge auf einem Repo) bekommen
   vom Product Manager zu Wellenbeginn einen **festen Nummernbereich** (z. B. Builder A: BUG-120…129,
   Builder B: BUG-130…139) und tragen ihn im Auftrag (v3.9, B4c). Unbenutzte Nummern bleiben als
   „nicht vergeben" stehen — eine Lücke mit Vermerk ist besser als eine doppelte Nummer.
   *Gilt nur für BUG- und TC-Nummern.* Vertrags-, Migrations- und Konfig-Versionen vergibt erst der
   Integrator; Builder arbeiten dort mit Platzhalter (K-T1).
3. **Ursache-Zeile vor dem Fix:** „Ursache: X. Diese Änderung entfernt X durch Y." Wer X nicht benennen
   kann, sucht weiter (`general.md`, Root-Cause-Disziplin). Stammt die Ursache von einem Sub-Agenten, prüft
   der Product Manager sie an den Primärdaten (Datenbank, Protokoll, Lauf), bevor gemergt wird, und
   vermerkt „belegt (PM, <Prüfweg>)" (v3.9, F2).
4. **Einmal-Regel (T7):** Kein Fix ohne automatischen Test, der den Befund künftig fängt.
5. **Status-Abgleich:** Steht ein Testfall auf „gefallen → BUG-xx", muss es BUG-xx hier geben — und
   umgekehrt. Das Prüfskript vor jeder Regelprüfung gleicht beides ab (B3).

**Vorher die Gabelung (T6):** Ist es ein **Fehler** (gebaut, funktioniert aber nicht wie vereinbart) →
hierher. Ist es eine **neue Anforderung** (funktioniert wie vereinbart, aber so wollen wir es nicht mehr)
→ nicht hierher, sondern als neue `REQ-` in `docs/requirements.md`, daraus ein Paket, daraus Testfälle.

## Befunde

| BUG | Feature | Testfall | Schwere | Soll | Ist | Ursache-Zeile | Fix (Commit) | Automatischer Test | Nachtest | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| BUG-01 | PROJ-<n> | TC-<n>-<lfd> | hoch / mittel / niedrig | <was hätte passieren müssen — Alltagssprache> | <was tatsächlich passiert ist> | Ursache: <X>. Diese Änderung entfernt X durch <Y>. | <hash> | <Datei::Testname oder Eval-Kriterium> | offen / bestanden (<Datum>) / gefallen | OFFEN · IN FIX · BEHOBEN (<Datum>) · VERSCHOBEN (<Datum>, vom Menschen freigegeben) |

**Status-Regeln:**
- Die Abnahme eines Meilensteins (Abnahme Mx) ist gesperrt, solange ein Befund der abzunehmenden Features
  „OFFEN" oder „IN FIX" ist — außer der Mensch verschiebt ihn ausdrücklich (Vermerk mit Datum und Wortlaut).
- Ein Befund, der nach dem Schließen wieder auftritt, wird **wieder geöffnet** (nicht neu nummeriert);
  der Verlauf steht in der Ursache-Zeile.

**Nächste freie Nummer:** BUG-02 — vor jeder Vergabe `git pull`.
**Vergebene Nummernbereiche (laufende Welle):** <Agent/Strang: BUG-…–… · Datum> — oder „keine".
