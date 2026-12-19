# Agenten-Entwicklungssystem — Blaupause

**Version 1.1 — 19. Dezember 2026** (v1.0 vom 14.07.2026; v1.1 = Kit v3.9: Gate-Begriffe, Git-Hoheit bei den Agenten, Regeln für mehrere Stränge, Parallelität als PM-Vorschlag)

**Was ist das?** Die Betriebsanleitung für ein Team aus KI-Agenten, das Apps in Tagen statt Monaten baut. Sie erweitert die bestehende Kit-Methodik (siehe `AI-App-Development-Kit-Methodik.md`) um drei Dinge: **parallele Builder** in eigenen Arbeitskopien (Worktrees), einen **Orchestrator**, der Arbeit zerlegt und wieder zusammenführt, und die **Test-Doppelstrategie** (§9 der Methodik) als festen, automatisierten Bestandteil.

**Für wen?** Für dich als Projektverantwortlichen ohne Programmierkenntnisse. Fachbegriffe stehen im Glossar am Ende. Jeder Abschnitt folgt **Was → Warum → Ergebnis**.

**Deine drei Grundsatz-Entscheidungen (am 14.07.2026 festgelegt):**
1. **Qualität vor Sparsamkeit bei der Modellwahl** — starke Modelle bauen gleich richtig, statt dass billige Modelle in Fehlerschleifen Token verbrennen. Die teuerste Arbeit ist Arbeit, die zweimal gemacht wird.
2. **Zwei Entscheidungen je Meilenstein** — du gibst den Arbeitsplan frei (**Start Mx**) und nimmst das getestete Gesamtergebnis ab (**Abnahme Mx**). Dazwischen läuft das Team autonom; Freigabe und Abschluss jeder einzelnen Welle prüft der Product Manager selbst (**Wellen-Prüfung**; früher „Tor 1 / Tor 2" je Welle).
3. **Parallele Builder nach Vorschlag des PM** — Kit-Standard max. 3, typisch 2; der PM schlägt bei Start Mx die sinnvolle Obergrenze mit Begründung vor (siehe §3.5).

---

## 1. Das Denkmodell: Vom Staffellauf zum Bautrupp

**Was:** Das bisherige Kit arbeitet wie ein Staffellauf — eine Rolle nach der anderen, ein Feature nach dem anderen. Das neue System arbeitet wie ein Bautrupp: Ein Bauleiter (Orchestrator) zerlegt das Vorhaben in unabhängige Gewerke, mehrere Handwerker (Builder) arbeiten gleichzeitig in getrennten Bereichen, ein Polier (Integrator) fügt alles zusammen und prüft die Nahtstellen, und zwei Prüfer (Tester A und B) kontrollieren das Ergebnis.

**Warum:** Der Staffellauf war korrekt, aber langsam — und das erste Projekt hat gezeigt, dass die Fehlerschleifen nicht vom Nacheinander kamen, sondern von unklaren Aufträgen und schwachen Modellen an kritischen Stellen. Beides behält das neue System bei bzw. behebt es: glasklar spezifizierte Pakete (die Kit-Disziplin bleibt) plus starke Modelle an den richtigen Stellen.

**Was unverändert bleibt (die bewährten Prinzipien):** Stand in Dateien statt Gedächtnis · geschichteter, abgeschotteter Kontext · eine Funktion pro Spec · Abnahmekriterien im „Angenommen/Wenn/Dann"-Format · WAS vor WIE · Root-Cause-Disziplin · alle Guardrails der `CLAUDE.md` (kein RLS-aus, kein `as any`, ein File pro Fix, „fertig"-Definition).

**Ergebnis:** Derselbe Prozess, dieselbe Disziplin — aber unabhängige Arbeit läuft gleichzeitig, und Testen kostet das Bau-Modell keine Token mehr.

---

## 2. Das Agenten-Roster: Wer macht was, auf welchem Modell

**Was:** Acht Rollen. Nicht jede Rolle ist ein eigener Unter-Agent — die leichten Rollen (Interviews, Planung) laufen in deiner Hauptsitzung, die schweren (Bauen, Testen, Integrieren) als abgeschottete Unter-Agenten mit eigenem Arbeitsspeicher.

**Warum diese Modell-Logik:** Deine Kernentscheidung war „lieber gleich richtig als billig im Kreis". Deshalb gilt: **Opus (oder Fable, wo verfügbar) überall dort, wo Fehler teuer sind** — also bei allem, was gekoppelt, sicherheitsrelevant oder diagnostisch ist. **Sonnet nur dort, wo Schleifen strukturell unwahrscheinlich sind:** glasklar spezifizierte, isolierte Pakete und die Tester-Rolle (die nichts repariert, nur meldet — da kann keine Schleife entstehen). **Haiku fast nie** — es ist für adaptives UI-Klicken zu schwach und würde genau die Fehlschläge produzieren, die Token kosten.

