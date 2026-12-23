# Kit-Update-Vorschläge — 23.12.2026 (Testsitzung mit dem Menschen)

**Worum es hier geht**
- Kit — das AI-Coding-Starter-Kit mit deinem Vorgehen für alle Projekte — Änderungen freigeben
- T1–T12 — die vorhandenen Testregeln (`.claude/rules/testen.md`) — nichts
- T13 — vorgeschlagene neue Testregel — freigeben oder ändern
- `/test` — der Test-Skill, Einstieg für jedes Testthema — nichts

**Grundlage:** Voice-Projekt, Testplanung vom 23.12.2026; Kit-Regeln T1–T12 und Testfall-Vorlage · **Kein voller Ernte-Lauf**, nur dieses Thema
**Kit-Stand vorher:** v3.10 (19.12.2026) · **vorgeschlagen:** v3.11

## Kurzfassung
Das meiste ist schon geregelt: Anforderungsbezug (T1), Soll-Ergebnis je Testfall (Testfall-Vorlage), Testumgebung (T3),
Bugs mit Soll und Ist (T8), kein Fehler zweimal (T7). Trotzdem wurde im Voice-Projekt ohne Soll und mit nicht freigegebenen
Anforderungen geplant. Eine weitere Textregel allein hilft deshalb nicht. Der Kern des Vorschlags ist eine **Sperre per Skript**.

## Warum die vorhandenen Regeln nicht gegriffen haben
| Ursache | Beleg |
|---|---|
| Das Voice-Projekt arbeitet mit einem älteren Kit-Stand. Testfall-Vorlage, Prüfskript und Zeile `Profile:` fehlen dort | Dateivergleich 23.12.2026: Regeln v2.9 statt v3.0, kein Ordner `scripts/`, 3 statt 13 Vorlagen |
| Der Product Manager hat die Testplanung im Chat gemacht, ohne den Skill `/test` zu laden | Chat 23.12.2026, 14:31–16:35 |
| Keine Regel verlangt eine Prüfung, **bevor** der Mensch testet. Die Sperren in T1–T12 greifen bei Start und Abnahme eines Meilensteins | `testen.md`, Abschnitt Durchsetzung |

## Vorschläge
| Nr | Was | Art | Wer | Projekte mit Beleg | Schicht | Ziel im Kit | Empfehlung | Warum |
|---|---|---|---|---|---|---|---|---|
| 1 | **T13 — Kein Test durch den Menschen ohne Soll.** Vor jeder Testsitzung gilt: Anforderungen freigegeben, je Testfall Gegeben/Wenn/Dann (Soll) und „Darf nicht“, Vorabprüfung durch die Maschine bestanden. Während der Sitzung nur Fälle aus dem Plan | neu | Mensch, 23.12.2026 16:35 | 2 | Kern | `.claude/rules/testen.md` | übernehmen | schließt die Lücke zwischen Start und Abnahme |
| 2 | **Sperre als Skript:** prüft den Testplan einer Sitzung auf Punkt 1 und meldet „nicht bereit“ mit Grund. Ohne bestandenen Lauf keine Übergabe an den Menschen | neu | Lehre Agent, setzt Nr. 1 durch | 2 | Kern | `scripts/kit-checks/testsitzung_bereit.py` mit Tests | übernehmen | eine Regel, die man vergessen kann, wurde vergessen |
| 3 | **Learning ist Pflicht:** Jeder nicht bestandene Testfall bekommt Ist, Learning und den Ort im Repo, in den es einfließt. Der Fall wird erst geschlossen, wenn die Änderung dort steht und der Nachtest bestanden ist | neu | Mensch, 23.12.2026 16:35 | 1 | Kern | `testen.md` T8, `Testfaelle-Template.md` | übernehmen | macht aus einem Fehler eine dauerhafte Verbesserung |
| 4 | **`/test` ist der einzige Weg zu einem Test.** Neue Zeile „Testsitzung mit dem Menschen“ im Skill; der PM-Skill verweist dorthin und plant Tests nie frei im Chat | Änderung | Mensch, 23.12.2026 16:36 | 1 | Kern | `skills/test`, `skills/product-manager` | übernehmen | damit wird das Vorgehen zur Regel statt zur Erinnerung |
| 5 | **Kit-Stand bei Sitzungsstart prüfen:** Der Skill `/handover` vergleicht Projekt und Kit und meldet Abweichungen | neu | Lehre Agent | 1 | Kern | `skills/handover`, Skript in `scripts/kit-checks/` | übernehmen | ohne das läuft das nächste Projekt wieder mit alten Regeln |
| 6 | **Zwei getrennte Urteile bei Gesprächen:** Ergebnis (bestanden oder nicht) und Natürlichkeit (Note 1–5). Die Natürlichkeit ist Grundbedingung und wird nicht mit gelösten Fällen verrechnet | neu | Mensch, 23.12.2026 14:45 | 1 | Profil `dialog` | `profiles/dialog/rules/` | übernehmen | gilt nur für Anwendungen, die Gespräche führen |
| 7 | **Vergleich zweier Ansätze:** gleicher Testkatalog mit Schwierigkeitsgrad, beide verbessern bis zum Plateau, dann Entscheidung mit eingefrorenen Ständen und neuen Formulierungen | neu | Mensch, 23.12.2026 14:42 | 1 | Profil `dialog` | `profiles/dialog/rules/` | anpassen | erst als „in Erprobung“ aufnehmen, das Verfahren ist noch nicht einmal durchlaufen |
| 8 | **Kit v3.11 ins Voice-Projekt übertragen,** mit Zeile `Profile: dialog, voice`, allen Vorlagen und Prüfskripten. Projekteigene Anpassungen bleiben erhalten und werden vorher aufgelistet | Übertragung | Lehre Agent | 1 | Projekt | Voice-Projekt | übernehmen | sonst wirkt die neue Regel dort nicht |

## Nicht neu, daher kein Vorschlag
| Punkt aus der heutigen Diskussion | Steht schon in |
|---|---|
| Jeder Testfall braucht eine Anforderung | T1 |
| Erwartetes Ergebnis je Testfall | `Testfaelle-Template.md`, „Dann (Soll)“ |
| Fehlende Anforderungen vor der Arbeit klären | T5 (vor dem Bau), T6 (Rückleitung) |
| Feste Bezugszeit und sauberer Ausgangszustand | T3 |
| Soll und Ist, Ursache, automatischer Test zu jedem Fund | T7, T8 |

## Eigene Schwachstellen dieses Vorschlags
- Das Skript prüft, ob ein Soll **vorhanden** ist, nicht ob es **richtig** ist. Das kann nur der Mensch bei der Freigabe.
- Nr. 3 bis 8 stützen sich bisher auf ein Projekt. Nr. 3, 4 gehen trotzdem in den Kern, weil sie Entscheidungen des Menschen sind; Nr. 5 korrigiert eine Lücke des Kits selbst.

## Folgen
- Laufende Projekte merken nichts, bis der neue Stand übertragen ist (Nr. 8).

**Freigabe:** alle acht, Thorsten 23.12.2026 19:05. Eingebaut mit v3.11; Nr. 7 mit Vermerk „in Erprobung“.
