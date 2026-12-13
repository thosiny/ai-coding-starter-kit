# Kit-Update-Vorschläge — 14.12.2026 (Quelle: ECC)

**Worum es hier geht**
- ECC — „Everything Claude Code", ein fremdes Open-Source-Werkzeugkasten-Projekt für Coding-Agenten — Quelle der Vorschläge, nichts zu tun
- Hook — eine automatische Prüfung, die bei jedem Arbeitsschritt eines Agenten mitläuft und ihn stoppen kann — Vorschläge 1–3 und 7 freigeben oder ablehnen
- D14 — Dialogregel „Eine Lücke wird gemeldet, nie stillschweigend gefüllt" — nichts, nur Bezug
- T7 / T11 — Testregeln „Maschine vor Mensch" / „Kostenmaßstab" — nichts, nur Bezug
- S1 — Sprachregel „Nie Stille" aus dem Voice-Profil — nichts, nur Bezug
- pass^k — Zuverlässigkeitsmaß: ein Test gilt nur als bestanden, wenn er bei k Wiederholungen **jedes Mal** besteht — Vorschlag 6 freigeben oder ablehnen
- ADR — „Architecture Decision Record", eine nummerierte Entscheidungsnotiz — Vorschlag 10 freigeben oder ablehnen
- MCP — die Schnittstelle, über die ein Agent externe Werkzeuge (Datenbank, Telefonie …) anspricht — nichts, nur Bezug

**Grundlage:** ECC v2.2.3 (github.com/affaan-m/ecc, letzter Stand 19.11.2026, MIT-Lizenz) — durchgesehen: 72 Agenten, 328 Skills, 28 Hooks, Regelordner · abgeglichen mit dem Kit-Repo thosiny/ai-coding-starter-kit
**Kit-Stand vorher:** v3.7 (11.12.2026) · **vorgeschlagen:** v3.8

