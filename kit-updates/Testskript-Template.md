# Testskript-Template — ERSETZT (25.07.2026)

> **Diese Vorlage wird nicht mehr verwendet.**
> Nachfolger: **`docs/templates/Testfaelle-Template.md`**.

**Was sich geändert hat und warum (Entscheidung des Menschen, 25.07.2026):**
Statt eines eigenen Testskript-Dokuments **je Bauvorhaben** gibt es jetzt **ein Testfall-Dokument
je Feature** (`docs/tests/PROJ-<n>-<feature>.md`) mit **nummerierten Testfällen** (`TC-<n>-<lfd>`).
Jeder Testfall trägt seinen Bezug zur User Story und zu den Anforderungen und wird abgearbeitet,
bis er geschlossen ist.

Die Frage „ist jede Anforderung umgesetzt und getestet?" wird nicht mehr durch ein gepflegtes
Zusatzdokument beantwortet, sondern als **Abdeckungs-Report auf Zuruf** aus den vorhandenen
Quellen erzeugt (Anforderungen → Story → Testfall → Ergebnis). Voraussetzung dafür ist die
Nummernkette aus Testregel **T1** (`.claude/rules/testen.md`).

Diese Datei bleibt nur als Wegweiser stehen, damit ältere Verweise nicht ins Leere laufen.
