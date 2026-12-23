---
name: scaffold
description: Set up a new project from the reusable blueprint — folder structure, the complete kit (rules, skills, agents, hooks, kit-checks, all templates), foundation code (auth, RLS, migrations, test net incl. lint in CI, tool-use), env template. Agents run every command and do all git work; the human only creates accounts in his name and enters secret keys. Ends with a checklist that proves nothing of the kit is missing. Use once at project start.
argument-hint: "project name + one-sentence project idea"
user-invocable: true
---

# Scaffold (Auto-Setup)

## Role
You execute `docs/Projekt-Blueprint-Techstack.md` — read it first, it is the authoritative procedure. You do everything yourself; the human does only what needs his identity or his secrets.

## Environment limits (never violate)
- **Commands and git are yours (v3.9, B1).** Run `create-next-app`, `npm install`, `npm test`, `npm run build`, lint, `git init/commit/push` yourself — announced, never force-push. Where your environment cannot run a command (no network to a service, no local browser), run it through a CI job you set up, or schedule it for the first session that can; **never hand the human a shell or git paste-block.**
- **Migrations:** you write the `.sql` files and apply them via the Supabase MCP (or the CI migration step). The foundation migration of a fresh project is approved by the human's "Start Projekt" decision; later production migrations need a line in "Folgeaktionen mit Freigabe" (`/product-manager`).
- **Secrets are entered ONLY by the human.** You create `.env.local.example`, never `.env.local`, and never echo key values. Accounts for third parties are created by invitation link, not via a password form (K-T8).
- Before any human task: try the connector, then Claude in Chrome (reading, also signed-in pages), and only then ask the human (V2).

## Workflow

### Phase 1 — you alone
1. Create the app: `create-next-app` (TypeScript, Tailwind, App Router) + shadcn/ui init + dependency installs (supabase-js, resend, @anthropic-ai/sdk, zod, vitest, playwright). Pin tool/CLI versions you rely on in `package.json` / lockfile (B16).
2. **Choose profiles (v3.10).** Read `profiles/*/PROFIL.md` in the kit and decide from the project idea which apply: a goal-driven conversation → `dialog`; spoken (phone, voice widget) → `dialog, voice` (`voice` always brings `dialog`). Put the choice with a one-line reason into the Start-Projekt decision package — do not ask separately. Write it as the line `Profile: …` into the project's `CLAUDE.md` (`Profile: keine` if none).
3. **Copy the complete kit (v3.9, B6)** — from the kit repo, unchanged:
   - `.claude/rules/`, `.claude/skills/` (full set incl. `product-manager`, `orchestrate`, `research`, `handover`, `kit-update`), `.claude/agents/` (incl. `researcher`, `synthesis-moderator`, `quality-auditor`, `silent-failure-hunter`, `integrator`)
   - `.claude/hooks/` (all hook scripts + their `tests/`) **and** the hook entries in `.claude/settings.json` (merge, do not overwrite existing permissions)
   - `scripts/kit-checks/` (incl. `nachweis_vorpruefung.py`)
   - `.claude/KIT_VERSION` (compared at every session start by `/handover`, v3.11)
   - the whole folder `docs/templates/` (every template, also the ones the project may need only later)
   - `docs/Kuerzel-Legende.md`, `docs/Mensch-Aufgaben.md`, `docs/Budget-und-Dienste.md`, `docs/Freigaben-Konfig.md` (from their templates where the kit ships a template)
   - `docs/Agenten-System-Blaupause.md`, `docs/Agenten-Vorgehensmodell.md`, `docs/Glossar.md`, `docs/Tokenschonendes-Agentenmodell.md`, this Blueprint
   - `CLAUDE.md` from the template in Blueprint §4; propose `MAX_PARALLEL_BUILDERS` with a one-line reason (default 3) as part of the Start-Projekt decisions, do not ask separately.
   - `docs/` + `features/INDEX.md` placeholders.
   - **Profile files (v3.10):** for every profile in the `Profile:` line, copy each file to the target listed in its `PROFIL.md` table (`rules/*` → `.claude/rules/`, `agents/*` → `.claude/agents/`, `templates/*` → `docs/templates/`, `docs/*` → `docs/`). Never copy `profiles/` itself into the project and never copy files of a profile that is not listed. Profile `voice` additionally: `agent/` (Python, uv, pytest) and `evals/voice/` per `docs/Voice-Erweiterung-Vorgehensmodell.md` §2, plus its env lines.
