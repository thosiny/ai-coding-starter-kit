# ECC-Bewertung für den Voice-/Text-POC (nur Lesen, nichts ausgeführt)

Stand 19.12.2026. Geprüft: `/home/claude/ext/ecc` (72 Agenten, davon 39 `*reviewer*`/`*resolver*`) gegen `/home/claude/voice-agent-poc`.

## Kernaussage

ECC liefert **keinen** Skill für LiveKit, WebRTC, Gemini Live, Twilio/SIP oder Echtzeit-Audio. Die Suche nach `livekit|webrtc|twilio|gemini live` in `skills/` und `agents/` ergibt nur Zufallstreffer (`workspace-surface-audit`). `latency-critical-systems` ist ein 75-Zeilen-Text mit p50/p95/p99-Hinweisen und für Börsendaten geschrieben. Für den Voice-POC bringt er nichts, was `dialog-voice.md` (S1: Latenzbudget) und `evals/voice` nicht schon besser abdecken.

Der POC ist laut Befund außergewöhnlich diszipliniert gebaut:
- Typprüfung Python: `mypy strict` ist an (`agent/pyproject.toml:35-37`) und läuft in der CI (`.github/workflows/ci.yml:124`).
- Typprüfung Web: `tsc --noEmit` läuft in der CI (`ci.yml:52`).
- Datenbank: eine Wegwerf-Datenbank mit RLS-Skripten läuft in der CI (`ci.yml:135`).
- Fehlerbehandlung: Ausnahmen werden fast überall protokolliert (D14), nicht geschluckt.
- Hintergrundaufgaben: jede wird in einer Menge gehalten und mit `add_done_callback` entfernt.

Die Reviewer finden deshalb wenig *neue Fehlerklassen*. Echter Mehrwert liegt an drei Stellen, die der Kit-Stand heute nicht abdeckt:
1. Python-Lint (ruff).
2. Web-Lint.
3. RLS-Feinschliff.

## 1. Inventar der passenden ECC-Bausteine

Sprachprüfer und Fehlerbehebungs-Agenten, die zum Stack passen (alle `tools: Read, Grep, Glob, Bash`, Modell sonnet):

| ECC-Baustein | Zeilen | Passt zu | Inhalt in einem Satz |
|---|---|---|---|
| `agents/python-reviewer.md` | 107 | agent/ | Checkliste: Injection, nackte `except`, Typhinweise, veränderliche Default-Argumente, Nebenläufigkeit. Ruft `ruff`, `mypy`, `bandit` auf, falls vorhanden. |
| `agents/typescript-reviewer.md` | 124 | web/ | `any`, `as`-Casts, freie Promises, `JSON.parse` ohne try, `process.env` ungeprüft. Führt zuerst `npm run typecheck` aus. |
| `agents/react-reviewer.md` | 167 | web/ | Hook-Regeln, `exhaustive-deps`, Effekt ohne Aufräumen, Server-/Client-Grenze, Barrierefreiheit, `NEXT_PUBLIC_*`-Leaks. Meldet fehlendes `react-hooks`-Lint als HIGH. |
| `agents/database-reviewer.md` | 100 | supabase/ | RLS mit `(SELECT auth.uid())`, Indizes auf FK und Policy-Spalten, `GRANT ALL`, kurze Transaktionen, `SKIP LOCKED`. |
| `agents/build-error-resolver.md` | 123 | web/ | Behebt TypeScript-/Build-Fehler mit kleinstem Diff. |
| `agents/react-build-resolver.md` | 215 | web/ | Dasselbe für React/Next-Build. |
| `agents/security-reviewer.md` | 117 | beide | Allgemeine OWASP-Liste. |
| `agents/fastapi-reviewer.md` | 79 | – | Nicht anwendbar: Die Text-Laufzeit nutzt `aiohttp` (`web.Request` in `text_runtime/website.py:151`), nicht FastAPI. |
| `agents/rag-pipeline-reviewer.md` / `mle-reviewer.md` | 81 / 162 | – | Nicht anwendbar: kein RAG, kein Modelltraining. |
| `skills/python-patterns` | 751 | agent/ | Nachschlagewerk. |
| `skills/python-testing` | 825 | agent/ | Nachschlagewerk zu pytest. |
| `skills/typescript-patterns` | 592 | web/ | Nachschlagewerk. |
| `skills/react-patterns` | 342 | web/ | Nachschlagewerk. |
| `skills/postgres-patterns` | 148 | supabase/ | Nachschlagewerk. |
| `skills/database-migrations` | 502 | supabase/ | Nachschlagewerk. |
| `skills/docker-patterns` | 559 | agent/Dockerfile* | Nachschlagewerk. |
| `skills/e2e-testing` | 327 | web/ | Playwright-Muster. |
| `skills/error-handling` | – | beide | Nachschlagewerk. |
| `skills/eval-harness`, `agent-eval` | 305 / 147 | evals/ | pass@k und Evals. |
| `skills/cost-aware-llm-pipeline` | 188 | agent/ | Kosten-Nachschlagewerk. |
| `skills/nextjs-turbopack` | 58 | web/ | Hinweise zu Turbopack. |
| `skills/latency-critical-systems` | 75 | – | Siehe Kernaussage. |

