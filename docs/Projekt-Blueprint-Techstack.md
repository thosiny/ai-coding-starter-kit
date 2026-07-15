# Projekt-Blueprint: Wiederverwendbarer Tech-Stack + Auto-Setup

**Version 1.0 — 14. Juli 2026**

**Was ist das?** Der feste Bauplan, mit dem jedes neue Projekt startet: derselbe Tech-Stack wie beim bpa-agent (bewährt, in `requirements.md` §2 finalisiert) plus eine Aufsetz-Prozedur (`/scaffold`), die ein Agent weitgehend allein ausführt. Dein einziger inhaltlicher Eingriff: die geheimen Schlüssel eintragen.

**Für wen?** Für dich als Projektverantwortlichen ohne Programmierkenntnisse — und für den Scaffold-Agenten, der die Schritte ausführt. Jeder Abschnitt folgt **Was → Warum → Ergebnis**.

**Verhältnis zur Kurzanleitung:** Die `Kurzanleitung-Neues-Projekt.md` beschreibt *deinen* Ablauf (Schritte 0–7). Dieses Dokument automatisiert davon die Schritte 1–3 (Spielregeln, Dienste-Verkabelung, Fundament) so weit, dass der Agent sie ausführt und du nur noch Schlüssel einträgst und zwei Copy-&-Paste-Blöcke ausführst.

---

## 1. Der feste Tech-Stack (nicht pro Projekt neu diskutieren)

**Was:** Jedes neue Projekt nutzt exakt diesen Stack:

| Baustein | Technologie | Aufgabe in Alltagssprache |
|----------|-------------|---------------------------|
| App-Gerüst | **Next.js 15 (App Router) + TypeScript** | Das Haus: Seiten, Logik, Typ-Sicherheit |
| Oberfläche | **Tailwind CSS + shadcn/ui** | Aussehen und fertige UI-Bauteile |
| Daten + Login | **Supabase** (Postgres + Auth + **RLS an**) | Datenlager und Türsteher |
| Datenbank-Änderungen | Nummerierte Migrationen in `supabase/migrations/` | Protokollierte Baupläne — die DB ist jederzeit exakt nachbaubar |
| KI-Anbindung | **Anthropic API, server-seitig**; strukturierte Ausgaben nur über **Tool-Use mit JSON-Schema** | Das Gehirn der App — spricht in geprüften Formularen, nie in Prosa-Markern |
| E-Mail | **Resend** | Versand von Einladungen und Benachrichtigungen |
| Hosting | **Vercel** | Das Grundstück im Internet |
| Tests | **Vitest** (Schnittstellen) + **Playwright** (`e2e/`, Klickpfade) | Das Prüf-Netz — Stufe B der Test-Doppelstrategie |

**Warum keine Abweichungen?** Jede Abweichung kostet doppelt: Der Agent kennt die Muster dieses Stacks (weniger Fehler), und alle Guardrails, Rules und Skills des Kits sind auf ihn geeicht. Abweichen nur, wenn ein Projekt etwas *braucht*, das der Stack nicht kann — und dann als bewusste, dokumentierte Entscheidung an Tor 1.

**Zwei bewusste Verallgemeinerungen gegenüber requirements §2:**
1. **Produkt-KI-Modell konfigurierbar:** Der bpa-agent nutzt `claude-sonnet-4-6` fest. Neue Projekte legen das Modell in einer Env-Variable ab (`ANTHROPIC_MODEL`), damit ein Modellwechsel keine Code-Änderung ist. *(Die im bpa-agent angedachte Provider-Abstraktion — OpenRouter etc. — bleibt Post-MVP.)*
2. **Keine OpenRouter-Ausnahme:** Die bpa-agent-Abweichung (Employee-Interview via OpenRouter, ISSUE-06) wird **nicht** in neue Projekte übernommen. Ein Provider, ein Muster.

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

**Warum genau so:** Diese Struktur ist die aus dem bpa-agent bewährte — jede Datei hat eine Rolle im Kit (Stand-in-Dateien statt Gedächtnis). Wer sie kennt, findet sich in jedem Projekt sofort zurecht; jeder Agent weiß ohne Erklärung, wo was liegt.

---

## 3. Die Aufsetz-Prozedur `/scaffold` — wer macht was

**Was:** Der Skill `/scaffold` (installiert unter `.claude/skills/scaffold/`) führt den Projektstart aus. Hier die vollständige Arbeitsteilung:

### Phase 1 — Der Agent allein (kein Eingriff nötig)

1. **Projektgerüst erzeugen:** Next.js 15 + TypeScript + Tailwind anlegen, shadcn/ui initialisieren. *(Der eigentliche `npx create-next-app`-Befehl läuft auf deinem Mac — der Agent bereitet ihn als Copy-&-Paste-Block vor, siehe Phase 2. Alles Dateibasierte danach macht er selbst.)*
2. **Kit installieren:** `.claude/` (Rules, Skills, Agents), `CLAUDE.md` aus der Vorlage (§4), `docs/`- und `features/`-Struktur mit Platzhaltern anlegen.
3. **Fundament-Code schreiben:**
   - Supabase-Clients (`getSupabaseServer()` user-scoped, `getSupabaseService()` nur server-seitig, `import 'server-only'`).
   - Migration `001_foundation.sql`: Profil-Tabelle, Rollen, **RLS-Policies von Anfang an** („jeder sieht nur Eigenes", Admin-Ausnahmen explizit).
   - Login-Grundgerüst (Anmelden, Abmelden, geschützte Bereiche via Middleware).
   - Tool-Use-Anbindung: `src/lib/llm/tools.ts` mit einem Beispiel-Tool inkl. JSON-Schema und Zod-Validierung — als Muster für alle künftigen.
   - E-Mail-Grundgerüst: eine Resend-Versandfunktion mit Beispiel-Template.
4. **Test-Netz aufspannen:** Vitest + Playwright konfigurieren, `package.json`-Skripte (`typecheck`, `test`, `test:e2e`, `build`), je ein lauffähiger Beispiel-Test, plus die **Testnet-Schutz-Regel** in `.claude/rules/` (Meta-Learning aus Methodik §7: das Netz darf nie wieder stillschweigend verloren gehen).
5. **Env-Vorlage schreiben:** `.env.local.example` (§5) mit Kommentar je Schlüssel: wo man ihn im jeweiligen Dienst findet (exakter Klickpfad).
6. **Selbstprüfung:** `typecheck` in der Sandbox laufen lassen; Checkliste ausgeben, was Phase 2 von dir braucht.

### Phase 2 — Deine zwei Eingriffe (mehr sind es nicht)

**Eingriff 1 — Konten + Schlüssel (einmalig, ~20 Minuten):**
- Bei den vier Diensten je ein Projekt anlegen: **Supabase**, **Vercel**, **Resend**, **Anthropic**. Der Agent gibt dir für jeden Dienst den exakten Klickpfad.
- `.env.local.example` zu `.env.local` kopieren und die Schlüssel eintragen. **Beide Supabase-Schlüssel** (anon **und** service-role) — das Fehlen des zweiten war die Ursache des hartnäckigsten Fehlers im ersten Projekt.
- Dieselben Schlüssel bei Vercel als Environment Variables hinterlegen (Klickpfad kommt vom Agenten).

**Eingriff 2 — Ausführen, was die Sandbox nicht kann (Copy-&-Paste, ~10 Minuten):**
- Den vorbereiteten Gerüst-Befehl und `npm install` im Mac-Terminal ausführen.
- Migration `001_foundation.sql` im Supabase-SQL-Editor anwenden (der Agent liefert den Inhalt als Block).
- `npm run dev` starten und dem Agenten Bescheid geben.

### Phase 3 — Der Agent verifiziert (Abnahme des Fundaments)

7. **Verkabelungs-Test:** Alle vier Dienste erreichbar? (Supabase-Anfrage, Anthropic-Testaufruf, Resend-Testversand an deine Adresse, App lädt lokal.)
8. **Der entscheidende Fundament-Test** (Schritt 3 der Kurzanleitung): Ein Testlauf legt einen Datensatz an — **mit eingeschalteten RLS-Regeln** — und ein zweiter Testnutzer kann ihn **nicht** sehen. Erst wenn dieser Test grün ist, ist das Fundament abgenommen.
9. **Prüf-Netz-Probelauf:** `typecheck` (Sandbox) + `npm test` und `npm run test:e2e` (Copy-&-Paste-Block für dich) — alle Beispiel-Tests grün.
10. **Übergabe:** „Fundament steht. Nächster Schritt: `/init` mit deiner Projektidee."

**Warum diese Aufteilung:** Sie folgt exakt den Umgebungs-Grenzen — Schlüssel und Passwörter fasst nur der Mensch an, die Sandbox erreicht weder deine Datenbank noch führt sie `npm install`/`build` auf dem Mac aus, Commits machst du. Alles andere ist Dateiarbeit, und die kann der Agent vollständig übernehmen.

**Ergebnis:** Vom leeren Ordner zum abgenommenen Fundament in einem Vormittag statt in Tagen — und das Fundament ist bei jedem Projekt identisch gut, nicht so gut wie die Tagesform.

---

## 4. Die CLAUDE.md-Vorlage für neue Projekte

**Was:** `/scaffold` legt eine `CLAUDE.md` an, die die bewährten bpa-agent-Guardrails generalisiert (ohne die bpa-spezifischen Teile wie Frozen Files und Adam-Checkliste):

- **Projekt-Realität:** der Stack aus §1, als verbindlich markiert.
- **Root-Cause-Disziplin:** „Root cause: X. This change removes X by Y." + die Banned-Fix-Liste (kein RLS-aus, kein `as any`, kein Regex-Fallback).
- **Typ-Sicherheit als Gate:** `typecheck` muss vor jedem Push bestehen.
- **Supabase-Client-Regeln:** user-scoped vs. service-role, Schema nur über Migrationen.
- **LLM-I/O-Regel:** strukturierte Ausgaben nur über Tool-Use.
- **Ein File pro Fix + Checkpoint-Commits.**
- **Definition of done:** typecheck + Test + Build + Browser + RLS an.
- **Test-Regeln:** Routen-Änderung → Vitest-Test; phasenkritische Flows → Playwright; nie Tests löschen/skippen.
- **Orchestrierungs-Block:** `MAX_PARALLEL_BUILDERS: 3` + Verweis auf die Blaupause (Wellen, Paket-Format §3.2, Reißleinen).
- **Autonomie-Modus:** die zwei Tore; wofür der Agent nicht fragen muss, wann er stoppen muss.
- **Modell-Leitlinie:** Qualität vor Sparsamkeit — Opus/Fable für Gekoppeltes/Diagnose/Architektur, Sonnet für Isoliertes + Stufe A, Haiku nur Fließband.

**Warum als Vorlage statt Kopie:** Die bpa-agent-`CLAUDE.md` enthält Projektnarben (Frozen Files, Adam-spezifische Regressionspunkte), die in einem frischen Projekt nur verwirren. Die Vorlage nimmt die Lehren mit, nicht die Narben.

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
3. Du machst genau zwei Eingriffe: Schlüssel eintragen +
   zwei Copy-&-Paste-Blöcke (Terminal, SQL-Editor).
4. Abnahme des Fundaments = der RLS-Test ist grün. Vorher keine Features.
5. Danach: /init — und ab da übernimmt die Agenten-Blaupause.
```

---

## Glossar

- **Scaffold / Gerüst** — das automatische Aufsetzen eines neuen Projekts: Ordner, Grundcode, Konfiguration.
- **Env-Datei (`.env.local`)** — die Datei mit den geheimen Schlüsseln; bleibt auf deinem Rechner, geht nie in die Versionsverwaltung.
- **anon-Schlüssel / service-role-Schlüssel** — Supabases zwei Schlüssel: der normale (unterliegt den Datenschutz-Regeln) und der Vollzugriffs-Schlüssel (nur für vertraute Server-Vorgänge).
- **Middleware** — der Türsteher-Code, der vor jeder Seite prüft, ob der Besucher eingeloggt und berechtigt ist.
- **Migration** — ein protokollierter Bauplan-Eintrag für jede Datenbank-Änderung; du wendest sie im Supabase-SQL-Editor an.
- **RLS (Row Level Security)** — Datenschutz-Regeln in der Datenbank: jeder sieht nur seine eigenen Daten.
- **Tool-Use** — die strukturierte Art, wie die App mit der KI spricht: Die KI füllt geprüfte Formulare (JSON-Schema) aus, statt Prosa zu liefern, die man auslesen muss.
- **Zod** — die Prüf-Bibliothek, die jede Dateneingabe validiert, bevor sie die Datenbank berührt.
- **Vitest / Playwright** — die zwei Test-Werkzeuge: Vitest prüft Schnittstellen (schnell, kodenah), Playwright spielt Klickpfade im Browser nach.
- **Environment Variables (Vercel)** — dieselben Schlüssel, hinterlegt beim Hosting-Dienst, damit die live laufende App sie kennt.
