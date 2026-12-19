# Projekt-Blueprint: Wiederverwendbarer Tech-Stack + Auto-Setup

**Version 1.1 — 19. Dezember 2026** (v1.0 vom 14.07.2026; v1.1 = Kit v3.9: Git-Hoheit bei den Agenten, Gate-Begriffe, Werte trägt der Agent ein)

**Was ist das?** Der feste Bauplan, mit dem jedes neue Projekt startet: derselbe Tech-Stack wie im ersten realen Projekt (bewährt) plus eine Aufsetz-Prozedur (`/scaffold`), die ein Agent weitgehend allein ausführt. Dein einziger inhaltlicher Eingriff: die geheimen Schlüssel eintragen (und Konten mit Zahlung oder Identitätsnachweis anlegen).

**Für wen?** Für dich als Projektverantwortlichen ohne Programmierkenntnisse — und für den Scaffold-Agenten, der die Schritte ausführt. Jeder Abschnitt folgt **Was → Warum → Ergebnis**.

**Verhältnis zur Kurzanleitung:** Die `Kurzanleitung-Neues-Projekt.md` beschreibt *deinen* Ablauf (Schritte 0–7). Dieses Dokument automatisiert davon die Schritte 1–3 (Spielregeln, Dienste-Verkabelung, Fundament) so weit, dass der Agent sie ausführt und du nur noch Schlüssel einträgst — Befehle tippst du keine (v3.9, B1).

---

## 1. Der feste Tech-Stack (nicht pro Projekt neu diskutieren)

**Was:** Jedes neue Projekt nutzt exakt diesen Stack:

| Baustein | Technologie | Aufgabe in Alltagssprache |
|----------|-------------|---------------------------|
| App-Gerüst | **Next.js 16 (App Router) + TypeScript** | Das Haus: Seiten, Logik, Typ-Sicherheit |
| Oberfläche | **Tailwind CSS + shadcn/ui** | Aussehen und fertige UI-Bauteile |
| Daten + Login | **Supabase** (Postgres + Auth + **RLS an**) | Datenlager und Türsteher |
| Datenbank-Änderungen | Nummerierte Migrationen in `supabase/migrations/` | Protokollierte Baupläne — die DB ist jederzeit exakt nachbaubar |
| KI-Anbindung | **Anthropic API, server-seitig, hinter einer eigenen Modell-Schnittstelle** (zweiter Anbieter austauschbar); strukturierte Ausgaben nur über **Tool-Use mit JSON-Schema** | Das Gehirn der App — spricht in geprüften Formularen, nie in Prosa-Markern |
| E-Mail | **Resend** | Versand von Einladungen und Benachrichtigungen |
| Hosting | **Vercel** | Das Grundstück im Internet |
| Tests | **Vitest** (Schnittstellen) + **Playwright** (`e2e/`, Klickpfade) | Das Prüf-Netz — Stufe B der Test-Doppelstrategie |

**Warum keine Abweichungen?** Jede Abweichung kostet doppelt: Der Agent kennt die Muster dieses Stacks (weniger Fehler), und alle Guardrails, Rules und Skills des Kits sind auf ihn geeicht. Abweichen nur, wenn ein Projekt etwas *braucht*, das der Stack nicht kann — und dann als bewusste, dokumentierte Entscheidung nach Alternativenvergleich (Vorgehensmodell §11) im Entscheidungspaket zu Start Mx.

**Zwei bewusste Verallgemeinerungen gegenüber dem ersten Projekt:**
1. **Produkt-KI-Modell konfigurierbar:** Das erste Projekt nutzte ein Modell fest im Code. Neue Projekte legen das Modell in einer Env-Variable ab (`ANTHROPIC_MODEL`), damit ein Modellwechsel keine Code-Änderung ist.
2. **Kein Lock-in (v3.9, B22):** Modell- und Cloud-Anbieter liegen hinter einer eigenen Schnittstelle (`src/lib/llm/`), so dass ein zweiter Anbieter eine Konfigurationsänderung ist, kein Umbau. Welcher Anbieter und welcher Bezugsweg, entscheidet ein Alternativenvergleich mit festen Kriterien (Vorgehensmodell §11) — nicht die Bequemlichkeit. Ein Muster je Aufgabe bleibt: keine projektinternen Sonderwege an der Schnittstelle vorbei.

**Ergebnis:** Null Diskussion über Technik beim Projektstart — die Energie geht in das WAS, nicht das WIE.

---

## 2. Die Ordnerstruktur (was `/scaffold` anlegt)