| # | Rolle | Läuft als | Modell | Warum dieses Modell | Klare Grenzen |
|---|-------|-----------|--------|---------------------|----------------|
| 1 | **Orchestrator** (Bauleiter) | Hauptsitzung (Cowork oder Claude Code) | **Fable** (in Cowork) / **Opus** (in Claude Code) | Zerlegung ist die folgenreichste Entscheidung im ganzen Ablauf: ein schlechter Schnitt erzeugt Merge-Konflikte und Doppelarbeit. Hier zahlt sich das stärkste Modell am meisten aus. | Schreibt **keinen Code**. Zerlegt, verteilt, überwacht, eskaliert. Legt die Welle dem Product Manager zur Wellen-Prüfung vor; deine Freigabe holt der PM einmal bei Start Mx. |
| 2 | **Spec-Writer** (Produktmanager, `/write-spec`) | Hauptsitzung | **Opus/Fable** | Interviews sind token-günstig (wenig Output), aber ihre Qualität entscheidet über alles Nachgelagerte. Eine unklare Spec ist die häufigste Schleifen-Ursache. | Beschreibt WAS, nie WIE. Kein Code, keine Technik-Entscheidungen. |
| 3 | **Architekt** (`/architecture`) | Hauptsitzung | **Opus/Fable** | Entwirft den Bauplan **und** die Paket-Metadaten (§3.2) — die Grundlage der Parallelisierung. Fehler hier kosten eine ganze Welle. | Kein Code. Definiert Nahtstellen-Verträge zwischen Paketen. |
| 4 | **Frontend-Builder** (`/frontend`) | Unter-Agent im eigenen Worktree | **Opus** (Standard) / **Sonnet** (nur für isolierte, rein kosmetische Pakete mit wasserdichter Spec) | UI-Arbeit an Widgets war im ersten Projekt die größte Schleifen-Quelle (Fokusverlust, Remounts, Drag&Drop). Quality-first. | Nur Dateien im eigenen Paket. Frozen Files tabu. Meldet fertig erst nach lokalem `typecheck`. |
| 5 | **Backend-Builder** (`/backend`) | Unter-Agent im eigenen Worktree | **Opus** (immer) | Auth, RLS, Datenmodell — hier sind Fehler am teuersten und die Guardrails am strengsten. Kein Sonnet-Fall. | Schreibt Migrationen nur als Dateien in `supabase/migrations/` (Nummer als Platzhalter, die endgültige vergibt der Integrator). Angewendet werden sie vom Agenten über den Datenbank-Zugang — in Produktion nur im Rahmen einer freigegebenen Entscheidung (Einwegtür). RLS nie deaktivieren. |
| 6 | **Tester A** (QA-Explorer, `/qa-explore`) | Unter-Agent | **Sonnet** | Explorativ klicken, lesen, melden — kein Reparieren, also kein Schleifenrisiko. Sonnet reicht für adaptives Browser-Klicken; Haiku nicht. Entlastet das teure Bau-Modell komplett. | **Repariert nie selbst.** Loggt sich nie mit echten Zugangsdaten ein — Passwörter tippst du. Meldet nur Befunde: bestanden / Fehler + Ursache. |
| 7 | **Integrator/Reviewer** | Unter-Agent (nach jeder Welle) | **Opus** | Zusammenführen ist Diagnose-Arbeit: Nahtstellen prüfen, Konflikte auflösen, Root-Cause statt Symptom. Das schwächste Glied hier macht die ganze Parallelisierung zunichte. | Merged Worktrees, lässt `typecheck`, Tests und Build laufen (dieselben Befehle wie CI), vergibt endgültige Vertrags-, Migrations- und Konfig-Versionen, committet und pusht selbst (angekündigt, nie force-push). Den Merge auf `main` verantwortet der PM. |
| 8 | **DevOps** (`/deploy`) | Hauptsitzung | **Sonnet**, Eskalation zu Opus bei Fehlern | Deployment ist mechanisch und checklisten-getrieben — der eine Sonnet-freundliche Schritt. | Keine Secrets anfassen. Vercel-Logs lesen, nicht raten. |

**Wo Haiku vertretbar ist (die einzigen Fälle):** mechanische Massen-Arbeit ohne Urteilsvermögen — z. B. eine Liste von 40 Übersetzungs-Strings nach Vorlage eintragen, Log-Dateien zusammenfassen, Dateien nach exaktem Muster umbenennen. Nie für UI-Klicken, nie für Code-Entscheidungen.

**Wo Fable sitzt:** Fable ist das stärkste verfügbare Modell und läuft in Cowork. Es ist der natürliche Orchestrator/Architekt für die Planungs- und Integrations-Denkarbeit — die Rollen, wo eine einzige richtige Entscheidung viele Builder-Stunden spart. In Claude Code übernimmt Opus diese Rollen.

**Ergebnis:** Jede Rolle hat ein Modell, das zu ihrem Fehlerkosten-Profil passt — teuer, wo Fehler teuer sind; günstig, wo Fehler nur ein neuer Anlauf sind.

