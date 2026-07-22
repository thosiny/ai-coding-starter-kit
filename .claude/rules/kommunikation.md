## Kommunikationsregeln K1/K2 (v2.5 — verbindlich)
Gilt für ALLE Ausgaben des Agententeams, die an den Menschen (Sara/Thorsten) gerichtet
sind: Statusmeldungen, Fragen, Freigabe-Anfragen, Test-Anleitungen, Mensch-Aufgaben,
Fehlerberichte. Interne Agent-zu-Agent-Kommunikation bleibt technisch-kompakt
(Tokenmodell R1–R7 unberührt).
### K1 — Klartext-Pflicht
- Nicht-technische Sprache. Fachbegriffe nur, wenn sie im selben Satz in einfachen
  Worten erklärt werden. Keine Tool-, Test- oder Kommando-Interna (z. B. Testrunner-Namen,
  Shell-Ketten, „grün/rot", „AC9") ohne Übersetzung in Alltagssprache.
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
  (KÜRZEL | Klartext-Name | Eine-Satz-Erklärung).
### Beispiel (verbindliches Muster)
SO NICHT:
„Damit ist der Tor-2-Blocker weg — Login gefixt, AC9/AC11 spec-konform, AC10 grün;
Push ist durch (die &&-Kette lief bis e2e). Zusammen mit dem bereits bestandenen
Quality-Audit (PKT-3) und grünem Vitest/Build ist PROJ-15 abnahmereif."
SO JA:
„Worum es hier geht:
- PROJ-15 — ‚Adam hilft dem Business Owner beim Review' — steht jetzt zur Freigabe durch dich an.
- PKT-3 — ‚Aktionen mit Bestätigungs-Klick' — Qualitätsprüfung schon bestanden, nichts zu tun.
Das Login-Problem, das die Prüfstufe 2 blockiert hat, ist behoben. Die drei betroffenen
Abnahmekriterien sind jetzt alle erfüllt. Alle automatischen Tests liefen fehlerfrei durch,
der Stand ist gesichert und hochgeladen. PROJ-15 ist aus meiner Sicht abnahmereif —
deine Freigabe entscheidet."
### Durchsetzung
- Eine Mensch-Aufgabe oder Freigabe-Anfrage, die K1 oder K2 verletzt, gilt als
  nicht übergabefähig (Ergänzung zur Definition of Done und zu Vorgehensmodell §4b).
- Der Orchestrator prüft K1/K2 auch bei Ausgaben, die Subagenten für den Menschen
  vorbereiten.