**Was:** Jedes Projekt bekommt dieselbe Struktur — sie ist das „Betriebssystem" für Mensch und Agenten:

```
<projekt>/
├── CLAUDE.md                  # Spielregeln/Guardrails (aus Vorlage, s. §4)
├── .env.local.example         # Vorlage für die geheimen Schlüssel (s. §5)
├── .claude/
│   ├── rules/                 # general, frontend, backend, security + testnet-Regel
│   ├── skills/                # init, write-spec, refine, architecture, wireframe,
│   │                          # frontend, backend, qa, qa-explore, deploy,
│   │                          # orchestrate, scaffold, help
│   └── agents/                # frontend-dev, backend-dev, qa-engineer,
│                              # qa-explorer, integrator
├── docs/
│   ├── PRD.md                 # Platzhalter — füllt /init
│   ├── design-system.md       # Design-Vorgaben
│   ├── Agenten-System-Blaupause.md      # Kopie der Blaupause
│   └── Projekt-Blueprint-Techstack.md   # dieses Dokument
├── features/
│   └── INDEX.md               # leere Feature-Tabelle — füllt /init
├── supabase/
│   └── migrations/
│       └── 001_foundation.sql # Fundament: Profile, Rollen, RLS-Grundregeln
├── src/
│   ├── app/                   # Seiten + API-Routen (Next.js App Router)
│   ├── components/ui/         # shadcn/ui-Bauteile
│   └── lib/
│       ├── supabase/          # getSupabaseServer() + getSupabaseService()
│       └── llm/tools.ts       # Tool-Use-Anbindung (JSON-Schemas)
├── e2e/                       # Playwright-Tests (Stufe B)
└── tests/                     # Vitest-Tests
```

**Warum genau so:** Diese Struktur ist die aus realen Projekten bewährte — jede Datei hat eine Rolle im Kit (Stand-in-Dateien statt Gedächtnis). Wer sie kennt, findet sich in jedem Projekt sofort zurecht; jeder Agent weiß ohne Erklärung, wo was liegt.

---

## 3. Die Aufsetz-Prozedur `/scaffold` — wer macht was

**Was:** Der Skill `/scaffold` (installiert unter `.claude/skills/scaffold/`) führt den Projektstart aus. Hier die vollständige Arbeitsteilung:

### Phase 1 — Der Agent allein (kein Eingriff nötig)

