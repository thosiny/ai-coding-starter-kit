# Meilensteine — <Projektname> (v<x.y> — <Datum>)

> **Vorlage** für `docs/Meilensteine.md` (v3.9, B29). **Einzige Quelle für Meilensteine** — Status steht nur
> in `features/INDEX.md`, der Fortschritt in `docs/Bauplan.html` (Vorlage `Bauplan-Template.html`).
> Zeitangaben sind hergeleitete Schätzungen in Arbeitstagen (Herleitung unten), keine Zusagen.
> **Je Meilenstein genau zwei Entscheidungen des Menschen:** **Start Mx** (Freigabe des Arbeitsplans) und
> **Abnahme Mx** (Ende des Meilensteins, optional „mit Go/Stopp-Messung"). Abschluss der Projektphase:
> **Phasen-Gate** (z. B. POC-Gate). Freigabe und Abnahme einzelner Wellen sind **Wellen-Prüfungen** und macht
> der Product Manager selbst.

**Worum es hier geht**
| Kürzel | Klartext | Was du damit tust |
|---|---|---|
| M0 … M<n> | Meilensteine, in dieser Reihenfolge | je Meilenstein Start Mx und Abnahme Mx entscheiden |
| CP0 … CP<n> | Checkpoint: der Stand, den die Testagenten am Ende des Meilensteins prüfen | nichts — du bekommst den Bericht |
| Start Mx / Abnahme Mx | Freigabe des Arbeitsplans / Entscheidung am Ende des Meilensteins | entscheiden |
| <Phasen-Gate> | Abschluss der Projektphase: alle Abnahmen erfolgreich **und** Phasen-Kriterien erfüllt | entscheiden: weiter in die nächste Phase? |
| A1 … | Mensch-Aufgaben aus `docs/Mensch-Aufgaben.md` | erledigen |

Alle weiteren Kürzel: `docs/Kuerzel-Legende.md`. Begriffe: `docs/Glossar.md`.

## Prinzipien der Reihenfolge
1. **Risiko zuerst:** Was das Vorhaben kippen kann (Datenstandort, Latenz, Kosten, Verfügbarkeit eines
   Dienstes), wird zuerst geprüft.
2. **Testwerkzeug vor Funktion:** Prüfmittel (Simulatoren, Eval-Läufer, Messskripte) werden **vor** dem
   Meilenstein gebaut und abgenommen, der sie braucht — ein Checkpoint ohne fertigen Prüfer ist kein
   Checkpoint.
3. **Vorlaufzeiten früh anstoßen:** Anträge, Konten, Freischaltungen, externe Prüfer in M0 starten, auch wenn
   sie erst später gebraucht werden.
4. **Feiertags- und Ruhefenster** markieren (keine Prüfläufe, deren Testdaten vom Lauftag abhängen).

## Übersicht
| Meilenstein | Ziel | Prüft Annahme | Dauer (Schätzung) | Hängt ab von | Checkpoint | Entscheidung am Ende |
|---|---|---|---|---|---|---|
| **M0** <Name> | | | | – | CP0 | Abnahme M0 (mit Go/Stopp-Messung?) |
| **M1** <Name> | | | | M0 | CP1 | Abnahme M1 |
| **M<n>** <Name> | | | | | CP<n> | Abnahme M<n>, danach **<Phasen-Gate>** |

**Zuordnung Entscheidung → Features → Anforderungen:**
| Entscheidung | Meilenstein | Features | Anforderungen |
|---|---|---|---|

**Herleitung der Dauer:**
| Meilenstein | Bauzeit der Agenten | Testlauf | Schätzung |
|---|---|---|---|

Annahmen: _(…)_. **Nicht enthalten — externe Wartezeiten:** _(…)_.

---

## M<x> — <Name>

**Ziel:** _(ein Satz, prüfbar)_

**Annahmen, die dieser Meilenstein prüft:** _(A… mit Klartext)_

**Abhängigkeiten:** _(Meilensteine, Mensch-Aufgaben, externe Freigaben, anderer Strang)_

**Bauen (Agenten):**
- _(Features/Pakete; Testwerkzeuge, die hier für spätere Meilensteine entstehen)_

**Aufgaben des Menschen (mit Vorlauf):** _(nur Verweise auf `docs/Mensch-Aufgaben.md`: A…, A…)_

**Checkpoint CP<x> — was die Testagenten prüfen:**
| Prüfung | Testagent | Stufe | Bestanden wenn |
|---|---|---|---|
| _(…)_ | _(…)_ | Stufe B / Messung / Audit / Mensch (H) | _(Kriterium mit Zahl)_ |
| Regelprüfung | quality-auditor | Audit | **vor** der letzten Prüfrunde eingeplant, nicht danach |

**Prüfbudget CP<x>:** _(Rahmen in USD inkl. Probelauf und Nachprüfungen — Teil von Start Mx, siehe
Entscheidungsvorlage §3)_

**Muss vorher erledigt sein (Status „Approved"):** _(PROJ-… <Name> · PROJ-… <Name>)_ — ohne diese Liste ist
die Abnahme nicht prüfbar (v3.9, B29).

**Abnahme M<x> — Gate-Frage:** _(die eine Frage, die du entscheidest; bei Go/Stopp-Messung: Go / Go mit
Auflagen / No-Go und der No-Go-Pfad)_

**Entscheidungen (Protokoll):** _(Start M<x> freigegeben am <Datum, Uhrzeit> (<Wortlaut>) · Abnahme M<x> …)_