## 2. Was würde es in DIESEM Code finden, das das Kit heute nicht findet?

### Python (`agent/`)

- **Kein ruff, kein pyright.** `pyproject.toml` hat nur `mypy` und `pytest` in der dev-Gruppe. Auf ruff stößt man auch in der Praxis: `agent/src/voice_poc/caller_sim/call.py:574` trägt `# noqa: BLE001`, also eine ruff-Regel, die nirgends konfiguriert ist. Das ist ein toter Hinweis. Die Regel „blind except" würde bei 117 Vorkommen von `except Exception|BaseException|:` in `agent/src` tatsächlich greifen. Die meisten sind begründet (z. B. `text_runtime/whatsapp.py:301-305`, `agent.py:1434-1438` mit Log). Ein Lint macht aus „von Hand geprüft" ein „maschinell sichtbar".
- **Async-Fallen:** Stichprobe unauffällig.
  - Blockierende Aufrufe laufen über `asyncio.to_thread` (`simulation/claude_vertex.py:140`, `caller_sim/evaluate.py:831`, `conversation_recording/recorder.py:186`).
  - `subprocess.run` in `robustness/tempo.py:49` ist synchron und blockiert den Ereignis-Loop bis `FFMPEG_TIMEOUT_S`. Ob es aus einem Anruf heraus läuft, ist offen. Der Aufrufer ist nicht belegt, aber Ansagen werden laut `robustness/make_clips.py` und `announcements.py` vorab erzeugt. Zu prüfen ist, ob `tempo` je Anruf zur Laufzeit aufgerufen wird. Ruff-Regeln `ASYNC221`/`ASYNC210` würden genau diesen Fall automatisch melden.
  - `urllib.request.urlopen` (`telefonie/twilio_api.py:53`) ist synchron, aber nur in Einrichtungs-Skripten.
  - `asyncio.create_task`: alle Aufgaben werden referenziert und aufgeräumt (`text_runtime/whatsapp.py:322-324`, `fall_entwurf.py:411-418`, `summary.py:106-108`, `chat_wait.py:51`). Ein ECC-Reviewer fände hier keinen Fehler. Das ist Muster-Disziplin, die schon da ist.
- **Typen:** `strict = true`. 620 Vorkommen von `Any`, aber keine `# type: ignore`. Beides sind Grenzfälle an Bibliotheken (`google-auth`, `store_supabase.py`), der Code begründet sie im Kommentar (`claude_vertex.py:133`). Der python-reviewer fände nichts, was mypy nicht schon sagt.
- **Folgerung:** Der Python-Reviewer als Sub-Agent lohnt sich kaum. Der Gewinn liegt im *Werkzeug* (ruff mit Regelsatz `ASYNC, BLE, S, B, RUF006`), nicht im Agenten.