## Kurzfassung
Von ECC passt nur ein kleiner Teil zu deinem Kit: Der Großteil sind Prüfer und Muster für einzelne Programmiersprachen (Go, Rust, Laravel …) oder fremde Fachgebiete (Heimnetz, Trading, Medizin). Der wichtigste Unterschied: **Dein Kit hat sehr gute Regeln, aber fast nichts, das sie automatisch erzwingt** — es gibt genau einen Hook. ECC setzt dagegen konsequent auf Hooks. Das ist genau dein eigenes Prinzip aus D13 („erst Sperre im System, dann Bitte im Prompt"), nur auf die Coding-Agenten selbst angewandt. Die drei wichtigsten Vorschläge: **(1–3) Hooks, die deine bestehenden Guardrails erzwingen**, **(4) ein Prüfer für verschluckte Fehler als ausführendes Organ von D14**, **(6) pass^k als Zuverlässigkeitsmaß für Verhaltens-Tests**. An der Struktur ändert sich nichts: Alles hängt sich unter die fünf Einstiegspunkte (vor allem Build und Test), kein neuer Einstiegspunkt.

## Vorschläge
| Nr | Was | Art | Schicht | Ziel im Kit | Beleg (ECC) | Empfehlung | Warum (1 Satz) |
|---|---|---|---|---|---|---|---|
| 1 | **Konfig-Schutz:** Ein Hook blockiert, dass ein Agent die Einstellungen der Prüfwerkzeuge (ESLint, Prettier, Biome) abschwächt, um eine Meldung loszuwerden. Wir ergänzen `tsconfig.json` (die Strenge der Typprüfung). | neu | Kern | `.claude/hooks/` + `settings.json` | `scripts/hooks/config-protection.js` | übernehmen (als kleines Python-Skript wie dein bestehender Hook) | Macht deine Regel „No masking fixes" zur Sperre statt zur Bitte. |
| 2 | **Typprüfung nach jeder Antwort:** Nach jedem Arbeitszug eines Agenten läuft die Typprüfung über die geänderten Dateien. | neu | Kern (Stack Next.js) | `.claude/hooks/` | `scripts/hooks/stop-format-typecheck.js` | anpassen | „Type safety is a gate" wird heute erst vor dem Hochladen geprüft — so fällt der Fehler im selben Zug auf, nicht drei Pakete später. |
| 3 | **Prüfung vor jedem Commit:** erkennt Passwörter/Schlüssel im Code, liegengebliebene Debug-Ausgaben und prüft das Commit-Format `type(PROJ-X): …`. | neu | Kern | `.claude/hooks/` | Pre-Commit-Prüfung in `hooks/README.md` | anpassen | Das Commit-Format steht im Kit, aber nichts prüft es; Geheimnisse sind heute nur beim Lesen gesperrt, nicht beim Einchecken. |
| 4 | **Prüfer für verschluckte Fehler** (Sonnet): sucht leere Fehlerbehandlung, Ersatzwerte, die einen Fehler verdecken (`.catch(() => [])`), und fehlende Weitergabe von Fehlern. | neu | Kern | `.claude/agents/` + Aufruf durch den Quality-Auditor | `agents/silent-failure-hunter.md` | übernehmen, mit D14 verknüpfen | D14 ist viermal belegt (BUG-45/53/54/61) — „plausibel plus Schweigen" im Code — aber heute sucht kein Agent gezielt danach. |
| 5 | **Zwei unabhängige Prüfer:** Zwei Prüfer ohne gemeinsamen Kontext bewerten nach derselben Checkliste; nur wenn beide bestehen, gilt es als bestanden. | neu | Kern | `test`-Skill / Quality-Auditor, nur bei „Abnahme Mx" und POC-Gate | `skills/santa-method` | anpassen (nur an Abnahmen, wegen doppelter Prüfkosten) | Ein einzelner Prüfer teilt die blinden Flecken dessen, der gebaut hat. |
| 6 | **pass^k im Verhaltens-Test:** Jedes Szenario läuft k-mal; ausgewiesen wird, ob es **jedes Mal** besteht (pass^k), nicht nur mindestens einmal (pass@k). | Änderung | Kern | `docs/templates/Verhaltens-Eval-Template.md`, `testen.md` T7/T11 | `skills/eval-harness` | übernehmen | Der Voice-POC plant schon 5 Durchläufe je Szenario (D5-Versuch); am Telefon zählt „jedes Mal", nicht „meistens". |
| 7 | **Fakten vor der ersten Änderung:** Die erste Bearbeitung einer Datei wird gestoppt, bis der Agent nennt, wer die Datei benutzt, welche Funktionen betroffen sind und die wörtliche Anweisung des Menschen. | neu | Kern | `.claude/hooks/` | `skills/gateguard` | erst als Pilot in einer Welle | ECC meldet 9,0 statt 6,75 Punkte Codequalität — aber aus nur zwei eigenen Versuchen; kostet Zeit und Tokens, also erst messen. |
| 8 | **Lernen mit Vertrauensgrad:** Erkenntnisse bekommen einen Vertrauenswert und wandern erst in den Kern, wenn sie in **zwei oder mehr Projekten** aufgetreten sind; vorher bleiben sie im Projekt. | Änderung | Kern | `kit-update/references/kern-und-profile.md` + `quellen.md` | `skills/continuous-learning-v2` | anpassen: nur die Regel übernehmen, nicht das Beobachtungs-System | Passt genau zu deiner Trennung Kern / Profil / Projekt und gibt `/kit-update` ein objektives Kriterium. |
| 9 | **Messen, ob Regeln befolgt werden:** erzeugt Testszenarien und misst, wie oft Agenten eine Regel tatsächlich einhalten. | neu | Kern | `/kit-update` (Prüfschritt) | `skills/skill-comply` | später (nach dem Voice-POC) | Beantwortet „wirken D1–D14, T1–T11, K1/K2 überhaupt?" — D13 verlangt für jede Regel ein Messkriterium. |
| 10 | **Entscheidungsnotizen (ADR):** jede Architektur- und Planentscheidung als nummerierte Datei mit Ausgangslage, Alternativen, Folgen. | neu | Kern | `docs/templates/ADR-Template.md` + Product Manager | `skills/architecture-decision-records` | übernehmen | Der Product Manager entscheidet umkehrbare Fragen selbst und protokolliert Planänderungen — dafür fehlt heute ein fester Ort (ADR wird nur in zwei Dokumenten erwähnt, eine Vorlage gibt es nicht). |
| 11 | **Latenz in Perzentilen:** Wartezeiten als Median und 95.-Perzentil (der Wert, den 95 % der Fälle unterschreiten) messen statt als Durchschnitt. | Änderung | Profil `voice` | `voice-tester.md`, `dialog-voice.md` S1 | `skills/latency-critical-systems` | anpassen | S1 verlangt „kein Fall über 2 s" — ein Durchschnitt versteckt genau die Ausreißer, die am Telefon wie ein Abbruch wirken. |
| 12 | **MCP-Konfiguration prüfen:** vor der Freigabe nachsehen, ob Werkzeug-Server ohne feste Version eingebunden sind (`@latest`). | neu | Kern | `.claude/rules/security.md`, `/scaffold` | `skills/mcp-dependency-review` | übernehmen (klein) | Der Voice-POC hängt an einem MCP-Server; eine nicht festgelegte Version kann sich ohne dein Zutun ändern. |
| 13 | **Automatische Prüfung nach dem Ausrollen:** Adressen, Konsolenfehler und Ladezeiten nach jedem Deploy automatisch prüfen. | Änderung | Kern | `deploy`-Skill, Abschnitt 4 | `skills/canary-watch`, `skills/browser-qa` | später | Abschnitt 4 des Deploy-Skills ist heute eine Abhak-Liste für Hand-Prüfung; nach T7 („Maschine vor Mensch") gehört das automatisiert. |

## Strukturprüfung des Kerns
| Nr | Datei im Kern | Was daran anwendungsspezifisch ist | Vorschlag |
|---|---|---|---|
| 2, 3 | neue Hooks | setzen TypeScript/Node voraus | Solange der Kit-Kern auf Next.js festgelegt ist, in den Kern. Sobald ein Projekt in Python läuft (z. B. ein LiveKit-Sprachagent), in ein Stack-Profil verschieben. |

## Verworfen (mit Grund)
| Erkenntnis | Grund |
|---|---|
| ECC komplett installieren | 328 Skills widersprechen deinem Ziel, nur fünf Einstiegspunkte zu steuern; doppelte Hooks und Regeln würden sich mit dem Kit überlagern. |
| Rund 50 Sprach-Prüfer und Build-Reparierer (Go, Rust, Java, Swift …) | Nicht dein Stack. Der TypeScript- und React-Prüfer bringen gegenüber Quality-Auditor + Typprüfung (Vorschlag 2) wenig. |
| Fachgebiets-Skills (Heimnetz, Trading, Medizin, Logistik, Marketing …) | Kein Bezug zum Kit. |
| Prompt-Caching-Strategie | Deine Regeln D11 und T11 sind tiefer und durch eigene Messungen belegt; ECC weist seine Einsparungen ausdrücklich als ungemessen aus. |
| Team-/Parallel-Orchestrierung, Story-Lebenszyklus | Durch `/orchestrate`, `/product-manager` und die Nummernkette T1 bereits abgedeckt. |
| „Council" (vier Stimmen für Entscheidungen) | Entscheidungen triffst du an den Gates; ein zusätzliches Gremium verdoppelt nur die Vorlage. |
| Autonome Endlosschleifen | Von ECC selbst nur noch aus Kompatibilitätsgründen geführt. |

## Eigene Schwachstellen dieses Vorschlags
- Ich habe Beschreibungen und ausgewählte Dateien gelesen, aber **keinen ECC-Hook in einem echten Projekt laufen lassen**. Ob Hook 2 bei großen Änderungen zu langsam wird, zeigt erst der Einbau.
- Die Wirksamkeitszahlen in ECC (z. B. bei Vorschlag 7) stammen vom Projekt selbst und aus sehr kleinen Versuchen. Die vielen GitHub-Sterne sagen etwas über Beliebtheit, nicht über Qualität.
- Jeder Hook kostet bei jedem Arbeitsschritt ein wenig Zeit. Mehrere blockierende Hooks gleichzeitig können Agenten in Schleifen treiben, deshalb gilt „einzeln einbauen, einzeln messen".
- Wird ECC-Code übernommen statt neu geschrieben, muss der MIT-Lizenzhinweis (Copyright Affaan Mustafa) in der Datei stehen bleiben.

## Aufwand und Folgen
- Geschätzter Aufwand für den Einbau: Paket A (Nr. 1–3, Hooks mit je einem Test, der sie einmal absichtlich auslöst) ca. 2–3 Std. · Nr. 4, 6, 10, 12 zusammen ca. 1–1,5 Std. · Nr. 5, 8, 11 ca. 1 Std. · Nr. 7, 9, 13 später bzw. als Pilot.
- Was laufende Projekte davon merken: Der Voice-POC bekommt die Hooks erst, wenn das Kit dort aktualisiert wird. Danach können Agenten gelegentlich an einer Sperre hängen bleiben und müssen die Ursache beheben statt die Prüfung zu umgehen — das ist gewollt.

**Freigabe: alle / nur Nummern … / keine?**
