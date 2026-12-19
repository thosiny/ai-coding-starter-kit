# Kit-Update-Vorschläge — 19.12.2026 (Learnings aus Voice-POC und Text-POC · Rest aus ECC)

**Worum es hier geht**
- Voice-PM / Text-PM — die Product Manager der beiden POC-Stränge im Projekt `voice-agent-poc` (Meilensteine M0–M5 bzw. M6–M10) — nichts tun
- Kern / Profil `dialog` / Profil `voice` — gilt für jede KI-Anwendung / für jedes zielgeführte Gespräch / nur für gesprochene Gespräche — nichts tun
- B1–B40 — Erkenntnisse aus dem Projekt, Volltext mit Beleg in Anlage A — freigeben oder ablehnen
- C1–C8 — Erkenntnisse aus euren Chats und aus der Prüfung der ECC-Sprachprüfer — freigeben oder ablehnen
- E7–E13 — die noch offenen ECC-Vorschläge vom 14.12. — nichts tun, nur Zeitpunkt zur Kenntnis
- Start Mx / Abnahme Mx / POC-Gate — deine Entscheidungen je Meilenstein — nichts tun
- ruff — Prüfprogramm für Python-Code (findet z. B. verschluckte Fehler und blockierende Aufrufe) — nichts tun

**Grundlage:** Repo `voice-agent-poc` (Stand 19.12.2026, beide Stränge auf einem Repo) gegen Kit v3.8 · Chats „Voice Agent POC", „Text Agent POC", „Voice Agent Blueprint decision", „Zwei Accounts synchronisieren" · gespeicherte Präferenzen · ECC-Prüfung für den POC-Stack (Anlage B)
**Kit-Stand vorher:** v3.8 (19.12.2026) · **vorgeschlagen:** v3.9 (Kern-Teil) und v3.10 (Profile)

## Kurzfassung
Die beiden Product Manager haben 40 Erkenntnisse hinterlassen. Die wertvollsten betreffen nicht das Produkt, sondern **wie das Agententeam arbeitet**: Das Kit widerspricht sich bei der Git-Hoheit, sagt noch „Tor" statt Gate, hat keine Regeln für zwei parallele Stränge auf einem Repo, und **jede erste Regelprüfung (M0, M1, M6, M7) fiel an fehlender Nachweis-Buchhaltung** — eine Textregel reicht dort offensichtlich nicht, es braucht ein Prüfskript. Neun Erkenntnisse hast du selbst entschieden (u. a. Gate-Namen, Aufgabenliste, Kostenverantwortung bei Claude, kein Lock-in); die übrigen sind Lehren der Agenten. Aus der ECC-Prüfung kommt eine Korrektur meiner Aussage vom 14.12.: Die Sprach-Prüfer als Agenten bringen wenig, **die Werkzeuge dahinter (Python-Lint, funktionierendes Web-Lint) bringen viel** — und das Kit selbst hat denselben Lint-Fehler wie der POC.

## Teil 1 — Zeitplan (meine Entscheidung, wie gewünscht)

Lage laut Bauplan: Voice steht vor **Abnahme M2** (Runde 6 gelaufen, Entscheidung offen), M3/M4 sind vorgebaut, M5 folgt. Text steht vor **Abnahme M7**, M8 ist durch WhatsApp geparkt, M9 läuft, M10 hat noch keinen Arbeitsplan. Beide Stränge arbeiten **gleichzeitig auf demselben Repo** — jede Kit-Änderung, die blockieren kann, trifft beide auf einmal.