### TypeScript/React (`web/`)

- **Das Web-Lint läuft nirgends.**
  - `web/package.json` hat `"lint": "next lint"` mit `next ^16.5.1`. Soweit mir bekannt, hat Next 16 den Befehl `next lint` entfernt. Das ist nicht ausgeführt verifiziert, nur lesend belegt. Mit `npm run lint` in `web/` prüfbar.
  - `web/.eslintrc.json` ist das alte Format (`extends: next/core-web-vitals`) bei ESLint 9, dessen Standard das neue Flat-Config-Format ist.
  - `ci.yml:48-60` ruft kein Lint auf (nur `typecheck`, `test`, `build`, `e2e`).
  - Folge: `react-hooks/exhaustive-deps` und `rules-of-hooks` werden nie geprüft. Genau das meldet der react-reviewer ausdrücklich als HIGH („Projekt hat kein Hook-Lint").
- **Stichprobe Hooks:** `components/widget/chat-launcher.tsx:62-65` hat `[widgetId, sessionId, open, chat.state.opened, chat.state.items]` und `use-widget-chat.ts:75` hat sechs Abhängigkeiten. Das sieht gepflegt aus, ist aber unbelegt, weil kein Lint läuft. `eslint-disable` gibt es in `web/src` keines.
- **Server-/Client-Grenze:** vorbildlich (`app/api/token/route.ts:1` `import "server-only"`; Secrets nur serverseitig; Zod an der Grenze). Hier fände der react-reviewer nichts.
- **Typen:** keine `any`/`as any`/leeren `catch` in `web/src` (Stichprobe per grep). `tsconfig` ist `strict`.
- **Toter Code:** `web/src/lib/supabase.ts` ist ein auskommentierter Platzhalter aus dem Starter-Kit (`export const supabase = null`). Ein Reviewer würde das als Rest melden. Ob er verwendet wird, ist nicht geprüft.
- **Folgerung:** Der Gewinn liegt im *Lint-Schritt in der CI*, nicht im Reviewer-Agenten. Der react-reviewer ist als Checkliste für Meilenstein-Abnahme nützlich, aber erst nach einem funktionierenden ESLint.

### PostgreSQL / Supabase-RLS (`supabase/migrations`)

- **Gut gelöst:**
  - RLS auf allen neuen Tabellen; Migration 011 sagt ausdrücklich „keine Regel für anon/authenticated".
  - Funktionen mit `security definer` haben `set search_path` (008: 14 Definer, 21 Treffer; 011: 10 von 10).
  - Die Firmen-ID kommt aus `app_metadata`, das nur der Server setzen kann (`001_foundation.sql:25-28`).
  - FKs und Indizes sind vorhanden (`001_foundation.sql:86-191`).
  - Echte RLS-Prüfung in der CI (`supabase/tests/001_rls.sql`).
- **Was der database-reviewer zusätzlich meldet (klein):**
  - `001_foundation.sql:246-261`: 8 Policies rufen `app.current_tenant_id()` direkt auf. ECC verlangt `(select app.current_tenant_id())`, damit Postgres den Wert einmal je Anfrage statt je Zeile berechnet. Bei der Tabellengröße eines POC kein Problem, bei `call_turns` mit Wachstum später relevant. Aufwand: eine Migration, 8 Zeilen. Zu prüfen ist, ob das bei `security definer`-losen stabilen SQL-Funktionen messbar ist, per `EXPLAIN`.
  - `select *` in PL/pgSQL (`008...sql:691`, `011...sql:144`) sind zeilenweise Zuweisungen und harmlos.
- **Folgerung:** Kein neuer Agent nötig. Die Checkliste (FK-Index, Policy-Spalten-Index, `select`-Umhüllung, `GRANT ALL`) lässt sich als 8 Zeilen in `.claude/rules/backend.md` übernehmen.

### Docker / Cloud Run

- `agent/Dockerfile.text-runtime` ist schon gehärtet: Nicht-root-Benutzer (`UID 10001`), `--locked`, `--no-dev`, `.dockerignore` vorhanden, Pfad `/v1/health` wegen Cloud-Run-Eigenheit begründet (`http.py:6-8`).
- Mögliche Befunde nach `docker-patterns`: das Basis-Image `ghcr.io/astral-sh/uv:python3.12-bookworm-slim` hängt an einem beweglichen Tag (nicht per Digest fixiert), und es gibt kein `HEALTHCHECK` (bei Cloud Run ohne Belang, dort prüft der Dienst selbst). Beides gering.
- **Folgerung:** verwerfen. Der Skill ist ein Compose-Lehrbuch für lokale Entwicklung, der POC läuft nicht mit Compose.

## 3. Urteil je Baustein

Legende: **übernehmen** = als Unterbaustein hinter dem Kit-Einstieg `/build` oder `/test`, nicht als eigenständiger Skill.

| Baustein | Urteil | Begründung (ein Satz) | Aufwand | Aufrufer im Kit |
|---|---|---|---|---|
| ruff-Regelsatz (`ASYNC, BLE, B, S, RUF006`), angeregt durch python-reviewer | **übernehmen** | Schließt die Lücke „Typprüfung nur TypeScript, Python nur mypy" und macht den toten `# noqa: BLE001` wirksam; fängt blockierende Aufrufe in `async`-Code maschinell. | 1–2 h (Konfiguration, CI-Schritt, erste Welle Meldungen abarbeiten, vermutlich viele wegen 117 `except Exception`) | `/build` (Stop-Hook neben typecheck), `quality-auditor` in der CI |
| Web-Lint reparieren (ESLint-Aufruf ohne `next lint`, Flat-Config, `react-hooks`) mit react-reviewer-Checkliste als Vorlage | **übernehmen** | Heute prüft nichts `exhaustive-deps`; ECC nennt das selbst als HIGH-Befund. | 1–2 h (Config + CI-Schritt) | `/build` → frontend-dev, `quality-auditor` |
| `react-reviewer.md` als Agent | **anpassen** | Nur Abschnitte Hooks, Server-/Client-Grenze, Barrierefreiheit, `NEXT_PUBLIC_*` übernehmen; ohne funktionierendes Lint ist er blind. | 1 h (auf Kit-Format kürzen, Dialog K1/K2 ergänzen) | `quality-auditor` an Meilenstein-Abnahme (als zweiter unabhängiger Prüfer) |
| `python-reviewer.md` | **anpassen** | Die Checkliste deckt das meiste schon mit mypy-strict ab; nur „Nebenläufigkeit" und „geschluckte Ausnahmen" als zusätzliche Prüfpunkte in `silent-failure-hunter` einbauen. | 30 min | `silent-failure-hunter` (geplant), `voice-agent-dev` |
| `typescript-reviewer.md` | **anpassen** | Wirkt wie `security.md` plus `tsc`; nur den Schritt „Merge-Bereitschaft vor Review prüfen" und `JSON.parse`/`process.env` als Punkte ins Kit nehmen. | 30 min | `quality-auditor` |
| `database-reviewer.md` + `postgres-patterns` | **anpassen** | Nur die RLS-Zeilen (`(select …)`-Umhüllung, FK-/Policy-Index, `GRANT ALL`) in `backend.md` und als Prüfpunkt im Auditor; ein eigener Agent lohnt bei 11 Migrationen und einer RLS-CI nicht. | 30 min Regeltext + 1 Migration (8 Policies) | `/build` → backend-dev, `quality-auditor` |
| `build-error-resolver`, `react-build-resolver` | **verwerfen** | Das Kit hat Eskalation auf der zweiten Fehlbehebung (stärkeres Modell); ein „kleinster Diff"-Agent bringt keine neue Fähigkeit. | – | – |
| `security-reviewer.md`, `security-review`, `security-scan` | **verwerfen** | `.claude/rules/security.md` und das Auditor-Audit S2 existieren und gehen tiefer (Token-Endpunkt mit Mengenbremse vor Passwortprüfung). | – | – |
| `fastapi-reviewer`, `fastapi-patterns` | **verwerfen** | Text-Laufzeit nutzt `aiohttp`, nicht FastAPI. | – | – |
| `docker-patterns` | **verwerfen** | Compose-Lehrbuch; Dockerfiles sind schon gehärtet. Tag-Pinning per Digest ist eine Einzeiler-Notiz im Runbook. | 10 min Notiz | – |
| `e2e-testing` (Page-Object-Modell) | **verwerfen** | Playwright nur als Rauchtest eingesetzt; Page-Objects wären Mehraufwand ohne Befund. | – | – |
| `python-testing`, `python-patterns`, `typescript-patterns`, `react-patterns`, `nextjs-turbopack`, `database-migrations` | **verwerfen** | Lehrbuch-Text ohne Prüfwirkung; kostet bei jedem Laden Kontext, der POC-Code folgt bereits den Mustern. | – | – |
| `eval-harness`, `agent-eval` | **anpassen** | Nur pass^k-Idee, die das Kit ohnehin plant; sonst deckt `evals/voice` mit Kostenbremse (T11) mehr ab. | im Plan enthalten | `/test` Verhaltens-Eval |
| `cost-aware-llm-pipeline` | **verwerfen** | T11 und `Kosten-Kompendium` sind deutlich genauer (Nutzerzug vs. API-Aufruf, Warm-Definition). | – | – |
| `latency-critical-systems` | **verwerfen** | Für Börsendaten geschrieben, nichts zu LiveKit/Gemini Live; S1 im Kit ist konkreter. | – | – |
| `rag-pipeline-reviewer`, `mle-reviewer` | **verwerfen** | Kein RAG, kein Training im POC. | – | – |

## 4. Antwort auf die Frage „31 Sprachprüfer, kann einer den Voice-POC verbessern?"

Von den 39 Reviewern/Resolvern passen nur vier zum Stack (Python, TypeScript, React, Datenbank). Für Sprache/Telefonie/Echtzeit gibt es **keinen** Baustein. Das tragende Prüfwerk für den Voice-POC bleibt das eigene: `dialog-voice.md` (S1–S4), `evals/voice`, `voice-tester`, `voice-agent-dev`. Der größte Hebel aus ECC ist nicht ein Agent, sondern **zwei fehlende Lint-Schritte** (ruff für Python, ESLint für Web). Sie sind billig und finden mit Sicherheit Dinge, die heute niemand maschinell sieht.

## 5. Empfohlene Reihenfolge

1. ruff-Konfiguration plus CI-Schritt (Python), erst als Hinweis, nach Abarbeitung als harte Sperre.
2. Web-Lint reparieren, `react-hooks` an, CI-Schritt. Zuerst `npm run lint` lokal ausführen, um den Ist-Zustand zu sehen.
3. Prüfpunkte aus `database-reviewer`, `python-reviewer` und `react-reviewer` in `silent-failure-hunter`, `quality-auditor` und `backend.md` einbauen.
4. Optional: 8 RLS-Policies auf `(select app.current_tenant_id())` umstellen, mit `EXPLAIN` vorher/nachher.

## Offene Punkte (nicht belegt)

- Entfernung von `next lint` in Next 16: aus dem Gedächtnis, nicht mit dem Befehl geprüft.
- Ob `robustness/tempo.py:49` (`subprocess.run`) zur Anrufzeit im Ereignis-Loop läuft, bleibt ungeklärt.
- Ob `web/src/lib/supabase.ts` noch irgendwo importiert wird, ist nicht geprüft.
- Es wurde kein Skript aus ECC ausgeführt; ECC wurde nur gelesen.
