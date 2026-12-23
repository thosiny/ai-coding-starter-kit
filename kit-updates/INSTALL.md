# Kit-Updates — Installationsblöcke (Agentensystem)

> **Was ist das?** Staging-Ordner des Kits für Agentensystem-Bausteine, installationsfertig.
> **Warum hier und nicht direkt in `.claude/`?** Der `.claude/`-Ordner ist in Cowork-Sitzungen
> schreibgeschützt. Das Kopieren ist bewusst ein Mensch-Handgriff (wie Commits und Migrationen).
> **Verfahren:** Baustein hier ablegen → cp-Block in `.claude/` ausführen lassen → Cowork neu starten.
> Kit-Änderungen gehören immer in BEIDE Orte: Projekt (`docs/agenten-bausteine/`) und Kit (dieser Ordner).
>
> **Aufbau jedes Blocks (verbindlich seit v2.9):** Erst der **Prüfsatz**, dann der Kopierblock,
> dann das erwartete Ergebnis. *Warum in dieser Reihenfolge:* Der Prüfsatz sagt, **ob** der Schritt
> überhaupt nötig ist — steht er hinter dem Kopierblock, kopiert man erst und prüft dann.
> **Und die Grundregel dahinter:** Eine Änderung an einer Vorlage ist **erst erledigt, wenn
> `.claude/` sie trägt.** Ein geschriebener Baustein ist keine installierte Regel — genau wie eine
> Prompt-Regel keine Sperre ist. Wer eine Änderung als „behoben" meldet, hat vorher die
> **installierte** Datei geprüft, nicht die Vorlage.
>
> **Empfohlener Abgleich zu Sitzungsbeginn** (deterministisch, kostenlos, findet Abweichungen,
> bevor ein Mensch sie findet):
> ```bash
> for f in .claude/rules/*.md; do diff -q "kit-updates/rules-$(basename $f)" "$f" >/dev/null 2>&1 || echo "ABWEICHUNG: $f"; done
> ```

## v3.11 (installiert 23.12.2026 durch Claude): Testsitzung mit dem Menschen (T13) · Kit-Abgleich

**Was:** acht Punkte aus `proposals/2026-12-23-kit-update-testsitzung.md`, freigegeben 23.12.2026 19:05.
- **T13:** kein Test durch den Menschen ohne freigegebene Anforderung, freigegebenes Soll und bestandene Vorabprüfung; durchgesetzt von `scripts/kit-checks/testsitzung_bereit.py`.
- **T8:** Learning und Ziel im Repo sind Pflicht je nicht bestandenem Fall. Testfall-Vorlage ergänzt.
- `/test` ist der einzige Weg zu einem Test; `/product-manager` verweist dorthin.
- `/handover` prüft beim Sitzungsstart den Kit-Stand (`scripts/kit-checks/kit_abgleich.py`, Version in `.claude/KIT_VERSION`, gewollte Unterschiede in `docs/Kit-Abweichungen.md`).
- Profil `dialog`: neue Regeldatei `dialog-bewertung.md` (DB1 Natürlichkeit als Grundbedingung, DB2 Vergleich zweier Ansätze, in Erprobung).

**Prüfsatz:** `for t in scripts/kit-checks/tests/test_*.py; do python3 $t; done` → alle OK; `cat .claude/KIT_VERSION` → `3.11`.

**Folgen für laufende Projekte:** Zeile `Profile: …` in der `CLAUDE.md` eintragen, Dateien übertragen, bis `kit_abgleich.py` keinen Punkt mehr meldet.

## v3.10 (installiert 19.12.2026 durch Claude): Profile `dialog` und `voice` · Python-Prüfung

