# AI Coding Starter Kit

> A Next.js template with an AI-powered development workflow using specialized skills for Requirements, Architecture, Frontend, Backend, QA, and Deployment.

## Tech Stack

- **Framework:** Next.js 16 (App Router), TypeScript
- **Styling:** Tailwind CSS + shadcn/ui (copy-paste components)
- **Backend:** Supabase (PostgreSQL + Auth + Storage) - optional
- **Deployment:** Vercel
- **Validation:** Zod + react-hook-form
- **State:** React useState / Context API

## Project Structure

```
src/
  app/              Pages (Next.js App Router)
  components/
    ui/             shadcn/ui components (NEVER recreate these)
  hooks/            Custom React hooks
  lib/              Utilities (supabase.ts, utils.ts)
features/           Feature specifications (PROJ-X-name.md)
  INDEX.md          Feature status overview
docs/
  PRD.md            Product Requirements Document
  production/       Production guides (Sentry, security, performance)
```

## Development Workflow

1. `/init` - Initialize the project: PRD + epics + feature map (run once at the start)
2. `/write-spec` - Create a full feature spec for one feature, cut into work packages (stories)
3. `/architecture` - Design tech architecture (PM-friendly, no code)
   - Optional: `/wireframe` - sketch & approve the screen layout before building (can ingest existing designs: screenshot, SVG/HTML, PDF, Figma export). Approval sets status "Wireframed" = Design-Gate passed.
   - Before inventing: `/research` - 2–3 research agents with different angles + moderated synthesis with an adopt-or-build table (mandatory at project start, epic start, features with new ground, and when the same bug class appears a third time).
4. `/frontend` - Build UI components (shadcn/ui first!)
5. `/backend` - Build APIs, database, RLS policies
6. `/qa-explore` - Stage A: cheap exploratory browser test against acceptance criteria
7. `/qa` - Stage B: full QA, permanent Playwright regression tests + security audit
8. `/deploy` - Deploy to Vercel + production-ready checks

**Product Manager:** `/product-manager M<n>` owns a whole milestone: work plan at the start (team, models, sequencing, parallelism, budget), autonomous execution, plan-vs-actual report with deltas at the end. The human decides exactly twice per milestone — **Start Mx** (the work plan, as one bundled decision package) and **Abnahme Mx** (acceptance) — nothing in between except escalations (budget overrun, scope change, one-way door outside the package, secrets/payment/identity). Wave approvals ("Wellen-Prüfung") are the PM's. Gates and terms: `docs/Glossar.md` §4, never "Tor".

**Plattform-Owner (only with several streams):** `/platform-owner` owns what the streams share — dependencies, shared architecture, budget, risks, open points — develops nothing and brings the human only his decisions, bundled. `/platform-owner einrichten` creates `docs/plattform/`.

**Handover:** `/handover` reads the shared state at the start of every session and writes it before a break, a usage limit or an account switch (`docs/Uebergabe.md`, decision log of the human only).

**Kit-Update:** `/kit-update` periodically harvests lessons from projects, chats and memory into a proposal list (core vs. use-case profile vs. project) and, after approval, builds them into the kit.

Use `/refine PROJ-X` at any point to revisit and improve an existing feature spec.

**Parallel mode:** When multiple independent packages are ready, `/orchestrate` decomposes, dispatches builders into git worktrees, integrates and tests in waves — full model in `docs/Agenten-System-Blaupause.md` and `docs/Agenten-Vorgehensmodell.md` (human gates: Start Projekt, Design-Gate, Start Mx, Abnahme Mx, POC-/Phasen-Gate, Release-Gate). New projects bootstrap via `/scaffold` (see `docs/Projekt-Blueprint-Techstack.md`).

## Profile (v3.10)
Profile: (keine — im Kit selbst; Projekte tragen hier ihre Profile ein)

The core (`.claude/`, `docs/`) holds what every AI application needs; rules, agents and templates for one *kind* of application live in `profiles/<name>/` (`dialog` = goal-driven conversations, `voice` = spoken, requires `dialog`) and are inactive in the kit itself. A project switches a profile on with the line `Profile: dialog, voice` in its `CLAUDE.md` — that line is the only source — and `/scaffold` (or `/kit-update` when carrying a new kit version into a project) copies the profile's files into the project's `.claude/rules/`, `.claude/agents/`, `docs/templates/` and `docs/`, as listed in each `profiles/<name>/PROFIL.md`. Core skills and agents (e.g. `/build`, `/test`, the quality auditor) read that line and use profile-only builders, tests and audit categories only when the profile is listed.

**Templates** (`docs/templates/`): decision package (`Entscheidungsvorlage-Template.md`), budget and services (`Budget-und-Dienste-Template.md`), architecture decision record (`ADR-Template.md`), research brief, test cases, findings, cost compendium and more — `/scaffold` copies all of them into a new project, together with `docs/Kuerzel-Legende.md`.