---

## 3. Das Parallelisierungs-Modell: Zerlegen, verteilen, zusammenführen

### 3.1 Wann parallel, wann sequenziell — die Entscheidungsregel

**Was:** Der Orchestrator prüft für jedes Paar von Arbeitspaketen drei Fragen. Nur wenn alle drei mit **Nein** beantwortet werden, dürfen sie parallel laufen:

1. **Berühren sie dieselben Dateien?** (auch indirekt: dieselbe Komponente, dieselbe Route)
2. **Schreiben sie in dieselben Datenbank-Tabellen oder ändern sie dasselbe Schema?**
3. **Braucht eines das Ergebnis des anderen, um überhaupt anzufangen?** (z. B. Frontend braucht die API-Antwortform des Backends)

**Warum:** Parallelität spart nur Kalenderzeit, wenn die Ergebnisse konfliktfrei zusammenpassen. Ein Merge-Konflikt, den Opus auflösen muss, frisst den Zeitgewinn und kostet zusätzlich Token. Deshalb lieber eine Welle weniger parallel als eine Integrationsschlacht mehr.

**Grenzfall — die Nahtstelle:** Wenn Frage 3 mit „Ja, aber nur die Schnittstelle" beantwortet wird (Frontend braucht nur zu wissen, *wie* die API antwortet, nicht die fertige API), löst der Architekt das mit einem **Nahtstellen-Vertrag**: Die Schnittstelle (Felder, Typen, Fehlerfälle) wird **vor** der Welle schriftlich in beiden Spezifikationen fixiert. Beide Builder bauen gegen den Vertrag; der Integrator prüft, ob beide ihn eingehalten haben.

**Immer sequenziell (nie parallelisieren):** Fundament-Arbeiten (Auth, RLS, Migrations-Verfahren — Schritt 3 der Kurzanleitung), alles was Frozen Files berührt, Fehlerdiagnosen, und jede Arbeit an derselben Datenbank-Struktur.

### 3.2 Das Paket-Metadaten-Format (verbindlich — auch für neue Requirements)

**Was:** Jedes Arbeitspaket wird mit diesem Kopfblock beschrieben. Der Orchestrator kann nur verteilen, was in diesem Format vorliegt. **Neue Requirements/Specs werden ab jetzt genau in diesem Format geschrieben**, damit das System sie direkt verteilen kann:

```markdown
## Paket PKT-<Nr>: <Kurzname>
- **Ziel (WAS):** <Ein Satz, beobachtbares Verhalten>
- **Abnahmekriterien:** <Angenommen/Wenn/Dann-Sätze — je Kriterium einer>
- **Berührt:** <Dateien/Ordner/Routen — so präzise wie möglich>
- **Datenbank:** <Tabellen lesend / schreibend / Schema-Änderung / keine>
- **Nahtstellen:** <Verträge zu anderen Paketen, oder „keine">
- **Abhängig von:** <PKT-Nummern, oder „–">
- **Parallel-safe:** <ja/nein + Begründung in einem Satz>
- **Modell:** <Opus/Sonnet + Begründung in einem Satz>
- **Stufe-A-Szenario:** <Der Klickpfad, den Tester A abfährt>
- **Stufe-B-Test:** <Dateiname in e2e/ + was er dauerhaft absichert>
- **Mensch nötig für:** <Migration anwenden / npm-Befehl / nichts>
```

**Warum:** Dieses Format ist die gemeinsame Sprache zwischen Spec-Writer, Orchestrator und Buildern — und zwischen diesem System und allen künftig geschriebenen Requirements. Was nicht in dieses Format passt, ist noch nicht klar genug zum Bauen (das ist ein Feature, kein Mangel: das Format erzwingt die Klarheit, die Schleifen verhindert).

### 3.3 Der Ablauf einer Welle

**Was:** Eine „Welle" ist ein Satz parallel laufender Pakete. So läuft sie:

```
1. ZERLEGEN    Orchestrator + Architekt schneiden die anstehende Arbeit
               in Pakete (Format §3.2), legen Wellen-Reihenfolge fest.
                          ↓
2. ═══ WELLEN-PRÜFUNG (START) — DER PRODUCT MANAGER ═══
   Er prüft: Paketliste, was parallel läuft, welches Modell wo,
   welche Nahtstellen-Verträge — gegen den bei Start Mx freigegebenen
   Arbeitsplan. Du wirst nur gefragt, wenn Budget, Umfang oder eine
   Einwegtür außerhalb des Pakets berührt sind.
                          ↓
3. VERTEILEN   Orchestrator startet je Paket einen Builder-Unter-Agenten
               im eigenen Git-Worktree. Jeder Builder liest NUR: CLAUDE.md,
               seine Paket-Spec, die Rules, seinen Nahtstellen-Vertrag.
                          ↓
4. BAUEN       Builder arbeiten unabhängig. Jeder meldet fertig erst,
               wenn sein Paket lokal typgeprüft ist.
                          ↓
5. STUFE A     Tester A (Sonnet) klickt jedes fertige Paket im Browser
   (je Paket)  durch — pro Abnahmekriterium ein Durchgang. Befund zurück
               an den Builder; Fehler → Builder behebt (Reißleine: §5).
                          ↓
6. INTEGRIEREN Integrator (Opus) führt die Worktrees zusammen — kleinstes
               Risiko zuerst, nach JEDEM Merge typecheck (Sandbox).
               Prüft Nahtstellen-Verträge. Konflikt → er löst ihn, oder
               schickt EIN Paket mit präzisem Änderungsauftrag zurück.
                          ↓
7. STUFE B     Playwright-Tests fürs Neue werden geschrieben und laufen
               (lokal und in CI dieselben Befehle).
                          ↓
8. ═══ WELLEN-PRÜFUNG (ABSCHLUSS) — DER PRODUCT MANAGER ═══
   Alles grün (mit Lauf-Nummer) → Merge auf main, CI auf main abwarten,
   ggf. Bereitstellung (gilt erst, wenn das Live-System die neue Version
   meldet). Deine Abnahme folgt gebündelt bei Abnahme Mx.
```

**Warum diese Reihenfolge:** Stufe A **vor** der Integration findet Fehler dort, wo sie billig zu beheben sind (im isolierten Worktree, vom Builder, der den Kontext noch hat). Die Integration in Risiko-Reihenfolge mit Prüfung nach jedem Schritt stellt sicher, dass ein Konflikt immer genau einem Merge zuzuordnen ist — dieselbe Logik wie „ein File pro Fix".

**Ergebnis:** Du wirst je Meilenstein genau zweimal gebraucht (Start Mx, Abnahme Mx) — keine mechanischen Handgriffe; alles andere läuft durch.

### 3.4 Was der Orchestrator laufend managt

- **Status:** Er führt `features/INDEX.md` weiter (der bewährte Lebenszyklus gilt unverändert) und zusätzlich einen Wellen-Status: welches Paket bei welchem Builder, in welchem Zustand (Bauen / Stufe A / bereit zur Integration / integriert).
- **Nahtstellen:** Ändert ein Builder etwas am Vertrag (kommt vor: die Realität widerspricht dem Plan), stoppt der Orchestrator die betroffenen Pakete, lässt den Architekten den Vertrag anpassen und informiert beide Seiten. Nie stillschweigend.
- **Umgebungs-Grenzen:** Was die Sandbox nicht kann, löst er über Werkzeuge (Datenbank-Zugang, CI-Läufer, Preview-Deployments, Claude in Chrome). Beim Menschen landen nur Geheimnisse, Zahlungen, Identität und ausdrückliche Bestätigungen — gesammelt in `docs/Mensch-Aufgaben.md`, nie als Befehlsblock.

### 3.5 Der Parallelitäts-Regler

**Was:** Kit-Standard ist **maximal 3 Builder, typisch 2**. Bei jedem Start Mx **schlägt der Product Manager die sinnvolle Obergrenze mit Begründung vor** (unabhängige Pakete, Shared-Kernel-Anteil, Nutzungslimits, Budget) statt den Standard still zu übernehmen (v3.9, B28). Deine Entscheidung wird als eine Zeile in der `CLAUDE.md` des Projekts festgehalten:

```
## Orchestrierung
MAX_PARALLEL_BUILDERS: 3   # Kit-Standard 3; PM schlägt bei Start Mx die Obergrenze mit Begründung vor.
```