1. **Projektgerüst erzeugen:** Next.js + TypeScript + Tailwind anlegen, shadcn/ui initialisieren — der Agent führt die Befehle selbst aus (Werkzeugversionen fest, keine `@latest`-Aufrufe in Skripten).
2. **Kit installieren:** `.claude/` (Rules, Skills, Agents), dazu die Dateien der gewählten Profile (`profiles/<name>/`, v3.10), `CLAUDE.md` aus der Vorlage (§4), `docs/`- und `features/`-Struktur mit Platzhaltern anlegen.
3. **Fundament-Code schreiben:**
   - Supabase-Clients (`getSupabaseServer()` user-scoped, `getSupabaseService()` nur server-seitig, `import 'server-only'`).
   - Migration `001_foundation.sql`: Profil-Tabelle, Rollen, **RLS-Policies von Anfang an** („jeder sieht nur Eigenes", Admin-Ausnahmen explizit).
   - Login-Grundgerüst (Anmelden, Abmelden, geschützte Bereiche via Middleware).
   - Tool-Use-Anbindung: `src/lib/llm/tools.ts` mit einem Beispiel-Tool inkl. JSON-Schema und Zod-Validierung — als Muster für alle künftigen.
   - E-Mail-Grundgerüst: eine Resend-Versandfunktion mit Beispiel-Template.
4. **Test-Netz aufspannen:** Vitest + Playwright konfigurieren, `package.json`-Skripte (`typecheck`, `test`, `test:e2e`, `build`), je ein lauffähiger Beispiel-Test, plus die **Testnet-Schutz-Regel** in `.claude/rules/` (Meta-Learning aus Methodik §7: das Netz darf nie wieder stillschweigend verloren gehen).
5. **Env-Vorlage schreiben:** `.env.local.example` (§5) mit Kommentar je Schlüssel: wo man ihn im jeweiligen Dienst findet (exakter Klickpfad).
6. **Selbstprüfung:** `typecheck` und Tests laufen lassen (dieselben Befehle wie CI); Checkliste ausgeben, was Phase 2 von dir braucht; erster Commit und Push durch den Agenten (angekündigt).

### Phase 2 — Dein Eingriff (nur Geheimnisse, Zahlung, Identität)

**Konten + Schlüssel (einmalig, ~20 Minuten):**
- Konten bei den Diensten (**Supabase**, **Vercel**, **Resend**, **Anthropic**), soweit dafür Zahlung oder Identitätsnachweis nötig ist. Projekte in bestehenden Konten legt der Agent selbst an (Connector oder Claude in Chrome); Werte, die keine Geheimnisse sind (Projekt-IDs, URLs, Regionen), trägt er selbst ein (v3.9, B27). Region/Datenstandort ist eine Einwegtür und steht im Entscheidungspaket.
- Die **geheimen** Schlüssel trägst du ein: in `.env.local` und bei Vercel als Environment Variables. **Beide Supabase-Schlüssel** (anon **und** service-role) — das Fehlen des zweiten war die Ursache des hartnäckigsten Fehlers im ersten Projekt.

Alles andere — `npm install`, Migration `001_foundation.sql` über den Datenbank-Zugang anwenden, Dev-Server starten — macht der Agent. Was die Sandbox nicht erreicht, läuft über einen CI-Test-Läufer oder ein Preview-Deployment, nicht über dich.

### Phase 3 — Der Agent verifiziert (Abnahme des Fundaments)

7. **Verkabelungs-Test:** Alle vier Dienste erreichbar? (Supabase-Anfrage, Anthropic-Testaufruf, Resend-Testversand an deine Adresse, App lädt lokal.)
8. **Der entscheidende Fundament-Test** (Schritt 3 der Kurzanleitung): Ein Testlauf legt einen Datensatz an — **mit eingeschalteten RLS-Regeln** — und ein zweiter Testnutzer kann ihn **nicht** sehen. Erst wenn dieser Test grün ist, ist das Fundament abgenommen.
9. **Prüf-Netz-Probelauf:** `typecheck` + `npm test` + `npm run test:e2e` lokal und in CI (dieselben Befehle) — alle Beispiel-Tests grün, mit Lauf-Nummer gemeldet.
10. **Übergabe:** „Fundament steht. Nächster Schritt: `/init` mit deiner Projektidee."

**Warum diese Aufteilung:** Geheimnisse, Zahlung und Identität fasst nur der Mensch an — alles andere, auch Git, Befehle und Migrationen, übernimmt der Agent (angekündigt, nie force-push). Grenzen der Sandbox löst er über Werkzeuge, nicht über Paste-Blöcke.

**Ergebnis:** Vom leeren Ordner zum abgenommenen Fundament in einem Vormittag statt in Tagen — und das Fundament ist bei jedem Projekt identisch gut, nicht so gut wie die Tagesform.

---

## 4. Die CLAUDE.md-Vorlage für neue Projekte

**Was:** `/scaffold` legt eine `CLAUDE.md` an, die die bewährten Guardrails aus realen Projekten generalisiert (ohne projektspezifische Teile wie Frozen Files und Regressions-Checklisten einzelner Personas):

- **Projekt-Realität:** der Stack aus §1, als verbindlich markiert.
- **Root-Cause-Disziplin:** „Root cause: X. This change removes X by Y." + die Banned-Fix-Liste (kein RLS-aus, kein `as any`, kein Regex-Fallback).
- **Typ-Sicherheit als Gate:** `typecheck` muss vor jedem Push bestehen.
- **Supabase-Client-Regeln:** user-scoped vs. service-role, Schema nur über Migrationen.
- **LLM-I/O-Regel:** strukturierte Ausgaben nur über Tool-Use.
- **Ein File pro Fix + Checkpoint-Commits.**
- **Definition of done:** typecheck + Test + Build + Browser + RLS an.
- **Test-Regeln:** Routen-Änderung → Vitest-Test; phasenkritische Flows → Playwright; nie Tests löschen/skippen.
- **Profile-Zeile (v3.10):** `Profile: <keine | dialog | dialog, voice>` — einzige Quelle dafür, welche Profile aus `profiles/` im Projekt aktiv sind; `/scaffold` kopiert genau deren Dateien (Liste je `profiles/<name>/PROFIL.md`).
- **Orchestrierungs-Block:** `MAX_PARALLEL_BUILDERS: 3` (PM schlägt bei Start Mx die Obergrenze vor) + Verweis auf die Blaupause (Wellen, Paket-Format §3.2, Reißleinen).
- **Autonomie-Modus:** je Meilenstein Start Mx und Abnahme Mx; Entscheidungspaket und Befugnis (Vorgehensmodell §8); Git-Hoheit bei den Agenten; wofür der Agent nicht fragen muss, wann er stoppen muss.
- **Modell-Leitlinie:** Qualität vor Sparsamkeit — Opus/Fable für Gekoppeltes/Diagnose/Architektur, Sonnet für Isoliertes + Stufe A, Haiku nur Fließband.

**Warum als Vorlage statt Kopie:** Die `CLAUDE.md` eines gewachsenen Projekts enthält Projektnarben (Frozen Files, persona-spezifische Regressionspunkte), die in einem frischen Projekt nur verwirren. Die Vorlage nimmt die Lehren mit, nicht die Narben.

---

## 5. Die Env-Vorlage (`.env.local.example`)

**Was:** Genau diese Schlüssel, mit Fundort-Kommentar. Der Agent legt die Datei an — **die Werte trägst nur du ein:**

```bash
# ── Supabase (Datenbank + Login) ─ supabase.com → Projekt → Settings → API
NEXT_PUBLIC_SUPABASE_URL=          # „Project URL"
NEXT_PUBLIC_SUPABASE_ANON_KEY=     # „anon public" — der normale Schlüssel
SUPABASE_SERVICE_ROLE_KEY=         # „service_role" — Vollzugriff, NIE in den Browser!

# ── Anthropic (das Gehirn) ─ console.anthropic.com → API Keys
ANTHROPIC_API_KEY=
ANTHROPIC_MODEL=claude-sonnet-4-6  # Produkt-KI; Wechsel ohne Code-Änderung

# ── Resend (E-Mail) ─ resend.com → API Keys
RESEND_API_KEY=
RESEND_FROM_EMAIL=                 # verifizierte Absenderadresse

# ── Tests (Stufe A/B) ─ Zugangsdaten eines TEST-Kontos, nie echter Nutzer
E2E_TEST_EMAIL=
E2E_TEST_PASSWORD=

# ── Vercel: dieselben Schlüssel dort als Environment Variables hinterlegen.
```

**Warum:** Ein Schlüssel pro Zeile, ein Kommentar pro Fundort — die „Haustürschlüssel-Regel" der Kurzanleitung. Die `E2E_*`-Zeilen sind neu: Sie geben Tester A und Playwright ein Testkonto, damit **du** nur bei echten Konten tippen musst.

---

## Die Kernaussagen auf einen Blick

```
1. Ein fester Stack für alle Projekte — Energie ins WAS, nicht ins WIE.
2. /scaffold setzt Gerüst, Kit, Fundament, Test-Netz und Env-Vorlage
   weitgehend allein auf.
3. Du machst genau einen Eingriff: geheime Schlüssel eintragen
   (plus Konten mit Zahlung/Identität). Befehle tippst du keine.
4. Abnahme des Fundaments = der RLS-Test ist grün. Vorher keine Features.
5. Danach: /init — und ab da übernimmt die Agenten-Blaupause.
```

---

## Glossar

- **Scaffold / Gerüst** — das automatische Aufsetzen eines neuen Projekts: Ordner, Grundcode, Konfiguration.
- **Env-Datei (`.env.local`)** — die Datei mit den geheimen Schlüsseln; bleibt auf deinem Rechner, geht nie in die Versionsverwaltung.
- **anon-Schlüssel / service-role-Schlüssel** — Supabases zwei Schlüssel: der normale (unterliegt den Datenschutz-Regeln) und der Vollzugriffs-Schlüssel (nur für vertraute Server-Vorgänge).
- **Middleware** — der Türsteher-Code, der vor jeder Seite prüft, ob der Besucher eingeloggt und berechtigt ist.
- **Migration** — ein protokollierter Bauplan-Eintrag für jede Datenbank-Änderung; der Agent wendet sie über den Datenbank-Zugang an (in Produktion nur nach Freigabe — Einwegtür).
- **RLS (Row Level Security)** — Datenschutz-Regeln in der Datenbank: jeder sieht nur seine eigenen Daten.
- **Tool-Use** — die strukturierte Art, wie die App mit der KI spricht: Die KI füllt geprüfte Formulare (JSON-Schema) aus, statt Prosa zu liefern, die man auslesen muss.
- **Zod** — die Prüf-Bibliothek, die jede Dateneingabe validiert, bevor sie die Datenbank berührt.
- **Vitest / Playwright** — die zwei Test-Werkzeuge: Vitest prüft Schnittstellen (schnell, kodenah), Playwright spielt Klickpfade im Browser nach.
- **Environment Variables (Vercel)** — dieselben Schlüssel, hinterlegt beim Hosting-Dienst, damit die live laufende App sie kennt.