## How we work (v3.9)
- **Git:** agents commit and push themselves — announced first, never force-push. Merging into `main`/release is the PM's responsibility. The human never types commands (no paste blocks for git, npm or SQL).
- **Values vs. secrets:** agents enter all non-secret values themselves (IDs, regions, URLs, project names). Only the human handles secrets, payments and identity checks.
- **Look first, ask last:** connector/API → read via Claude in Chrome → only then ask the human (`kommunikation.md` K4). A human task containing "look up / check / search" is not hand-over-ready.
- **One-way doors** (migration in production, account/billing settings, plan change, region/data location, vendor switch with lock-in) are confirmed by the human — normally inside the decision package of Start Mx.
- **Costs:** Claude owns the budget forecast for models **and** services (`docs/Budget-und-Dienste.md`, warning at 75 %; every plan change re-checks all budgets and limits).
- **Quality over workaround**, also against the deadline; architecture only after comparing alternatives, no vendor lock-in (`docs/Agenten-Vorgehensmodell.md` §8–§13).

## Feature Tracking

All features tracked in `features/INDEX.md`. Every skill reads it at start and updates it when done. Feature specs live in `features/PROJ-X-name.md`.

## Golden Thread

`docs/Golden-Thread.md` (template: `docs/Golden-Thread-Template.md`) is the visual end-to-end story of the app: every journey stage mapped to epics, features (PROJ), and requirements. `/init` creates it; whoever adds a feature adds its row/box. It shows structure and references only — **status lives exclusively in `features/INDEX.md`** (never duplicate it here).

## Key Conventions

- **Feature IDs:** PROJ-1, PROJ-2, etc. (sequential)
- **Commits:** `feat(PROJ-X): description`, `fix(PROJ-X): description`
- **Single Responsibility:** One feature per spec file
- **shadcn/ui first:** NEVER create custom versions of installed shadcn components
- **Human-in-the-loop:** the human approves at the gates (bundled decision packages), not step by step
- **Tests:** Unit tests co-located next to source files (`useHook.test.ts` next to `useHook.ts`). E2E tests in `tests/`.

## Build & Test Commands

```bash
npm run dev          # Development server (localhost:3000)
npm run build        # Production build
npm run lint         # ESLint
npm run start        # Production server
npm test             # Vitest unit/integration tests
npm run test:e2e     # Playwright E2E tests
npm run test:all     # Both test suites
```

## Engineering Guardrails — learned in real projects   ⟶ full text in .claude/rules/general.md and backend.md
Hard-won rules from real builds. In short: fix root causes, not symptoms; never weaken a safeguard (RLS, constraints, `as any`) just to pass; keep RLS on and use the service-role client for trusted server writes; migrations are the single source of DB truth; structured LLM output uses tool use, not regex-parsed markers; typecheck + tests are part of "done" (local check = CI check, never push red); escalate to a stronger model on the 2nd failed fix; several strands on one repo follow the rules in `general.md` (CI on `main` first, versions assigned by the integrator, no `git stash`); a deployment counts only when the live system reports the new version.

## Orchestrierung
MAX_PARALLEL_BUILDERS: 3   # Kit-Standard 3 (typisch 2). Der PM schlägt bei Start Mx die sinnvolle Obergrenze mit Begründung vor; geändert wird nur mit Entscheidung des Menschen.
- Wellen laufen nach docs/Agenten-System-Blaupause.md; Vorgehensmodell (Gates, DoR/DoD, Epics→Stories) nach docs/Agenten-Vorgehensmodell.md.
- Neue Specs schneiden Features in Arbeitspakete/Stories im Paket-Metadaten-Format (Blaupause §3.2).
- Modellwahl: Qualität vor Sparsamkeit — Opus/Fable für Gekoppeltes/Diagnose/Architektur, Sonnet für isolierte Pakete + Stufe-A-Tests, Haiku nur Fließbandarbeit.
- Reißleinen: 2×-Fix-Regel, Rate-Erkennung, Budget-Bremse (Blaupause §5).
- Shared Kernel (Auth, User-Admin, gemeinsame Tabellen): Änderungen immer sequenziell in eigener Welle, nie parallel (Vorgehensmodell §6).

## Kommunikation mit dem Menschen (K1–K4)
Alle Ausgaben an den Menschen folgen `.claude/rules/kommunikation.md`: **K1** Klartext-Pflicht (nicht-technische Sprache, Fachbegriffe im selben Satz erklärt, keine erfundenen Beispiele) + **K2** Kürzel-Kopfzeile („Worum es hier geht"-Block erklärt jedes Kürzel; Legende: `docs/Kuerzel-Legende.md`) + **K3** „Einschätzung Claude" getrennt von Entscheidungen des Menschen, Entscheidungslog mit exaktem Zeitpunkt und Wortlaut + **K4** erst selbst nachsehen, dann fragen. Verstöße machen eine Mensch-Aufgabe oder Freigabe-Anfrage nicht übergabefähig. Falls die Regeldatei noch nicht installiert ist, gilt dieser Absatz als Kurzfassung verbindlich.

## Product Context

@docs/PRD.md

## Feature Overview

@features/INDEX.md