| Was | Wann | Warum dieser Zeitpunkt |
|---|---|---|
| **v3.8 Teil „nur lesend"** (Silent-Failure-Hunter, doppelte Prüfung, pass^k) ins Projekt | **mit der Freigabe dieser Liste**, gilt ab Abnahme M7 (Abnahme M2 wurde am 19.12. bereits erteilt) | Blockiert keinen laufenden Bau, macht die zwei anstehenden Abnahmen sicherer. |
| **v3.8 Teil „blockierend"** (die drei Hooks) ins Projekt | **nach Abnahme M7** (M2 ist abgenommen), als eigenes kleines Paket in einer gemeinsamen Welle 0 vor dem nächsten Bau, in beiden Übergaben angekündigt | Mitten in einer Prüfrunde soll kein neuer Hook einen Agenten anhalten. Vorher müssen C5 (Web-Lint reparieren) und C6 (Python-Prüfung) drin sein, sonst prüft der Typprüf-Hook nur die Hälfte. |
| **E11 Wartezeiten zusätzlich als 95 %-Wert** | **vor CP3 / M3-Messung**, spätestens vor dem M5-Messbericht | *Korrigiert nach Voice-PM:* Die Antwortzeit (K8) ist bereits ein Median; es fehlt der 95 %-Wert. Für das POC-Gate muss sichtbar sein, wie oft es über 2 s geht (Regel S1, derzeit verfehlt). Neue Kennzahl = **deine** Entscheidung bei Start M3. |
| **E8** Lernregel „Agenten-Lehre erst nach 2 Projekten in den Kern" | **mit diesem Lauf** (nur Kit) | Passt zur Freigabe dieser Liste; gilt nur für Agenten-Lehren, deine Entscheidungen gehen direkt in den Kern. |
| **E10** Entscheidungsnotizen (ADR) | **mit diesem Lauf**, zusammen mit B22 | B22 (Architektur nur nach Alternativenvergleich, kein Lock-in) braucht genau diesen festen Ort. |
| **E12** MCP-Versionen festlegen | **mit diesem Lauf** (eine Regelzeile) | Klein, kein Risiko. |
| **E13** Automatische Prüfung nach dem Ausrollen | **Kernsatz jetzt mit B5**, volle Prüfung im MVP | B5 (Bereitstellung gilt erst, wenn das Live-System die neue Version meldet) ist der wichtige Teil. |
| **E7** Fakten vor der ersten Änderung (Pilot) | **erste Welle von M10** (Text), gemessen | M10 ist neu und noch nicht geplant — dort lässt sich vorher/nachher sauber vergleichen. Danach Entscheidung bei Abnahme M10. |
| **E9** Messen, ob Regeln befolgt werden | **nach dem POC-Gate** | Braucht Ruhe und eigenes Budget; vorher konkurriert es mit den Abnahmen. |

## Teil 2 — Vorschläge aus den beiden POCs

**Empfehlung gesamt (nach Rückmeldung beider PMs):** übernehmen B1–B35 und B37; **B35 jetzt übernehmen** (als Werkzeug-Anforderung: Kostenschätzung im Code aus dem letzten gemessenen Lauf, Voice-PM F5); **B10** nur für neue Projekte (laufende Berichte bleiben vergleichbar); **B26** ersetzt durch F6/K-T3 (Zwischenstände sichern); **B4c** nur für Befund- und Testfall-Nummern, Vertrags-, Migrations- und Konfig-Versionen vergibt der Integrator (K-T1); **B21** nur zusammen mit der Umstellung der Gate-Prüfung auf den zentralen Tracker; **B33** korrigiert: S1-Messverfahren belegt, Ziel weiter verfehlt. Verwerfen: B36, B38, B39, B40. Volltext, Beleg (Datei:Zeile), Herkunft Mensch/Agent und Schicht je Nummer: **Anlage A**.

Die wichtigsten zehn, nach Wert:

| Nr | Was | Wer | Schicht | Empfehlung | Warum (1 Satz) |
|---|---|---|---|---|---|
| B1 | Git-Hoheit überall gleich: Agenten committen und pushen (Integrator, `/orchestrate`, `/scaffold` sagen noch „Mensch tippt Befehle ab") | **du** | Kern | übernehmen | Widerspruch im Kit erzeugt genau die Rückfragen, die du nicht willst. |
| B2 | „Gate" statt „Tor" überall; je Meilenstein Start Mx / Abnahme Mx; POC-Gate; Wellen-Prüfungen macht der PM selbst | **du** | Kern | übernehmen | „Tor" steht noch an 28 Stellen. |
| B3 | Prüfskript vor jeder Regelprüfung (Nummernkette, Befundliste, Status-Abgleich, Kürzel-Legende, Plan-Pflichtabschnitte), mit absichtlich roter Gegenprobe | Agent | Kern | übernehmen | 4 von 4 ersten Regelprüfungen fielen an genau diesen Punkten. |
| B4 | Regeln für zwei Stränge auf einem Repo: CI auf main abwarten, feste Nummernbereiche je Agent, kein `git stash`, „grün" nur mit Lauf-Nummer | Agent | Kern | übernehmen | Nummernkonflikte und rote CI durch den anderen Strang sind belegt. |
| B5 | Bereitstellung gilt erst, wenn das Live-System die neue Version meldet | Agent | Kern | übernehmen | Zweimal wurde „live behoben" gemeldet, ohne dass es live war. |
| B8 | Gestufte Prüfrunden: Probelauf → volle Matrix → Nachprüfung nur der gefallenen Fälle | Agent | Kern | übernehmen | M2-Prüfrunden kosteten insgesamt ≈ 15 USD statt geplanter ≈ 2,2 USD (Stand 19.12. laut Voice-PM). |
| B9 | Datei „Budget und Dienste" mit Hochrechnung durch Claude, Warnschwelle 75 % | **du** | Kern | übernehmen | GitHub-Rechenzeit war nie geplant und hat den Bau zweimal gestoppt. |
| B11 | Aufgabenliste `docs/Mensch-Aufgaben.md` + Abfrage zum Abhaken | **du** | Kern | übernehmen | Bitten verstreuen sich sonst über Chat und Pläne. |
| B12/B13 | Arbeitsplan-Vorlage verbindlich 1:1 für jeden Strang; Bauplan-Seite mit Gesamtfortschritt als Vorlage | **du** | Kern | übernehmen | Die Text-Pläne M6–M9 weichen trotz deiner Entscheidung vom 16.12. ab. |
| B14 | Skill `handover` + Team-Sync (mehrere Accounts, Entscheidungslog nur von dir) ins Kit | **du** | Kern | übernehmen | Existiert nur im Projekt; jedes neue Projekt bräuchte ihn wieder. |

Dazu die **Strukturprüfung des Kerns** aus Anlage A (Dialog- und Voice-Regeln, Voice-Agenten, Gesprächs-Vorlagen in Profile verschieben; „Adam"/„BPA"/„REQ-K-05" aus dem Kern entfernen) — Empfehlung: **übernehmen als eigener Schritt v3.10**, weil das Pfade ändert, die laufende Projekte nutzen.

## Teil 3 — Ergänzungen aus euren Chats und der ECC-Prüfung

| Nr | Was | Wer | Schicht | Ziel im Kit | Empfehlung | Warum (1 Satz) |
|---|---|---|---|---|---|---|
| C1 | Einschätzungen von Claude werden als „Einschätzung Claude" markiert und getrennt von deinen Entscheidungen geführt | **du** (Chat 13.12.) | Kern | `rules/kommunikation.md` K1 | übernehmen | Sonst liest sich eine Agenten-Lesart wie dein Beschluss (siehe B14). |
| C2 | Nie einen Stand mit fehlschlagenden Tests hochladen | **du** (Korrektur im Text-Chat) | Kern | `rules/general.md` | übernehmen | Wurde einmal korrigiert; der neue Commit-Hook kann es später erzwingen. |
| C3 | Keine erfundenen Beispiele, die in keiner Regel stehen; interne Begriffe („Hauptstand") immer übersetzen | **du** (Korrektur im Text-Chat) | Kern | `rules/kommunikation.md` K1, Beispiel-Block | übernehmen | Zwei konkrete Korrekturen von dir. |
| C4 | Freigaben für Sicherheit, Anmeldung, Ausrollen und Kosten immer einzeln mit Betrag | **du** | Kern | — | verwerfen | Steht bereits in T11 und im PM-Skill. |
| C5 | **Web-Lint reparieren:** Kit und POC nutzen `next lint` und das alte `.eslintrc.json`-Format bei ESLint 9; Lint läuft in keiner CI — Hook-Regeln für React werden nie geprüft. Umstellung auf das neue Konfig-Format + Lint-Schritt in der CI | ECC-Prüfung (Anlage B) | Kern (Stack Next.js) | `package.json`, `eslint.config.mjs`, `/scaffold`, `/deploy` | übernehmen | Ohne laufendes Lint ist ein Teil der Guardrails nur Papier. *Ob `next lint` in Next 16 tatsächlich fehlt, prüfe ich beim Einbau durch Ausführen.* |
| C6 | **Python-Prüfung:** ruff mit Regeln für asynchronen Code, verschluckte Fehler und Sicherheit (ASYNC, BLE, B, S, RUF006); Typprüf-Hook prüft auch Python (mypy), wo ein Projekt es konfiguriert hat | ECC-Prüfung (Anlage B) | Profil `voice` (bzw. künftiges Profil `python`) | `.claude/hooks/typecheck-on-stop.py`, Voice-Profil, `voice-agent-dev` | übernehmen | Im POC stehen 117 breite `except`-Stellen und ein toter `noqa`-Hinweis; mypy ist da, ein Lint fehlt. |
| C7 | Datenbank-Regeln: Zugriffsregeln rufen Funktionen als `(select …)` auf; Fremdschlüssel- und Regel-Spalten indizieren | ECC-Prüfung | Kern (Stack Supabase) | `rules/backend.md`, Quality-Auditor | anpassen (nur Regelzeilen, kein eigener Agent) | Im POC rufen 8 Regeln die Mandanten-Funktion ohne diese Form auf — kein Fehler, aber langsamer bei großen Tabellen. |
| C8 | ECC-Sprachprüfer (python-, typescript-, react-, database-reviewer) **nicht** als eigene Agenten | ECC-Prüfung | — | — | verwerfen | Die Stichprobe im POC fand kaum neue Fehlerklassen (mypy streng, keine `as any`, Server-Grenzen sauber); ihr Inhalt geht als Checkliste in C5–C7 auf. |

## Teil 4 — Deine Vorgaben vom 19.12.2026 (entschieden, gehen mit diesem Lauf ins Kit)

**Status des Laufs:** Beide Product Manager haben am 19.12.2026 vollständig gemeldet (Teil 5). Eine gemeinsame Freigabe für Teil 1–5.

| Nr | Was (deine Vorgabe) | Schicht | Ziel im Kit | Wie es umgesetzt wird |
|---|---|---|---|---|
| V1 | **Entscheidungspaket statt Einzelfragen:** Größere Pakete bereiten Mensch und PM gemeinsam im Plan vor. Der PM legt **alle** für das Paket nötigen Entscheidungen gebündelt als Entscheidungsvorlage vor (Optionen, Empfehlung, Kosten, Folgen, Einwegtür ja/nein); du entscheidest einmal. Danach setzt der PM **mit voller Befugnis** um, solange Budget-Rahmen, Projektumfang und Vorhaben eingehalten sind. Rückfragen nur noch bei: Budget-Überschreitung, Umfangsänderung, Einwegtür außerhalb des Pakets, Geheimnis/Zahlung/Identität. | Kern | `/product-manager` (Berührungspunkte, „Decide or escalate"), neue Vorlage `docs/templates/Entscheidungsvorlage-Template.md`, `CLAUDE.md` Arbeitsweise | Prüfsatz am Ende jedes Meilensteins: Zahl der Rückfragen außerhalb von Start/Abnahme — Ziel 0, jede einzelne begründet im Abschlussbericht. |
| V2 | **Du suchst nichts selbst:** Nachschlagen, Werte finden, Seiten mit deiner Anmeldung lesen macht der PM — auch über Claude in Chrome auf deinem Rechner. Dir bleiben nur Geheimnisse, Zahlungen, Identitätsnachweise und ausdrückliche Bestätigungen. | Kern | `/product-manager` Punkt 4 „Unavoidable mechanics", `rules/kommunikation.md` | Eine Mensch-Aufgabe, die eine Suche enthält, gilt als nicht übergabefähig (wie K1/K2). |
| V3 | **Erst recherchieren, dann erfinden („Kopieren ist die sicherste Innovation"):** Am Anfang jedes Projekts und jedes Epics (und jedes Features mit Neuland) startet der PM ein Recherche-Team aus **2–3 spezialisierten Research-Agenten mit unterschiedlichem Blickwinkel** (z. B. Fachpraxis · Technik/Open Source · Nutzer/Psychologie), parallel, danach eine **moderierte Synthese**. Pflichtfragen: *Hat das schon jemand gemacht? Was hat funktioniert, was nicht? Was übernehmen wir? Was müssen wir selbst definieren oder bauen?* Ergebnis: Synthese-Bericht mit **Übernehmen-oder-Bauen-Tabelle** (Baustein · gibt es schon? · Quelle · was funktionierte / was nicht · übernehmen / anpassen / selbst bauen), der Teil des Entscheidungspakets (V1) ist. *Vorbild: Recherche „Agenten-Eigenschaften" im Text-POC, 18.12.2026 — Aufträge A Kundenservice, B Kunden-Chats, C Gesprächspsychologie, dann Synthese (`docs/research/agent-eigenschaften-*-2026-12-18.md`).* | Kern | neuer Unter-Baustein `research` hinter den Einstiegen Requirements und Architecture; `/product-manager` (Pflicht bei Projekt- und Epic-Start, Budgetzeile im Arbeitsplan); Agent `researcher` (Blickwinkel-Parameter); neue Agenten-Rolle „Synthese-Moderator"; Vorlagen Research-Auftrag + Synthese-Bericht | Start Mx für ein Meilenstein mit neuem Epic ist ohne Synthese-Bericht nicht entscheidungsreif; der Quality-Auditor prüft, dass jede Architekturentscheidung auf eine Zeile der Übernehmen-oder-Bauen-Tabelle zeigt. Idee „search first: adopt, extend, build" auch in ECC belegt. |

## Teil 5 — Ergänzungen der beiden Product Manager (Rückmeldung 19.12.2026)

Volltext mit Beleg: `voice-agent-poc` → `docs/Uebergabe.md` und `docs/text-poc/Uebergabe-Text-POC.md`, je Abschnitt „Fürs Kit (19.12.2026)". Empfehlung für alle: **übernehmen**.

| Nr | Was | Von | Schicht |
|---|---|---|---|
| F1 | Bei jedem Tarif- oder Dienstewechsel alle Budgets, Limits und Kontingente lesen und als Einstellung vorlegen (GitHub-Budget blieb nach dem Wechsel auf 0 USD → Sperre) | Voice | Kern (zu B9) |
| F2 | PM prüft Ursachen-Behauptungen von Sub-Agenten an den Primärdaten, bevor er mergt; Agenten ohne Datenzugang liefern einen Prüfweg | Voice | Kern |
| F3 | Testdaten hängen am Lauftag (Feiertage, Wochenende) → vorab prüfen oder feste Testuhr; Feiertagsfenster ohne Prüfläufe | Voice | Kern (zu B8) |
| F4 | Freigabe nennt exakte Anrufzahl inkl. Zusatzanrufe und mögliche Teilläufe | Voice | Kern (T11) |
| F6 / K-T3 | Sub-Agenten sichern Zwischenstände (Commit spätestens zur Hälfte, Bericht vor dem Schrittlimit) — Pflichtsatz in jeder Auftragsvorlage | beide | Kern |
| F7 | Beleg: 2×-Fix-Regel mit Modellwechsel hat gewirkt (BUG-99) | Voice | Kern (Beleg) |
| F8 | Was ein Modell nicht zuverlässig liefert (z. B. Sprechtempo), deterministisch nachbearbeiten; Klangfragen mit Hörvarianten A/B/C/D entscheiden lassen | Voice | Profil voice |
| F9 | Eigene Befundklasse „Grenze Spracherkennung" neben „Agent" und „Testaufbau" | Voice | Profil voice |
| F10 | Verfahren für kombinierte Kennzahl nach Nachprüfung festlegen (Ersetzungsregel, Kennzeichnung, beide Werte zeigen) | Voice | Kern (T12) |
| F11 / K-T6 | Vor jeder Bereitstellung eines gemeinsamen Stands prüfen, ob der andere Strang den eigenen Kanal verändert — auch geteilte Wortlisten, nicht nur Texte | beide | Profil dialog (zu B30) |
| K-T1 | Vertrags-, Migrations- und Konfig-Versionen vergibt erst der Integrator; Builder arbeiten mit Platzhalter (5 Kollisionen in 2 Tagen) | Text | Kern (zu B4) |
| K-T2 / V1 | Entscheidungsvorlage nennt die **Folgeaktionen wörtlich** (Push auf main, Deploy welchen Dienstes, Migration Nr., Modellläufe bis Betrag X, Bedingungen); der PM zitiert diese Zeile bei jeder Aktion — sonst hält der Freigabe-Modus an | Text | Kern (V1) |
| K-T4 | Bei Erreichen des Nutzungslimits geplanter Wiedereinstieg (Wecker) statt Abbruch | Text | Kern (ersetzt B26) |
| K-T5 | Ein Paket, das ein Verhalten ändert, aktualisiert im selben Commit alle Verhaltens-Szenarien mit der alten Erwartung | Text | Profil dialog |
| K-T7 | Recherche-Agenten brauchen immer eine Auftragsdatei mit Budget und Schreibbereich (2 von 3 starteten sonst nicht) | Text | Kern (V3) |
| K-T8 | Konten für Dritte per Einladungslink statt Passwortfeld anlegen | Text | Kern (V2) |
| K-T9 | Freigabe-Zeitpunkte und Wortlaut exakt übernehmen (Beleg für B14) | Text | Kern (Beleg) |

**Schärfungen von V1–V3 durch die PMs (werden mit eingebaut):**
- **V1:** Prüfbudget-Rahmen je Checkpoint als Teil von Start Mx (z. B. „bis 8 USD inkl. Nachprüfungen") — **innerhalb des Rahmens fragt der PM nicht**, er meldet Soll-Ist. Feste **Einwegtür-Liste** (Migration in Produktion, Konto-/Abrechnungseinstellungen, Tarifwechsel, Region). Entscheidungen nummeriert E1…En mit Empfehlung je Zeile und Antwortform „alle übernehmen"; Entscheidungen gehen sofort mit Zeitpunkt und Wortlaut in die Spec.
- **V2:** Reihenfolge vor jeder Mensch-Aufgabe: Connector/Schnittstelle → Claude in Chrome lesen → erst dann fragen. Lesen macht der PM allein; Konto- oder Zahlungseinstellungen ändern nur nach ausdrücklichem Ja; Geheimnisse und Zahlung bleiben bei dir. Bei Dritten (z. B. Unterlagen, Muttersprach-Prüfung) liefert der PM eine fertige Nachricht zum Weiterleiten statt einer Bitte.
- **V3:** Recherche auch auslösen, wenn **dieselbe Befundklasse zum dritten Mal** auftritt (Voice: Namen und Uhrzeiten am Telefon, sechs Bugs mit eigenen Erfindungen statt bekannter Muster wie Buchstabiertafel). Synthese als eigener Auftrag mit Ergebnis E1…En + Messplan + REQ-/TC-Vorschläge. Quellen von dir (Mails, Newsletter) sammelt der PM vorher und legt sie in die Aufträge.

## Strukturprüfung des Kerns
Siehe Anlage A, Abschnitt „Kern-Dateien … Verschiebung" (12 Dateien). Vorschlag: als v3.10 nach v3.9.

## Verworfen (mit Grund)
| Erkenntnis | Grund |
|---|---|
| B35 Freigaben mit Kostenschätzung | bestätigt T11, nichts Neues |
| B36 Ersatzmodell für den Auditor | Konto-/Guthabenfrage |
| B38 Abweichungsprotokoll „entschieden von" | im Kit vorhanden |
| B39 Glossar-Pflege durch beide Stränge | wird durch das Prüfskript B3 erzwungen |
| B40 Messstand-Zeilen für Nachprüfungen | Regel vorhanden, Prüfung über B3 |
| C4, C8 | siehe Tabelle |

## Eigene Schwachstellen dieses Vorschlags
- Die beiden Product Manager laufen in **eigenen Chat-Sitzungen**; ich konnte sie nicht live befragen. Ausgewertet habe ich, was sie hinterlassen haben: Arbeitspläne, Abschlussberichte, Regelprüfungen, Bug-Tracker, Übergaben und die Chat-Zusammenfassungen. Was ein PM nur „im Kopf" hat und nirgends notiert hat, fehlt. Abhilfe: Beim nächsten Sitzungsstart liest jeder PM diese Liste und ergänzt in seiner Übergabe einen Abschnitt „Fürs Kit".
- B3 (Prüfskript) muss selbst gepflegt werden; gegen lückenhafte Nummern gebaut, meldet es Lücken als „in Ordnung" (Warnung aus T2). Deshalb Abnahme nur mit absichtlich roter Gegenprobe.
- Die Verschiebung in Profile (v3.10) ändert Pfade, die beide laufenden Stränge benutzen — deshalb getrennt und erst nach den anstehenden Abnahmen.

## Aufwand und Folgen
- v3.9 (Kern: B1–B35 ohne Profil-Teile, C1–C3, C5, C7, V1–V3, Kern-Teile aus Teil 5, E8, E10, E12, B5/E13-Kernsatz): ca. 6–8 Std. Agentenarbeit, parallel in 4 Paketen (Regeln/Begriffe · Vorlagen/Skills inkl. Entscheidungsvorlage und Research · Prüfskript + Lint · PM-/Orchestrate-Ablauf).
- v3.10 (Profile + C6 + Voice-Belege B32–B34, B37): ca. 2–3 Std.
- Was laufende Projekte merken: nichts, bis die Übernahme ins Projekt (Teil 1) läuft. Die Übernahme ins POC-Repo ist ein eigener, angekündigter Schritt.

**Anlagen:** A = `2026-12-19-anlage-a-pm-learnings.md` (40 Erkenntnisse mit Beleg) · B = `2026-12-19-anlage-b-ecc-poc-stack.md` (ECC-Prüfung für den POC-Stack)

**Freigabe: alle wie empfohlen — Thorsten, 19.12.2026 14:42 („Ja"). Einbau v3.9 (Kern) und v3.10 (Profile), danach Übernahme der lesenden v3.8-Teile ins POC-Repo.**