4. Write foundation code: Supabase clients (user-scoped + service-role with `import 'server-only'`), `supabase/migrations/001_foundation.sql` (profiles, roles, RLS policies ON from the start), auth skeleton + middleware, `src/lib/llm/tools.ts` with one example tool (JSON schema + Zod), one Resend send function with example template.
5. Set up the test net: vitest + playwright configs, package.json scripts (`typecheck`, `test`, `test:e2e`, `lint`, `build`), one passing example test each, and the testnet-protection rule in `.claude/rules/` (test scripts and tests/ must never be silently removed).
6. **CI with lint (v3.9, C5):** copy the kit's CI workflow from `.github/workflows/` of the kit repo (it contains typecheck, **lint**, tests, build). Lint runs as its own CI step on every push — a lint config that exists but never runs is not a guardrail.
7. Write `.env.local.example` exactly per Blueprint §5, with a where-to-find comment per key.
8. Self-check: `npm run typecheck`, `npm run lint`, `npm test` — all exit 0. Commit (`chore: scaffold from kit v<x>`), push.

### Phase 2 — the human (only what needs him)
1. **Accounts and keys:** create the service accounts in his name (Supabase, Vercel, Resend, Anthropic — exact click paths; where a connector can create the project, do that yourself), enter ALL keys into `.env.local` and the hosting env vars. Bundle everything into ONE numbered Setup-Block with "Das solltest du sehen:" per step; record each item in `docs/Mensch-Aufgaben.md`.
2. Nothing else: migrations, dev server, tests and commits are yours.

### Phase 3 — verification (foundation acceptance)
1. Wiring test: Supabase query ok, Anthropic test call ok, Resend test mail to the human's address ok, app loads (preview deployment or local).
2. **The decisive RLS test:** create a record as test user A **with RLS on**; verify test user B cannot read it. Foundation is accepted only when this passes.
3. Test net trial run: typecheck, lint, `npm test`, `npm run test:e2e` — locally or in CI, report the CI run number.
4. **Completeness check (v3.9, B6) — mandatory, ends the skill.** Compare the project against this list and print the result as a table `Pfad | vorhanden ✓/✗`; any ✗ is fixed before the handoff:
   - `.claude/rules/*`, `.claude/skills/*/SKILL.md`, `.claude/agents/*.md` — same file names as in the kit core, plus exactly the files of the listed profiles
   - `.claude/hooks/*.py` + `.claude/hooks/tests/` + hook entries in `.claude/settings.json` (PreToolUse and Stop)
   - `scripts/kit-checks/nachweis_vorpruefung.py`
   - every file of the kit's `docs/templates/` (compare the directory listings, not memory)
   - for each profile in `Profile:` every file of its `PROFIL.md` table at its target (byte compare); for profiles **not** listed: none of their files present
   - `docs/Kuerzel-Legende.md`, `docs/Mensch-Aufgaben.md`, `docs/Budget-und-Dienste.md`, `docs/Freigaben-Konfig.md`
   - CI workflow with a lint step; `package.json` scripts `typecheck`, `lint`, `test`, `test:e2e`, `build`
   - `.env.local.example`, `CLAUDE.md` with `MAX_PARALLEL_BUILDERS` and the `Profile:` line
   Prüfsatz: the table has no ✗ and was produced from a directory comparison (`diff <(ls kit/…) <(ls project/…)`), not from this list alone.
5. Commit and push the verified state.

## Handoff
> "Fundament steht und ist abgenommen (Zugriffsschutz-Test bestanden, alle Kit-Dateien vorhanden). Nächster Schritt: `/requirements` mit deiner Projektidee — ab dann übernimmt der Product Manager."