Du kannst den Wert jederzeit ändern lassen („Setz die Builder auf 2") — der Orchestrator bestätigt und passt die laufende Planung an.

**Warum standardmäßig max. 3:** Über 3 Worktrees steigen Naht-Konflikte oft schneller als der Zeitgewinn, und drei parallele Opus-Instanzen sind für viele Tarife die Obergrenze des Vernünftigen. Mit einem größeren Tarif und gut geschnittenen Paketen kann mehr sinnvoll sein — das begründet der PM im Vorschlag.

### 3.6 Mehrere Agenten und Stränge auf einem Repo (v3.9, B4, K-T1, F11, K-T3)

**Was:** Sobald mehrere Builder oder mehrere Arbeitsstränge (z. B. zwei Meilenstein-Folgen eines Projekts) auf **einem** Repository arbeiten, gelten die Spielregeln aus `.claude/rules/general.md`, Abschnitt „Mehrere Agenten / Stränge auf einem Repo": CI auf `main` nach jedem Merge abwarten · Bereitstellung nur hinter grüner CI (`pipefail`, `&&`) · feste Nummernbereiche nur für BUG-/TC-Nummern · Vertrags-, Migrations- und Konfig-Versionen vergibt erst der Integrator (Builder nutzen Platzhalter) · kein `git stash` in parallelen Arbeitskopien · „grün" nur mit Lauf-Nummer · vor jeder Bereitstellung eines gemeinsamen Stands prüfen, ob der andere Strang den eigenen Kanal ändert (Anweisungen, Werkzeuge **und** geteilte Daten wie Wortlisten). Dazu: Builder sichern Zwischenstände (Commit spätestens zur Hälfte der Arbeit, Bericht vor dem Schrittlimit). Geteilte Ressourcen (wartende CI-Läufe einer Sperrgruppe, Modell-Kontingent) werden vor jedem Großlauf geprüft und in der Übergabe angekündigt.

**Warum:** In einem realen Projekt kollidierten parallel vergebene Nummern fünfmal in zwei Tagen, ein Strang machte die CI des anderen rot, und eine Bereitstellung lief trotz roter CI.

**Ergebnis:** Zwei Stränge auf einem Repo stören sich nicht still; jede Kollision fällt beim Merge auf, nicht beim Kunden.

---

## 4. Test-Automatisierung: Die Doppelstrategie als fester Bestandteil

**Was:** §9 der Methodik, jetzt verbindlich im Ablauf verankert (Schritte 5 und 7 in §3.3). Zwei Stufen mit zwei verschiedenen Jobs:

**Stufe A — der explorative Klick-Tester (`/qa-explore`, Sonnet).**
- **Sitzt:** direkt nach „Paket gebaut + typgeprüft", **vor** der Integration — und noch einmal nach der Integration fürs Zusammenspiel.
- **Tut:** fährt pro Abnahmekriterium den Klickpfad aus der Paket-Spec im echten Browser ab (klicken, Formulare füllen, Konsole und Netzwerk-Antworten lesen) — gegen einen Dev-Server, den der Agent selbst startet, oder gegen eine Preview-URL.
- **Meldet zurück:** pro Kriterium eine Zeile — ✅ bestanden oder ❌ Fehler + **benannte Ursache** (aus Konsole/Netzwerk gelesen, nie geraten). Der Befund geht an den Builder, nicht an dich — du siehst nur das Endergebnis.
- **Repariert:** nichts. Niemals. Das trennt Finden von Beheben und macht die Rolle schleifensicher.
- **Grenzen:** Echte Passwörter tippst du; Testkonten werden über Einladungslinks angelegt, ihre Zugangsdaten kommen aus `.env` (`E2E_*`).

**Stufe B — das Playwright-Regressionsnetz (dauerhaft, pro Lauf kostenlos).**
- **Sitzt:** nach bestandener Integration, vor dem Wellen-Abschluss.
- **Tut:** Für jedes bestandene Abnahmekriterium entsteht ein Playwright-Test in `e2e/` (der Dateiname steht schon in der Paket-Spec, Feld „Stufe-B-Test"). Läuft headless in der Sandbox bzw. in CI (`npm run test:e2e`) — **ohne Modell-Token**.
- **Schützt:** für immer. Jede künftige Welle lässt das ganze Netz mitlaufen; jede Regression wird sofort sichtbar, bevor sie dich erreicht.
- **Regel (aus dem Meta-Learning §7 der Methodik):** Das Netz darf nie stillschweigend gelöscht oder übersprungen werden. Ein fehlschlagender Test ist Information, kein Hindernis.

**Wie „fertig" geprüft wird:** „Fertig" bleibt die Definition aus der `CLAUDE.md` — typecheck + Test + Build + im Browser verifiziert + bei Daten mit RLS an. Neu ist nur, **wer** prüft: Stufe A übernimmt das Browser-Durchklicken (statt des teuren Bau-Modells oder dir), Stufe B übernimmt das Wieder-und-wieder-Prüfen (statt irgendjemandem). Du prüfst bei der Abnahme Mx nur noch das, was ein Mensch am besten prüft: Fühlt es sich richtig an, tut es das Richtige?

**Warum die Reihenfolge A → B:** A entdeckt (billig, flexibel, einmalig), B bewahrt (kostenlos, starr, für immer). Umgekehrt würde man Tests für Verhalten schreiben, das noch falsch ist.

---

## 5. Kontroll- und Übergabepunkte für dich

**Was:** Deine Rolle im System — vollständig aufgezählt, damit nichts überraschend kommt.

**Die zwei Entscheidungen je Meilenstein:**
- **Start Mx — Arbeitsplan freigeben.** Als ein Entscheidungspaket (Vorgehensmodell §8): Pakete, Wellen, Parallelität, Modelle, Budget, Einwegtüren, Folgeaktionen. Empfehlung steht da, du bestätigst oder korrigierst.
- **Abnahme Mx — Ergebnis abnehmen.** Erst wenn Stufe A und B grün sind und der Bug-Tracker keine offenen Einträge hat. Du prüfst die H-Testfälle selbst.

**Was beim Menschen bleibt (keine mechanischen Handgriffe mehr, v3.9 B1/B27):**
- Geheime Schlüssel und Passwörter eintragen (Werte, die keine Geheimnisse sind, trägt der Agent selbst ein).
- Zahlungen, Identitätsnachweise, ausdrückliche Bestätigungen von Einwegtüren.
- Commits, Pushes, Migrationen, `npm`-Befehle macht der Agent — angekündigt, nie force-push.

**Die Reißleinen (greifen automatisch — der Orchestrator überwacht sie):**
1. **2× repariert, immer noch kaputt →** Builder stoppt. Keine dritte Runde mit demselben Modell/Kontext. Der Orchestrator startet eine **frische** Opus-Diagnose-Sitzung (sauberer Kontext, nur: Spec, Fehlerbild, Konsole/Netzwerk-Fakten). Erst mit benannter Ursache („Root cause: X") geht es weiter.
2. **Zweimal „lass mich mal versuchen…" am selben Punkt →** Der Agent rät. Der Orchestrator benennt die fehlende Tatsache (genaue Fehlermeldung, Vercel-Log, DB-Zustand) und besorgt sie selbst (Connector, Claude in Chrome — `kommunikation.md` K4); nur wenn das nicht geht, fragt er dich mit Begründung.
3. **Nahtstellen-Vertrag verletzt →** betroffene Pakete pausieren, Architekt entscheidet, beide Seiten werden informiert.
4. **Banned-Fix erkannt** (RLS aus, `as any`, Regex-Fallback…) **→** sofortiger Stopp + Eskalation an den PM (zu dir nur, wenn die saubere Lösung Budget oder Umfang sprengt). Unverändert aus der `CLAUDE.md`.
5. **Budget-Bremse:** Verbraucht ein einzelnes Paket auffällig viele Runden, meldet der Orchestrator das dem PM mit Empfehlung (Paket kleiner schneiden / Spec schärfen / pausieren) — bevor das Wochenbudget leidet; an dich geht es nur, wenn der freigegebene Budget-Rahmen überschritten würde.
6. **Schrittlimit / Nutzungslimit:** Builder sichern Zwischenstände (Commit spätestens zur Hälfte, Bericht vor dem Schrittlimit). Droht ein Nutzungslimit, plant der PM einen Wiedereinstieg (geplante Nachricht) statt eines Abbruchs.

**Ergebnis:** Du triffst je Meilenstein zwei Entscheidungen und machst keine mechanischen Handgriffe. Alles andere — inklusive Fehlerbehebung bis zur Reißleine — läuft ohne dich durch.

---

## 6. Kosten- und Geschwindigkeits-Steuerung: Faustregeln

**Was:** Wie das Wochenbudget geschont wird, ohne Qualität zu opfern — in Merksätzen:

1. **Die teuerste Arbeit ist Arbeit, die zweimal gemacht wird.** Deshalb: starkes Modell + wasserdichte Spec beim ersten Wurf. Ein Opus-Paket, das sitzt, ist billiger als drei Sonnet-Anläufe plus Opus-Diagnose hinterher.
2. **Token spart man im Kontext, nicht am Modell.** Abgeschottete Unter-Agenten, die nur ihre Paket-Spec laden (statt des ganzen Projekts), verbrauchen einen Bruchteil — egal welches Modell. Das ist der größte Hebel und er ist im System eingebaut.
3. **Alles, was zweimal geprüft wird, gehört in Stufe B.** Playwright-Läufe kosten null Token. Jeder Klickpfad, den Tester A einmal erkundet hat, wird als Playwright-Test eingefroren und nie wieder von einem Modell geklickt.
4. **Parallelität spart Kalenderzeit, nicht Token.** Drei Builder verbrauchen an einem Tag, was einer in drei Tagen verbraucht. Wenn das Wochenbudget knapp wird: Builder runterdrehen (§3.5), nicht Modelle runterstufen — langsamer ist billiger als schlechter.
5. **Diagnose immer mit frischem Kontext.** Eine neue Opus-Sitzung mit nur den Fakten ist billiger und besser als eine alte Sitzung mit 100.000 Token Verlauf, die weiterrät.
6. **Reißleinen sind Budget-Schutz.** Jede verhinderte dritte Reparaturrunde spart mehr, als die Opus-Diagnose kostet.
7. **Haiku nur für Fließbandarbeit** (Muster anwenden, nie entscheiden) — sonst produziert es genau die Fehlversuche, die es einsparen sollte.

---

## 7. Was dafür im Kit installiert wird

**Was:** Diese Blaupause ist als konkrete Bausteine mitgeliefert, nicht nur beschrieben. Sie liegen in `.claude/`; `/scaffold` bzw. `/kit-update` kopiert sie ins Projekt — der Agent macht das selbst, du tippst nichts ab:

| Baustein | Ziel nach Installation | Zweck |
|----------|------------------------|-------|
| Skill `/orchestrate` | `.claude/skills/orchestrate/SKILL.md` | Der Bauleiter-Ablauf: zerlegen → Wellen-Prüfung → verteilen → integrieren → Wellen-Prüfung (Abschluss) |
| Skill `/qa-explore` | `.claude/skills/qa-explore/SKILL.md` | Stufe A als aufrufbarer Ablauf |
| Skill `/scaffold` | `.claude/skills/scaffold/SKILL.md` | Auto-Setup neuer Projekte (siehe Techstack-Blueprint) |
| Agent QA-Explorer | `.claude/agents/qa-explorer.md` | Tester A: Sonnet, Browser-Werkzeuge, repariert nie |
| Agent Integrator | `.claude/agents/integrator.md` | Opus, führt Worktrees zusammen, prüft Nahtstellen |

**Bestehende Bausteine, die unverändert weitergelten:** `frontend-dev.md` und `backend-dev.md` (stehen bereits auf Opus — passt zur Qualitäts-Entscheidung), `qa-engineer.md` (= Stufe B), alle Rules, alle bisherigen Skills, der Status-Lebenszyklus.

**Der Orchestrierungs-Block der `CLAUDE.md`** (legt `/scaffold` an):

```markdown
## Orchestrierung
MAX_PARALLEL_BUILDERS: 3   # Kit-Standard 3; PM schlägt bei Start Mx die Obergrenze mit Begründung vor
- Wellen laufen nach docs/Agenten-System-Blaupause.md.
- Neue Specs im Paket-Metadaten-Format (Blaupause §3.2).
- Reißleinen: 2×-Fix-Regel, Rate-Erkennung, Budget-Bremse (Blaupause §5).
```

---

## 8. Betriebsmodus B: Cowork-Direktbetrieb (ein Chat) ⟶ NEU 15.07.2026

**Was:** Statt drei Fenstern (Claude Code + Sparring-Chat + du als Bote dazwischen) läuft der Orchestrator **direkt in einer Cowork-Sitzung auf Opus**, mit der du sprichst. Er führt selbst aus, was früher über dich lief:

| Tätigkeit | Modus A (Claude Code) | Modus B (Cowork-Direktbetrieb) |
|-----------|----------------------|-------------------------------|
| Specs lesen/schreiben, INDEX/WELLE pflegen | Orchestrator | Orchestrator (direkt) |
| Builder starten | Unter-Agenten in Claude Code | **Unter-Agenten in Cowork, je eigener Worktree** |
| typecheck | Sandbox | Sandbox (direkt) |
| Git: Branches, Commits, Pushes | Agenten (angekündigt, nie force-push) | **Agenten (Sandbox-Shell im Projektordner)**; Merge auf `main` verantwortet der PM |
| Stufe A (Browser-Test) | qa-explorer via Dev-Server | qa-explorer via **Claude in Chrome** (Dev-Server auf Mac oder Vercel-Preview) |
| Werkzeug-Freigaben | Terminal-Dialoge | **Klick-Freigaben in Cowork** (kein Bewerten von Befehlen nötig) |

**Was beim Menschen bleibt (abschließende Liste — alles andere läuft durch):**
1. Die Gates (Start Projekt, Design-Gate, Start Mx, Abnahme Mx, POC-/Phasen-Gate, Release-Gate) — gewollte Entscheidungen mit Briefing. Dazu: Eskalationen außerhalb des Entscheidungspakets (Budget, Umfang, Einwegtür), Requirements-Input, End-User-Test.
2. Secrets & Passwörter — immer.
3. Klick-Freigaben für Werkzeuge, die Cowork anfragt (einmalige „immer erlauben"-Wahl reduziert das schnell).

`git push` machen die Agenten selbst (v3.9, B1) — angekündigt, nie force-push; ein Push, der eine Bereitstellung auslöst, steht als Folgeaktion im Entscheidungspaket.

**Was der Orchestrator ausdrücklich NICHT an den Menschen delegiert (Autonomie-Protokoll, 16.07.):** SQL in den Supabase-SQL-Editor kopieren und Ergebnisse zurückmelden (macht er selbst per Datenbank-Zugang oder Browser-Steuerung), Konsole/Netzwerk/Vercel-Logs auslesen (Browser-Steuerung), Dev-Server-Pflicht (bevorzugt: Stufe A gegen die Vercel-Preview-URL nach dem Wellen-Push), Abrechnungs- und Kontingentseiten lesen, und A/B-Entscheidungen mit klarer Empfehlung — dort gilt **Ankündigen-und-Weiterlaufen**: „Ich mache weiter in Reihenfolge 1-2-3 — sag Stopp" statt Warten auf Antwort. Außerdem: keine PROJ-Nummer ohne Klartext-Etikett, Status-Icons im Golden Thread pflegt er synchron mit INDEX.

**Sandbox-Probe beim Start (Pflicht):** Die Cowork-Sandbox kann nicht alles, was dein Mac kann. Der Orchestrator testet zu Sitzungsbeginn einmal: `npm install`? `npm test`? Dev-Server + Supabase-Verbindung? Playwright? Was fehlschlägt, läuft im Rückfall über einen CI-Test-Läufer oder über Vercel-Preview-Deployments (Browser-Tests gegen die Preview-URL statt localhost) — nicht über dich. Werkzeugversionen werden dabei festgeschrieben. Das Ergebnis der Probe hält er in `features/WELLE.md` fest.

**Wann welcher Modus:** B ist der Standard, wenn du aktiv dabei bist — direkter Dialog, keine Botenrolle. A (Claude Code im Terminal) bleibt für lange autonome Läufe ohne dich und als Rückfallebene. Beide nutzen dieselben Dateien (Specs, INDEX, WELLE) — ein Wechsel ist jederzeit verlustfrei möglich, weil der Stand in Dateien lebt, nicht im Chat.

**Modell im Modus B:** Orchestrator auf **Opus** (Alltag). Fable nur als Quality-Auditor und für Systemänderungen/Eskalationen — so bleiben die Fable-Credits geschont.

---

## Die Kernaussagen auf einen Blick

```
1. Gleiche Disziplin wie bisher — aber Bautrupp statt Staffellauf.
2. Qualität vor Sparsamkeit: Opus/Fable baut Kritisches, Sonnet testet,
   Haiku nur Fließband. Schleifen sind teurer als starke Modelle.
3. Parallel nur, was nachweislich unabhängig ist (3-Fragen-Test);
   Nahtstellen werden vorab als Vertrag fixiert.
4. Max. 3 Builder (Regler in CLAUDE.md), Integration in Risiko-Reihenfolge
   mit Prüfung nach jedem Merge.
5. Stufe A (Sonnet klickt) entdeckt, Stufe B (Playwright) bewahrt —
   das Bau-Modell testet nie selbst.
6. Du: Start Mx (Plan freigeben), Abnahme Mx (Ergebnis abnehmen) —
   keine mechanischen Handgriffe. Wellen-Prüfungen macht der PM.
   Reißleinen greifen automatisch.
7. Neue Requirements im Paket-Metadaten-Format (§3.2) — dann kann
   das System sie direkt verteilen.
```

---

## Glossar

- **Orchestrator (Bauleiter)** — die Rolle, die Arbeit zerlegt, an Builder verteilt, den Fortschritt überwacht und Ergebnisse zusammenführen lässt.
- **Builder** — ein Unter-Agent, der genau ein Arbeitspaket in seiner eigenen Arbeitskopie baut (Frontend- oder Backend-Builder).
- **Worktree (Arbeitskopie)** — eine separate, vollständige Kopie des Projekt-Codes, in der ein Builder arbeiten kann, ohne anderen ins Gehege zu kommen. Git (die Versionsverwaltung) kann mehrere davon parallel führen und später wieder vereinen.
- **Welle** — ein Satz von Arbeitspaketen, die gleichzeitig gebaut werden, plus deren Integration.
- **Arbeitspaket (Paket)** — eine in sich abgeschlossene, testbare Arbeitseinheit im Format von §3.2. Kleiner als ein Feature oder gleich groß, nie größer.
- **Nahtstellen-Vertrag** — die vorab schriftlich fixierte Vereinbarung, wie zwei parallel gebaute Teile ineinandergreifen (z. B. welche Felder eine Schnittstelle liefert).
- **Integrator** — der Unter-Agent, der die Ergebnisse einer Welle zusammenführt, Konflikte auflöst und die Nahtstellen prüft.
- **Merge / Merge-Konflikt** — das Zusammenführen zweier Arbeitskopien; ein Konflikt entsteht, wenn beide dieselbe Stelle geändert haben.
- **Stufe A / Stufe B** — die zwei Test-Ebenen: explorativer Klick-Test durch ein günstiges Modell (A) und dauerhaftes, kostenloses Playwright-Testnetz (B).
- **Playwright** — ein Werkzeug, das den Browser automatisch fernsteuert und Klickpfade ohne KI-Beteiligung nachspielt.
- **Headless** — ein Browser-Lauf ohne sichtbares Fenster, für automatische Tests.
- **Start Mx / Abnahme Mx** — deine zwei Entscheidungen je Meilenstein: Arbeitsplan und Abnahme. **Wellen-Prüfung** — Freigabe und Abschluss einer Welle durch den PM (früher „Tor 1 / Tor 2" je Welle).
- **Reißleine** — eine feste Regel, die eine erkennbare Fehlentwicklung automatisch stoppt (z. B. keine dritte Reparaturrunde).
- **Typecheck** — die automatische Typ-Prüfung des Codes (`tsc --noEmit`); läuft in der Sandbox und in CI.
- **Sandbox** — die abgeschottete Linux-Umgebung, in der Agenten Befehle ausführen können; was sie nicht erreicht, läuft über Werkzeuge (Datenbank-Zugang, CI-Läufer), nicht über dich.
- **Token / Guthaben** — die Verbrauchseinheit der KI-Modelle; dein Budget wird pro Woche verbraucht.
- **Fable / Opus / Sonnet / Haiku** — die Modellfamilie, von stärkstem zu günstigstem. Fable orchestriert, Opus baut Kritisches, Sonnet testet und baut Isoliertes, Haiku macht Fließbandarbeit.
