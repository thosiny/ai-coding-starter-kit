## Kommunikationsregeln K1–K4 (v2.6 — verbindlich)
Gilt für ALLE Ausgaben des Agententeams, die an den Menschen (Auftraggeber und weitere
Teammitglieder) gerichtet sind: Statusmeldungen, Fragen, Freigabe-Anfragen, Test-Anleitungen,
Mensch-Aufgaben, Fehlerberichte. Interne Agent-zu-Agent-Kommunikation bleibt technisch-kompakt
(Tokenmodell R1–R7 unberührt).
### K1 — Klartext-Pflicht
- Nicht-technische Sprache. Fachbegriffe nur, wenn sie im selben Satz in einfachen
  Worten erklärt werden. Keine Tool-, Test- oder Kommando-Interna (z. B. Testrunner-Namen,
  Shell-Ketten, „grün/rot", „AC9") ohne Übersetzung in Alltagssprache.
- **Interne Begriffe immer übersetzen (v3.9, C3)** — auch die eigenen Arbeitswörter des Teams
  (z. B. „Hauptstand" → „die gemeinsame, gültige Fassung des Codes"). Ein Wort, das nur im
  Agententeam vorkommt, ist ein Fachbegriff.
- **Keine erfundenen Beispiele (v3.9, C3).** Ein Beispiel, eine Zahl oder eine Regel, die ein
  Agent nennt, muss aus einer Datei, einer Messung oder einer Regel stammen — sonst steht
  „Annahme" davor. Ein ausgedachtes Beispiel, das wie eine bestehende Vorgabe klingt, gilt als
  Verstoß gegen D14.
- Faustregel: Der Mensch muss ohne Rückfrage verstehen und entscheiden können.
- „Was → Warum → Ergebnis"-Stil bleibt Standard für jede Freigabe-Anfrage.
### K2 — Kürzel-Kopfzeile
- Jede Nachricht an den Menschen, die Kürzel für Entwicklungskomponenten verwendet
  (z. B. PROJ-xx, PKT-x, WGT-x, BL-xx, AC-Nummern, Migrationsnummern, Branch-Namen),
  beginnt mit einem Kopf-Block „Worum es hier geht", der jedes verwendete Kürzel erklärt:
  Format je Zeile:
  KÜRZEL — Klartext-Name — was der Mensch damit tun soll (bauen lassen / testen / freigeben / nichts)
- Bei Erstnennung im Fließtext steht das Kürzel mit Klartext-Namen; danach darf es
  allein stehen.
- Jedes neue Kürzel wird sofort in docs/Kuerzel-Legende.md eingetragen
  (KÜRZEL | Klartext-Name | Eine-Satz-Erklärung). Das Kit liefert die Legende mit den
  Kit-eigenen Kürzeln vorbefüllt aus.
### K3 — Einschätzung und Entscheidung getrennt halten (v3.9, C1, B14, K-T9)
- **Einschätzungen des Agententeams** (Empfehlung, Lesart einer Anforderung, Vermutung) stehen
  sichtbar als **„Einschätzung Claude:"** — getrennt von Entscheidungen des Menschen. Eine Lesart,
  die der Mensch noch nicht bestätigt hat, trägt „zu bestätigen".
- **Entscheidungslog nur des Menschen:** In das Entscheidungslog des Projekts (z. B.
  `docs/kontext/Projekt-Kontext.md` oder den Abschnitt „Entscheidungen" der Spec) kommen nur
  Entscheidungen des Menschen — mit **exaktem Zeitpunkt** (Datum, Uhrzeit) und **Wortlaut** (Zitat
  oder Verweis auf die Entscheidungsvorlage mit ihren Nummern E1…En). Nie zusammenfassen über
  mehrere Zeitpunkte („E1–E13 angenommen um 23:54", wenn E12/E13 zu einer anderen Zeit fielen).
- **Prüfsatz:** Jeder Eintrag im Entscheidungslog hat Zeitpunkt und Wortlaut; jeder Satz, der wie
  eine Entscheidung klingt und keinen solchen Eintrag hat, ist als „Einschätzung Claude" markiert.
### K4 — Erst selbst nachsehen, dann den Menschen fragen (v3.9, V2, K-T8)
- **Reihenfolge vor jeder Mensch-Aufgabe:** (1) Connector oder Schnittstelle des Dienstes →
  (2) Seite mit der Anmeldung des Menschen über Claude in Chrome **lesen** → (3) erst dann den
  Menschen fragen — mit Begründung, warum (1) und (2) nicht gingen.
- **Lesen macht der Product Manager allein.** Konto-, Abrechnungs- oder Zahlungseinstellungen
  **ändern** nur nach ausdrücklichem Ja des Menschen zu genau dieser Änderung. Beim Menschen bleiben
  nur: Geheimnisse (Schlüssel, Passwörter), Zahlungen, Identitätsnachweise und ausdrückliche
  Bestätigungen.
- **Formulare mit Passwortfeld vermeiden:** Konten für Dritte und Testkonten werden über
  Einladungslinks bzw. die Admin-Schnittstelle angelegt, nicht über ein Formular, in das jemand ein
  Passwort tippen muss.
- **Bei Dritten** (Unterlagen, Prüfung durch Muttersprachler, Zugang eines Partners) liefert der
  PM eine **fertige Nachricht zum Weiterleiten**, keine Bitte „kannst du mal fragen".
- Werte, die keine Geheimnisse sind (IDs, Regionen, URLs, Projektnamen), trägt der Agent selbst ein.
- **Prüfsatz:** Eine Mensch-Aufgabe, die „schau nach", „prüfe", „suche" oder einen Befehl zum
  Abtippen enthält, ist nicht übergabefähig.
### Beispiel (verbindliches Muster)
SO NICHT:
„Damit ist der Gate-Blocker weg — Login gefixt, AC9/AC11 spec-konform, AC10 grün;
Push ist durch (die &&-Kette lief bis e2e). Zusammen mit dem bereits bestandenen
Quality-Audit (PKT-3) und grünem Vitest/Build ist PROJ-15 abnahmereif. Kannst du noch
kurz in der Abrechnung nachsehen, ob das Budget reicht?"
SO JA:
„Worum es hier geht:
- PROJ-15 — ‚Prüfansicht für den Inhaber' — steht jetzt zur Abnahme durch dich an.
- PKT-3 — ‚Aktionen mit Bestätigungs-Klick' — Qualitätsprüfung schon bestanden, nichts zu tun.
Das Login-Problem, das die Abnahme blockiert hat, ist behoben. Die drei betroffenen
Abnahmekriterien sind jetzt alle erfüllt. Alle automatischen Tests liefen fehlerfrei durch,
der Stand ist gesichert und in die gemeinsame, gültige Fassung übernommen. Das Budget habe ich
selbst in der Abrechnung nachgesehen: 41 % verbraucht, Hochrechnung bis Monatsende 68 %.
Einschätzung Claude: PROJ-15 ist abnahmereif — deine Freigabe entscheidet."
### Durchsetzung
- Eine Mensch-Aufgabe oder Freigabe-Anfrage, die K1–K4 verletzt, gilt als
  nicht übergabefähig (Ergänzung zur Definition of Done und zu Vorgehensmodell §4b).
- Der Orchestrator bzw. Product Manager prüft K1–K4 auch bei Ausgaben, die Subagenten für den
  Menschen vorbereiten.