**Worum es hier geht:**
| Kürzel | Klartext-Name | Was du damit tust |
|---|---|---|
| Profil | Zusatz-Regelwerk für eine Art von Anwendung (z. B. Gespräche, Telefon), das ein Projekt bewusst einschaltet | nichts — der PM schlägt die Profile beim Projektstart vor |
| S5/S6, MK1–MK4 | neue Sprachregeln („Hören vor Sprechen", deterministische Nachbearbeitung) und Mehrkanal-Regeln | nichts |

**Was:** Strukturprüfung des Kerns und Voice-/Dialog-Inhalte aus `proposals/2026-12-19-kit-update.md` (freigegeben 19.12.2026 14:42).
- Neu `profiles/dialog/` (D1–D14, Mehrkanal-Regeln MK1–MK4, Dialog-Entwurf, Verhaltens-Eval) und `profiles/voice/` (S1–S6 mit Belegstand, „Bekannte Fallen", voice-agent-dev, voice-tester, Voice-Vorgehensmodell, ruff-Vorlage, CI-Job-Vorlage). Je Profil `PROFIL.md` mit Zielorten im Projekt.
- Kern entkoppelt: Dialog-/Voice-Verweise im Kern sind bedingt („nur mit Profil …"); Projekte tragen in ihrer `CLAUDE.md` eine Zeile `Profile: …`; `/scaffold` und `/kit-update` kopieren die Profil-Dateien an ihre Zielorte.
- Teststufen bei Sprache heißen Text-Test / Anrufer-Test / Echter Anruf; Befundklasse „Grenze Spracherkennung".
- Kern-Grundsatz „Lücke melden, nie füllen" in `rules/general.md` (D14-Verweise im Kern damit auch ohne Profil definiert).
- Typprüf-Hook prüft auch Python (`uv run mypy`, wo `[tool.mypy]` konfiguriert ist).

**Prüfsatz:** `ls .claude/rules .claude/agents | grep -c "dialog\|voice"` → `0`; `python3 .claude/hooks/tests/test_hooks.py` → OK (21 Tests).

**Folgen für laufende Projekte:** Beim Übertragen in ein Projekt mit Gesprächen zuerst die Zeile `Profile: dialog, voice` in dessen `CLAUDE.md`, dann die Profil-Dateien an die Zielorte aus `PROFIL.md` — die Dateien liegen dort dann am gewohnten Ort.

## v3.9 (installiert 19.12.2026 durch Claude): Entscheidungspaket · Research-first · Gate-Begriffe · Parallelbetrieb · Nachweis-Vorprüfung · Web-Lint

**Worum es hier geht:**
| Kürzel | Klartext-Name | Was du damit tust |
|---|---|---|
| Start Mx / Abnahme Mx / POC-Gate | deine zwei Entscheidungen je Meilenstein und das Phasen-Gate („Tor" gibt es nicht mehr) | wie bisher entscheiden |
| E1…En | nummerierte Entscheidungen im Entscheidungspaket | „alle übernehmen" oder Abweichung nennen |
| V1–V3 | deine Vorgaben vom 19.12.: Entscheidungspaket, du suchst nichts selbst, erst recherchieren | nichts |

**Was:** Teil 2–5 der Vorschlagsliste `proposals/2026-12-19-kit-update.md` (Kern), freigegeben 19.12.2026 14:42; Anlagen A–C mit Belegen.
- **V1** Entscheidungspaket bei Start Mx (E1…En, Prüfbudget-Rahmen je Checkpoint, Folgeaktionen wörtlich, volle Umsetzungsbefugnis, Einwegtür-Liste, Rückfragen-Zähler Ziel 0) — `/product-manager`, `docs/templates/Entscheidungsvorlage-Template.md`, Vorgehensmodell §8.
- **V2** du suchst nichts selbst (Connector → Chrome → erst dann du; Dritte bekommen eine fertige Nachricht) — `rules/kommunikation.md` K4, PM-Skill.
- **V3** Research-first: neuer Skill `/research`, Agent `synthesis-moderator`, Vorlagen Research-Auftrag (überarbeitet) und Synthese-Bericht mit Übernehmen-oder-Bauen-Tabelle; Auslöser Projekt-/Epic-Start, Neuland, dritte gleiche Befundklasse.
- Gate-Begriffe überall (B2), Git-Hoheit der Agenten überall (B1), Regeln für mehrere Stränge auf einem Repo inkl. Versionsvergabe durch den Integrator (B4/K-T1/F11), Bereitstellung gilt erst, wenn live bestätigt (B5), Budget und Dienste mit Hochrechnung durch Claude (B9/F1), gestufter Prüfablauf (B8/F3), zentraler Bug-Tracker (B21), Architektur nur nach Alternativenvergleich + ADR, kein Lock-in (B22/E10), neuer Skill `/handover` (B14), Kommunikationsregeln K3 („Einschätzung Claude", Entscheidungslog) und K4.
- Neue Vorlagen: Entscheidungsvorlage, Synthese-Bericht, ADR, Mensch-Aufgaben, Budget-und-Dienste, Meilensteine, Bug-Tracker, Bauplan-Template.html (ersetzt `docs/Bauplan-Beispiel.html`); `docs/Kuerzel-Legende.md` neu.
- **B3** `scripts/kit-checks/nachweis_vorpruefung.py` läuft vor jeder Regelprüfung (26 Tests inkl. absichtlich roter Gegenproben; Probelauf am POC M7: 58 Befunde derselben Arten wie die M7-Regelprüfung).
- **C5** Web-Lint repariert: `next lint` existiert in Next 16.1.1 nicht mehr → ESLint 9 Flat Config `eslint.config.mjs`, `npm run check` (Lint, Typprüfung, Test, Build); CI-Vorlage `.github/workflows/ci.yml`; Bereitstellungs-Vorlage `scripts/kit-checks/deploy_nach_gruener_ci.sh` (nur hinter grüner CI, Live-Versionsprüfung). `package-lock.json` synchron.

**Prüfsatz:**
```bash
python3 .claude/hooks/tests/test_hooks.py && python3 -m unittest discover -s scripts/kit-checks/tests && npm run check
grep -rn "Tor [12D]" .claude docs CLAUDE.md | grep -v "früher"
```
**Erwartet:** alle Tests OK, Build fertig; der zweite Befehl zeigt nur die zwei Zeilen der Spalte „früher" in `docs/Agenten-Vorgehensmodell.md` §3.

**Hinweis zur Einordnung (Einschätzung Claude):** Viele Punkte dieses Laufs sind Agenten-Lehren aus nur einem Projekt. Sie stehen im Kern, weil du die Liste ausdrücklich freigegeben hast; die neue Regel „zweiter Beleg vor dem Kern" (E8) gilt ab dem nächsten Lauf.

**Folgen für laufende Projekte:** Übernahme ins POC-Repo erfolgt als eigener, angekündigter Schritt (lesende Teile zuerst; Hooks erst nach Abnahme M7).

## v3.8 (installiert 19.12.2026 durch Claude): Hooks erzwingen die Guardrails · Silent-Failure-Hunter · doppelte Prüfung · pass^k

**Worum es hier geht:**
| Kürzel | Klartext-Name | Was du damit tust |
|---|---|---|
| Hook | automatische Prüfung, die bei jedem Arbeitsschritt eines Agenten mitläuft und ihn stoppen kann | nichts — läuft von selbst |
| pass^k | ein Verhaltens-Test gilt nur als bestanden, wenn er in **allen** k Läufen besteht | nichts — steht künftig in jedem Eval-Bericht |
| ECC | „Everything Claude Code", fremdes Open-Source-Kit, Quelle der Ideen | nichts |

**Was:** Umsetzung der Vorschläge 1–6 aus `kit-updates/proposals/2026-12-14-kit-update-ecc.md` (freigegeben 19.12.2026):
1. `.claude/hooks/config-protection.py` — sperrt das Abschwächen von Lint-, Format- und Typprüf-Einstellungen; Freigabe nur über eine datierte Zeile in `docs/Freigaben-Konfig.md` nach deinem Ja.
2. `.claude/hooks/typecheck-on-stop.py` — Typprüfung am Ende jedes Arbeitszugs; nach 2 erfolglosen Versuchen Reißleine (Eskalation statt Endlosschleife); meldet laut, wenn die Prüfung gar nicht laufen konnte.
3. `.claude/hooks/pre-commit-check.py` — kein Commit mit Geheimnissen, Debug-Ausgaben oder falschem Nachrichtenformat.
4. `.claude/agents/silent-failure-hunter.md` (sonnet) — sucht verschluckte Fehler und verdeckende Ersatzwerte (D14 im Code); läuft vor jedem Quality-Audit.
5. Doppelte Prüfung bei „Abnahme Mx" und POC-Gate: zwei Quality-Auditoren ohne gemeinsamen Kontext, beide müssen bestehen (`/orchestrate` Schritt 9, `/product-manager`, `/test`).
6. pass^k in `docs/templates/Verhaltens-Eval-Template.md`, `rules/testen.md` T7 und `/orchestrate`.
Dazu: Hooks in `.claude/settings.json` eingetragen, Wächter-Tests `.claude/hooks/tests/test_hooks.py` (15 Fälle, je Hook Sperrfall und Normalfall), Glossar ergänzt, `.claude/.cache/` in `.gitignore`.

**Prüfsatz:**
```bash
python3 .claude/hooks/tests/test_hooks.py && grep -c "hooks/" .claude/settings.json
```
**Erwartet:** `OK` (15 Tests) und mindestens `4`.

**Folgen für laufende Projekte:** Sobald ein Projekt v3.8 übernimmt, können Agenten an einer Sperre hängen bleiben und müssen die Ursache beheben statt die Prüfung zu umgehen — gewollt. Vor der Übernahme in ein Projekt mit Python-Teil: dort zusätzlich die Python-Prüfung ergänzen (siehe Kit-Update-Lauf 19.12.2026, Punkt „ruff").

## v3.7 (installiert 11.12.2026 durch Claude): Kit-Update — Erkenntnisse periodisch ins Kit

**Worum es hier geht:**
| Kürzel | Klartext-Name | Was du damit tust |
|---|---|---|
| `/kit-update` | Kit-Update — sammelt Neuerungen aus Projekten, Chats und gespeichertem Wissen, schlägt den Einbau vor und baut nach Freigabe ein | periodisch aufrufen; Vorschlagsliste freigeben |
| Kern / Profil | allgemeiner Teil des Kits / Teil für eine Anwendungsart (z. B. Gespräch, Sprache) | nichts — Zielstruktur, die der Skill schrittweise herstellt |

**Was:** Neuer Skill `.claude/skills/kit-update/` (SKILL.md + 4 Vorlagen). Sammelt aus drei Quellen, ordnet jede
Erkenntnis Kern / Profil / Projekt zu, prüft den Kern auf anwendungsspezifische Inhalte, legt eine
Vorschlagsliste unter `kit-updates/proposals/` vor und baut nach deiner Freigabe ein (inkl. Commit und Push).
Die Zielstruktur „Kern + Profile" ist in `references/kern-und-profile.md` beschrieben; der erste Lauf
schlägt die Verschiebung von Dialog- und Sprachregeln in `profiles/` vor.

**Prüfsatz:**
```bash
cd ~/Desktop/ai-coding-starter-kit
test -f .claude/skills/kit-update/SKILL.md && echo "installiert" || echo "FEHLT"
```

## v3.6 (installiert 10.12.2026 durch Claude): Product Manager — Eigentümer einer Bauphase

**Worum es hier geht:**
| Kürzel | Klartext-Name | Was du damit tust |
|---|---|---|
| `/product-manager` | Product Manager — plant, steuert und berichtet eine ganze Phase | aufrufen mit `M0`, `M1` …; Arbeitsplan freigeben, Abschlussbericht lesen |

**Was:** Neue Rolle über dem Orchestrator. Du bist nur noch Auftraggeber: Freigabe des Arbeitsplans
(Gate 1) am Phasenanfang, Entscheidung am Meilenstein-Gate am Ende. Dazwischen steuert der Product
Manager alle Agenten selbst und meldet sich nur bei Eskalationen. Am Ende: Soll-Ist-Bericht mit Deltas.
Dateien: `.claude/skills/product-manager/` (SKILL.md + zwei Vorlagen), `/build` verweist darauf, `CLAUDE.md` ergänzt.
Ergänzt 10.12.2026: Fortschrittsanzeige mit Haken, 25-%-Zeitschwelle, Planänderungen, Welle 0 (Tool-Setup), Team-Aufstellung, Abhängigkeitstabelle mit kritischem Pfad, `docs/Glossar.md`.

**Prüfsatz:**
```bash
cd ~/Desktop/ai-coding-starter-kit
test -f .claude/skills/product-manager/SKILL.md && echo "installiert" || echo "FEHLT"
```

---

## v3.5 (installiert 10.12.2026 durch Claude): Fünf Eingänge — requirements · design · architecture · build · test

**Worum es hier geht (Kürzel in diesem Abschnitt):**

| Kürzel | Klartext-Name | Was du damit tun sollst |
|---|---|---|
| `/requirements` | alles zum WAS: Ziele, Epics, Features, Stories, Abnahmekriterien | ab jetzt dein Eingang für Anforderungen |
| `/design` | alles, wie es aussieht oder klingt: Bildschirme, Gesprächsentwurf, Stimme | Eingang für Design |
| `/architecture` | alle technischen Grundsatzfragen, ohne Frontend/Backend unterscheiden zu müssen | Eingang für Architektur |
| `/build` | Bauen: der Bauleiter verteilt selbst an Frontend-, Backend- oder Sprach-Agent | Eingang für Bauen |
| `/test` | Testen und Messen, inkl. Sprach-Tests und Gate-V-Bericht | Eingang für Tests |
| `voice-agent-dev`, `voice-tester` | zwei neue Unter-Agenten mit fest hinterlegtem Modell (Opus bzw. Sonnet) | nichts |

**Was:** Statt vieler kleiner Skills rufst du nur noch fünf Eingänge auf; jeder Eingang entscheidet
selbst, welchen bisherigen Skill oder Unter-Agenten er nutzt. Die bisherigen Skills bleiben als
Bausteine erhalten. `/architecture` behält seinen Namen und bekommt den Eingangs-Abschnitt.

**Commit-Hinweis:** eigener Commit nach v3.4.

**Prüfsatz zuerst** — ist der Schritt überhaupt nötig?

```bash
cd ~/Desktop/ai-coding-starter-kit
test -f .claude/skills/build/SKILL.md && echo "schon installiert" || echo "FEHLT — Kopierblock ausführen"
```

```bash
cd ~/Desktop/ai-coding-starter-kit
for s in requirements design build test architecture; do mkdir -p .claude/skills/$s; cp kit-updates/skills/$s/SKILL.md .claude/skills/$s/SKILL.md; done
cp kit-updates/agents/voice-agent-dev.md .claude/agents/voice-agent-dev.md
cp kit-updates/agents/voice-tester.md    .claude/agents/voice-tester.md
ls .claude/skills | tr '\n' ' '; echo; grep -h "^model:" .claude/agents/voice-*.md
```

**Das solltest du sehen:** in der Skill-Liste `build design requirements test` (neben den bisherigen),
darunter zwei Zeilen `model: opus` und `model: sonnet`. Danach neu starten.

---

## v3.4 (installiert 10.12.2026 durch Claude): Voice-Erweiterung des Vorgehensmodells

**Worum es hier geht (Kürzel in diesem Abschnitt):**

| Kürzel | Klartext-Name | Was du damit tun sollst |
|---|---|---|
| Voice-Erweiterung | Ergänzung zu Vorgehensmodell + Tech-Stack-Blueprint für Sprach-Agenten | **Kopierblock unten ausführen** |
| Tor V | „Validierungs-Entscheidung" — gemessenes Go/No-Go am Ende jedes Prüf-Meilensteins | nichts — kommt im Bauplan vor |
| V1/V2/V3 | drei Sprach-Teststufen: Text-Simulation, simulierte Anrufer, echte Anrufe | nichts — Hypothese, im POC erprobt |
| `/init` Mode B | Init aus einem vorhandenen Dokument statt Interview | nichts |

**Was:** Schließt fünf Lücken aus der Prüfung vom 10.12.2026: Init aus Bestandsdokument, zweite
Laufzeit (Python-Sprach-Agent) im Stack, Sprach-Teststufen, Tor V, Bauplan mit Meilensteinen.
Neue Datei `docs/Voice-Erweiterung-Vorgehensmodell.md` und ein ergänzter `/init`-Skill (Mode B).

**Commit-Hinweis:** eigener Commit nach v3.3.

**Prüfsatz zuerst** — ist der Schritt überhaupt nötig?

```bash
cd ~/Desktop/ai-coding-starter-kit
grep -q "Mode B" .claude/skills/init/SKILL.md && echo "schon installiert" || echo "FEHLT — Kopierblock ausführen"
```

```bash
cd ~/Desktop/ai-coding-starter-kit
cp kit-updates/Voice-Erweiterung-Vorgehensmodell.md docs/Voice-Erweiterung-Vorgehensmodell.md
cp kit-updates/skills/init/SKILL.md                 .claude/skills/init/SKILL.md
grep -c "Mode B" .claude/skills/init/SKILL.md
```

**Das solltest du sehen:** beim Prüfsatz zuerst „FEHLT", nach dem Kopieren die Zahl **1**. Danach neu starten.

---

## v3.3 (installiert, geprüft 10.12.2026): Sprachregeln S1–S4 — Ergänzung zu dialog.md, noch unbewiesen

**Worum es hier geht (Kürzel in diesem Abschnitt):**

| Kürzel | Klartext-Name | Was du damit tun sollst |
|---|---|---|
| `dialog-voice.md` | die Regeln für **gesprochene** Gespräche, als Ergänzung zu `dialog.md` | **Kopierblock unten ausführen** |
| S1–S4 | vier neue Regeln nur für Sprache (nie Stille, gehört = wahr, Server normalisiert Zahlen, Sprache ist Zustand) | nichts — sie werden im Voice-Agent-POC geprüft |
| D1–D14 | die bestehenden Dialogregeln aus dem Text-Chat | nichts — sie bleiben unverändert in `dialog.md` |

**Was:** Eine neue Regeldatei `.claude/rules/dialog-voice.md`. Sie **ergänzt** `dialog.md` und
ersetzt nichts: Teil 1 sagt je Regel D1–D14, ob sie für Sprache direkt, anders oder nur nach Test
gilt; Teil 2 bringt vier Regeln, die es nur bei Sprache braucht.

**Wichtig:** Die Datei ist **v0.1 — Hypothesen**. D1–D14 sind im Text-Chat belegt, für Sprache ist
**keine** Regel bewiesen. Der Quality-Auditor meldet Verstöße bis v1.0 nur als Hinweis, nicht als
FAIL. Nach dem Voice-Agent-POC werden die Regeln belegt oder gestrichen.

**Voraussetzung:** v3.2 (D14) installiert — `dialog-voice.md` verweist auf D1–D14.

**Commit-Hinweis:** eigener Commit nach v3.2.

**Prüfsatz zuerst** — ist der Schritt überhaupt nötig?

```bash
cd ~/Desktop/ai-coding-starter-kit
test -f .claude/rules/dialog-voice.md && echo "schon installiert" || echo "FEHLT — Kopierblock ausführen"
```

```bash
cd ~/Desktop/ai-coding-starter-kit
cp kit-updates/rules-dialog-voice.md .claude/rules/dialog-voice.md
head -1 .claude/rules/dialog-voice.md
```

**Das solltest du sehen:** beim Prüfsatz zuerst „FEHLT", nach dem Kopieren die Zeile
„Dialogregeln Sprache S1–S4 und Übertragung D1–D14 (v0.1 — Hypothesen, noch nicht bewiesen)".
Danach neu starten.

---

## v3.2 (installiert, geprüft 10.12.2026): D14 — eine Lücke wird gemeldet, nie stillschweigend gefüllt

**Worum es hier geht (Kürzel in diesem Abschnitt):**

| Kürzel | Klartext-Name | Was du damit tun sollst |
|---|---|---|
| **D14** | „Wenn etwas nicht zusammenpasst, meldet das System es — es füllt die Lücke nicht leise mit etwas Plausiblem auf" | **Kopierblock unten ausführen** |
| `dialog.md` | die Regeldatei für geführte Gespräche, jetzt D1–D14 (v1.1) | wird überschrieben, Dateiname bleibt |
| BUG-45 / BUG-53 / BUG-54 | die drei bekannten Fälle stiller Auffüllung | nichts — sie sind die Begründung |

**Was:** Am 13.08.2026 trat der **vierte** belegte Fall auf: Der Einrichtungs-Assistent schrieb
einen kompletten Prozessrahmen selbst — 8 Kategorien, 10 Prozessgruppen, null Unterprozesse,
deutsche Namen, eigene Beschreibungen — und benutzte die vorhandenen Vorlagen nicht einmal.
Gemeldet wurde es von einer Sperre **bei Schritt 10**, nicht bei Schritt 3, wo der Rahmen entstand.

**Ursache, allgemein:** Es gab keine Regel, die den Umgang mit einer *Lücke* vorschreibt. D2 regelt,
woran ein Schritt endet; D9 regelt, wie eine Sperre irren kann. **Keine der beiden regelt den Moment
davor** — in dem noch gar keine Sperre nötig wäre, weil das System die Lücke bereits selbst
zugeschüttet hat. D14 schließt diese Lücke: leer plus Befund, nie plausibel plus Schweigen; jede
abgelegte Zeile trägt ihre Herkunft; die Prüfung sitzt an der Eingangsschwelle des Schrittes, in
dem die Lücke entsteht.

**Der Satz dazu:** *Eine fehlende Beschreibung sieht man. Eine falsche glaubt man.*

**Commit-Hinweis:** eigener Commit nach v3.1.

**Prüfsatz zuerst** — ist der Schritt überhaupt nötig?

```bash
cd ~/Desktop/ai-coding-starter-kit
grep -q "D14" .claude/rules/dialog.md && echo "schon installiert" || echo "FEHLT — Kopierblock ausfuehren"
```

```bash
cd ~/Desktop/ai-coding-starter-kit
cp kit-updates/rules-dialog.md .claude/rules/dialog.md
grep -c "^### D" .claude/rules/dialog.md
```

**Das solltest du sehen:** beim Prüfsatz zuerst „FEHLT", nach dem Kopieren die Zahl **15**
(D1–D14 plus den Abschnitt „Durchsetzung"). Der Kopf der Datei muss jetzt
„Dialogregeln D1–D14 (v1.1 — verbindlich)" lauten. Danach Cowork neu starten.

---

## v3.0 — Dialogregeln D1–D13: zielgeführte Gespräche (installiert, geprüft 10.12.2026)

**Worum es hier geht:**
- **Dialogregeln D1–D13** — neue Regeldatei `.claude/rules/dialog.md`. Gilt für jedes Gespräch, das eine Anwendung mit einem Menschen führt und das ein Ergebnis liefern muss (Einrichtungs-Assistent, Interview, geführte Prüfung).
- **Dialog-Entwurf** — neue Vorlage `docs/templates/Dialog-Entwurf-Template.md`. Wird **vor** dem Bau eines Gesprächs ausgefüllt.

**Was:** In einem realen Projekt wurde ein zielgeführtes Gespräch von null aufgebaut. Innerhalb von
zwei Tagen blieb der Ablauf **siebenmal** stehen, ohne dass Code oder Prompt sich geändert hatten.
Jeder Fehler wurde einzeln gefunden und einzeln behoben — und der folgende war jedes Mal die
nächste Schale derselben Zwiebel.

**Ursache: Es gab keine Schicht, in die die Antworten gehört hätten.** Ein zielgeführtes Gespräch
hat drei — *Zustand* (was ist wahr), *Politik* (was ist jetzt fällig), *Sprache* (wie sage ich es).
Zustand und Sprache hatten einen Ort im Code, die Politik steckte im Prompt. **Jeder der sieben
Fehler war ein Politik-Fehler, und jeder wurde in der Sprache repariert** — mit einem weiteren
Satz im Prompt, der bei jedem Zug erneut bezahlt wird und der beim nächsten Mal wieder nicht griff.

D1–D13 geben der mittleren Schicht einen Ort und eine Vorschrift. Die wertvollsten Regeln sind
**D6** (Arbeit und Abschluss sind zwei Ressourcen — je mehr ein Zug leistet, desto sicherer endet
er stumm), **D5** (ein Auftragstext sagt nie, was zu unterlassen ist — Verbote werden befolgt,
indem das Verbotene entfällt) und **D8** (die letzte Sicherung darf nicht selbst von einem
Modellaufruf abhängen).

Die Vorlage ist die Durchsetzung: Ohne ausgefüllten Dialog-Entwurf ist ein Gespräch nicht baureif.
Ihr wichtigstes Feld ist eine Spalte — *„Woran erkennt der Server, dass dieser Schritt erledigt
ist?"*. Steht dort „das Modell sagt, dass es fertig ist", ist der Schritt nicht gebaut, sondern
gehofft.

**Verhältnis zu den bestehenden Regeln:** D1–D13 ergänzen T1–T11 (Testen) und K1/K2
(Kommunikation), sie ersetzen nichts. D13 ist die Dialog-Fassung der Vorrangregel „Sperre im Code
statt Regel im Prompt".

**Commit-Hinweis:** eigener Commit nach v2.9.

**Prüfsatz zuerst** — ist der Schritt überhaupt nötig?

```bash
cd ~/Desktop/ai-coding-starter-kit
test -f .claude/rules/dialog.md && echo "schon installiert" || echo "FEHLT — Kopierblock ausführen"
```

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p .claude/rules docs/templates
cp kit-updates/rules-dialog.md              .claude/rules/dialog.md
cp kit-updates/Dialog-Entwurf-Template.md   docs/templates/Dialog-Entwurf-Template.md
ls .claude/rules docs/templates
```

**Das solltest du sehen:** unter `.claude/rules` neu `dialog.md`, unter `docs/templates` neu
`Dialog-Entwurf-Template.md`. Danach neu starten.

**Achtung — offene Altlast:** `.claude/rules/testen.md` fehlt im Kit bis heute, obwohl v2.8 und
v2.9 sie verlangen. Der Kopierblock wurde im Projekt ausgeführt, im Kit nie. **Jedes neue Projekt
aus diesem Kit startet dadurch ohne die Testregeln.** Mit erledigen:
```bash
cp kit-updates/rules-testen.md .claude/rules/testen.md
```

## v2.9 — Kosten-Kompendium: ein Gedächtnis für Betriebskosten (installiert, geprüft 10.12.2026)

**Was:** Eine neue Vorlage `docs/templates/Kosten-Kompendium-Template.md` plus eine Korrektur an
`rules/testen.md`. Sobald eine Anwendung ein KI-Modell im Betrieb aufruft, entstehen laufende
Kosten — und das Wissen darüber verteilt sich sonst auf Chatverläufe, die verloren gehen.

Das Kompendium ist das **Gedächtnis** (Zahlen, Messstand, entschiedene Fragen, gemachte
Messfehler); Testregel **T11** bleibt die **Vorschrift** (wie gemessen und gemeldet wird).
**Zahlen stehen nur im Kompendium** — die Messstand-Tabelle wurde deshalb aus `testen.md`
entfernt. *In einem realen Projekt stand sie zwei Tage lang an beiden Orten; genau die
Doppelpflege, die diese Regeln sonst überall verhindern.*

Der wertvollste Teil der Vorlage ist **Abschnitt 5: die sieben Messfehler**, die bei einer
KI-Kostenmessung erfahrungsgemäß jeder macht — darunter „Vorhalt genutzt" falsch definiert
(meldet einen Kostenanstieg als Erfolg), API-Aufrufe als getippte Nachrichten gemeldet (76 %
Abweichung), und gegen einen Zwischenstand statt gegen den Ausgangszustand gerechnet.
Ebenfalls neu: die **Trennung Betriebs- gegen Entwicklungskosten** und der Hinweis, dass ein
Messstand aus der Entwicklung eine **Untergrenze** ist, keine Vorhersage — Testende klicken
zügig, echte Nutzer machen Pausen und erzeugen mehr Kaltstarts.

**Commit-Hinweis:** eigener Commit nach v2.8.

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p .claude/rules docs/templates
cp kit-updates/rules-testen.md                  .claude/rules/testen.md
cp kit-updates/Kosten-Kompendium-Template.md    docs/templates/Kosten-Kompendium-Template.md
ls .claude/rules docs/templates
```

**Das solltest du sehen:** unter `docs/templates` neu `Kosten-Kompendium-Template.md`.
Danach neu starten. Ein neues Projekt legt daraus `docs/Kosten-Kompendium.md` an, sobald der
erste Modellaufruf im Betrieb erfolgt — nicht später.

## v2.8 — Teststruktur: Testplan-Pflicht, Maschine-vor-Mensch, Befundliste, Team-Ausweis (installiert, geprüft 10.12.2026)

**Was:** Eine neue verbindliche Regeldatei `.claude/rules/testen.md` (T1–T10), vier geschärfte Skills
und zwei neue Vorlagen. Die Testmethodik selbst ist unverändert die vom 21.07. — sie bekommt jetzt
**Prüfstellen**, weil sie ohne sie folgenlos blieb (Testpläne blieben leere Skelette, die Prüf-Skills
kannten die Vorlage nicht, niemand war verpflichtet, den Testumfang vorzuschlagen, und Anforderungen
aus Testrunden versickerten in Fließtext).

Kern:
**T1 Nummernkette** — Anforderung `REQ-` → Story `PROJ-x/PKT-n` → Testfall `TC-x-nn` → Fehler `BUG-xx`,
jeweils in einer maschinenlesbaren Pflichtzeile. Keine Story ohne Anforderungs-Bezug, kein Testfall ohne
Story-Bezug.
**T2 Abdeckungs-Report statt Extra-Dokument** — die Frage „ist alles umgesetzt und getestet?" wird auf
Zuruf aus den drei Quellen erzeugt; kein gepflegtes Story-Verzeichnis. Skript erst später, wenn die
Nummerndisziplin hält.
**T3 Testbereitstellung ist Bringschuld der Maschine** — vollständige URL, Zugang, Testdaten, sauberer
Ausgangszustand, Aufräumen durch den Orchestrator. Der Mensch schreibt kein SQL.
**T4 Teststrategie** — drei Stufen mit Kosten/Nutzen, der Mensch wählt.
**T5 Vorher-Abgleich** — Anforderungen und Stories vor dem Bau durchgehen; der Orchestrator muss
mindestens einen selbst gesehenen Schwachpunkt nennen.
**T6 Explorationsrunde** — freier Blick des Menschen; neue Anforderungen werden zu `REQ-` + Story,
Fehler zu `BUG-`. Keine „Feedback-Runde"-Prosablöcke mehr.
**T7 Maschine vor Mensch** — Voreinstellung M, jedes H begründet, plus Einmal-Regel.
**T8 Befunde und Nachweis** · **T9 Team-Ausweis** mit Begründungszwang bei sequenziellen Wellen ·
**T10 Zwei Spuren** — der Mensch verfeinert die nächsten Wellen, während gebaut wird.

Neue Vorlagen: `Testfaelle-Template.md` (ersetzt `Testskript-Template.md`), `Befundliste-Template.md`,
`Verhaltens-Eval-Template.md`. **Commit-Hinweis:** eigener Commit nach v2.7.

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p .claude/rules docs/templates
cp kit-updates/rules-testen.md                  .claude/rules/testen.md
cp kit-updates/skills/orchestrate/SKILL.md      .claude/skills/orchestrate/SKILL.md
cp kit-updates/skills/qa-explore/SKILL.md       .claude/skills/qa-explore/SKILL.md
cp kit-updates/skills/qa/SKILL.md               .claude/skills/qa/SKILL.md
cp kit-updates/write-spec-template.md           .claude/skills/write-spec/template.md
cp kit-updates/agents/quality-auditor.md        .claude/agents/quality-auditor.md
ls .claude/rules docs/templates
```

**Das solltest du sehen:** unter `.claude/rules` die Dateien `kommunikation.md` und neu `testen.md`;
unter `docs/templates` neu `Testfaelle-Template.md`, `Befundliste-Template.md` und
`Verhaltens-Eval-Template.md` (`Testskript-Template.md` bleibt nur als Wegweiser stehen).
Danach neu starten.
Zieldateiname bewusst **stabil** (`testen.md`, Version steht im Dateikopf) — künftige Updates
überschreiben dieselbe Datei.

## v2.7 — Bauplan-Landkarte + Story-Felder + Testskript (installiert, geprüft 10.12.2026)

**Was:** Drei Bausteine (Architektur-Notiz im Projekt: `docs/Architektur-Notiz-Bauplan-Requirements-Test-2026-07-21.md`):
Bauplan-Landkarte (HTML-Dashboard, lebende Ableitung aus `features/INDEX.md`), zwei neue Story-Pflichtfelder
(Erwarteter Mehrwert + Technische Anforderungen) und das Testskript-Template (story-basierte HITL-Tests).
Roter Faden: die User Story trägt funktionale + technische Anforderungen + Mehrwert und ist das Bindeglied
zurück zu den Anforderungen; der Mehrwert wird im HITL-Test abgehakt. **Commit-Hinweis:** eigener Commit,
Reihenfolge sauber trennen (v2.5 → Research-Agent → diese Runde; v2.4 separat).

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p docs/templates
cp kit-updates/write-spec-template.md    .claude/skills/write-spec/template.md
cp kit-updates/Testskript-Template.md    docs/templates/Testskript-Template.md
cp kit-updates/Bauplan-Beispiel.html     docs/Bauplan-Beispiel.html
ls .claude/skills/write-spec docs/templates
```

**Das solltest du sehen:** `template.md` in `.claude/skills/write-spec` und `Testskript-Template.md` in `docs/templates`.
Danach Cowork/Claude Code neu starten. `Bauplan-Beispiel.html` ist die Referenz-Optik; im echten Projekt heißt die
lebende Datei `docs/Bauplan.html` und wird vom Orchestrator gepflegt.

## v2.6 — Research-Agent (installiert, geprüft 10.12.2026)

**Was:** Neuer Bauzeit-Agent `researcher` für belegte Recherchen (Requirements-/Architektur-Design) +
Standard-Auftragstemplate. Arbeitet nur mit ausgefülltem Auftrag, zitiert mit Quelle+Datum+Link, trennt
belegt/Praxis/Meinung, meldet dünne Beleglage statt aufzufüllen, schreibt nur nach `docs/research/`.
Freigegeben per Architektur-Notiz 19.07.2026 (bpa-agent: `docs/Architektur-Notiz-Research-Agent-Adam-Komposition-2026-07-19.md`).
**Commit-Hinweis:** eigener Commit NACH dem v2.5-Commit; offene v2.4-Änderungen weiterhin nicht anfassen.

```bash
cd ~/Desktop/ai-coding-starter-kit
cp kit-updates/researcher.md .claude/agents/researcher.md
mkdir -p docs/templates
cp kit-updates/Research-Auftrag-Template.md docs/templates/Research-Auftrag-Template.md
ls .claude/agents
```

**Das solltest du sehen:** eine Liste mit 7 Dateien, darunter neu `researcher.md`.

## v2.5 — Kommunikationsregeln K1/K2 (installiert, geprüft 10.12.2026)

**Was:** Zwei verbindliche Regeln für ALLE Ausgaben des Agententeams an den Menschen —
**K1 Klartext-Pflicht** (nicht-technische Sprache, Fachbegriffe im selben Satz erklärt) und
**K2 Kürzel-Kopfzeile** (jede Nachricht mit Kürzeln beginnt mit einem „Worum es hier geht"-Block,
der jedes Kürzel erklärt). Die Regeln landen als auto-geladene Projektregel unter `.claude/rules/`,
damit sie für Orchestrator und Subagenten bindend sind. Interne Agent-zu-Agent-Kommunikation bleibt
technisch-kompakt (Tokenmodell R1–R7 unberührt).

**Voraussetzung v2.4: erfüllt.** Im Kit liegt v2.4 bereits direkt in `.claude/skills/orchestrate/SKILL.md`
(plus Doku-Dateien in `docs/`) — als offene, noch nicht committete Änderung. Im Projekt (bpa-agent) ist v2.4
installiert und per Dateivergleich verifiziert (18.07.2026). Der v2.4-Commit im Kit erfolgt separat und
NACH dem v2.5-Commit — nie vermischen.

```bash
cd ~/Desktop/ai-coding-starter-kit
mkdir -p .claude/rules
cp kit-updates/orchestrator-v2.5-kommunikationsregeln.md .claude/rules/kommunikation.md
ls .claude/rules
```

Zieldateiname bewusst **stabil** (`kommunikation.md`, Version steht im Dateikopf): künftige Updates überschreiben dieselbe Datei, statt dass sich versionierte Regeldateien ansammeln.

Danach Cowork/Claude Code komplett neu starten (Regeln werden beim Programmstart geladen).
`.claude/rules/` wird in Claude Code automatisch mitgeladen (verifiziert 18.07.2026); als Sicherheitsnetz für Cowork-Sitzungen steht zusätzlich ein Verweis in `CLAUDE.md` (Abschnitt „Kommunikation mit dem Menschen"). Bestehende Regeln bleiben unberührt.

**Begleitdatei (Projekt):** Die Kürzel-Legende `docs/Kuerzel-Legende.md` ist die Quelle für K2 —
kein neues Kürzel ohne Eintrag dort.

## Kit-Update-Läufe
| Datum | Stichtag (gesammelt ab) | Vorschlagsdatei | Version danach |
|---|---|---|---|
| 19.12.2026 | ECC v2.2.3 (Stand 19.11.2026) — fremde Quelle, kein Projekt-Stichtag | `proposals/2026-12-14-kit-update-ecc.md` (Nr. 1–6 eingebaut) | v3.8 |
| 19.12.2026 | voice-agent-poc (beide Stränge, Stand 19.12. 11:00) + Rückmeldungen beider PMs | `proposals/2026-12-19-kit-update.md` + Anlagen A–C | v3.9, v3.10 |
| 23.12.2026 | nur Thema Testsitzung, kein voller Ernte-Lauf (Stichtag bleibt 19.12.2026) | `proposals/2026-12-23-kit-update-testsitzung.md` | v3.11 |
