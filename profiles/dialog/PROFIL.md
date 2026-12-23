# Profil `dialog` — zielgeführte Gespräche (v3.11)

## Wofür
Für Anwendungen, die mit einem Menschen ein **zielgeführtes Gespräch** führen: Das Gespräch hat ein
Ergebnis, das am Ende vorliegen muss, und einen Weg dorthin, den das System kennt — z. B. ein
Kundenservice-Assistent, der Termine bucht, ein Einrichtungs-Assistent, ein Interview, eine geführte
Prüfung. Ein offener Chat ohne Ziel und eine Pipeline ohne Gespräch brauchen dieses Profil nicht.

## Wann einschalten
- Beim Projektstart (`/scaffold`), wenn die Projektidee ein Gespräch mit einem Ziel enthält.
- Nachträglich, sobald das erste zielgeführte Gespräch gebaut werden soll (vor dem Dialog-Entwurf).
- Eingeschaltet ist es genau dann, wenn die `CLAUDE.md` des Projekts die Zeile `Profile: dialog`
  (oder `Profile: dialog, voice`) trägt — das ist die einzige Quelle.

## Was es ins Projekt bringt
| Datei im Profil | Ziel im Projekt | Inhalt |
|---|---|---|
| `rules/dialog.md` | `.claude/rules/dialog.md` | D1–D14: Zustand / Politik / Sprache, Systemtatsache je Schritt, Lücke melden … (v1.1, verbindlich) |
| `rules/mehrkanal.md` | `.claude/rules/mehrkanal.md` | MK1–MK4: ein Kern für mehrere Kanäle, Ausgabeform je Kanal, Schnappschuss inkl. geteilter Daten vor jeder Bereitstellung (v0.1, wirkt nur bei ≥ 2 Kanälen) |
| `rules/dialog-bewertung.md` | `.claude/rules/dialog-bewertung.md` | DB1–DB2: zwei getrennte Urteile je Gespräch, Vergleich zweier Ansätze (v0.1, DB2 in Erprobung) |
| `templates/Dialog-Entwurf-Template.md` | `docs/templates/Dialog-Entwurf-Template.md` | Pflicht-Entwurf vor dem Bau eines Gesprächs (inkl. Werkzeug-Eingänge, B31) |
| `templates/Verhaltens-Eval-Template.md` | `docs/templates/Verhaltens-Eval-Template.md` | Verhaltens-Prüfung des Gesprächs, pass^k, Szenarien im selben Paket anpassen (K-T5) |

Die Pfade **innerhalb** der Profil-Dateien bezeichnen den Ort im Projekt (Spalte „Ziel"), nicht im Kit.

## Was sich im Kern dadurch einschaltet
- `.claude/agents/quality-auditor.md`: Kategorie 7 „Dialogführung" (D1–D14, MK1–MK4) — ein Verstoß blockiert.
- `.claude/rules/testen.md` T7: Zeile „Verhaltens-Adhärenz des KI-Dialogs" (Verhaltens-Eval vor der Wellen-Prüfung).
- `/design`: Baustein „Dialog-Entwurf"; `/orchestrate`: Verhaltens-Eval bei Wellen, die Prompt oder Werkzeuge berühren.

## Abhängigkeiten
Keine. Wird vom Profil `voice` vorausgesetzt.

## Prüfsatz
Ein Projekt mit `Profile: dialog` hat alle fünf Dateien an ihrem Zielort, byte-gleich mit dem Profil
(`diff` je Datei) — ein Projekt ohne die Zeile hat keine davon. Vor dem Bau jedes Gesprächs liegt ein
ausgefüllter Dialog-Entwurf unter `docs/dialog/` vor.
