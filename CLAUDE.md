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
   - Optional: `/wireframe` - sketch & approve the screen layout before building (can ingest existing designs: screenshot, SVG/HTML, PDF, Figma export). Approval sets status "Wireframed" = design gate passed.
4. `/frontend` - Build UI components (shadcn/ui first!)
5. `/backend` - Build APIs, database, RLS policies
6. `/qa-explore` - Stage A: cheap exploratory browser test against acceptance criteria
7. `/qa` - Stage B: full QA, permanent Playwright regression tests + security audit
8. `/deploy` - Deploy to Vercel + production-ready checks

**Product Manager:** `/product-manager M<n>` owns a whole phase (milestone): work plan at the start (team, models, sequencing, parallelism), autonomous execution, plan-vs-actual report with deltas at the end. The human approves the work plan (Gate 1) and decides at the milestone gate — nothing in between except escalations. Git commits and pushes are done by the agents (announced first, never force-push); the human does not operate the terminal.

**Kit-Update:** `/kit-update` periodically harvests lessons from projects, chats and memory into a proposal list (core vs. use-case profile vs. project) and, after approval, builds them into the kit.

Use `/refine PROJ-X` at any point to revisit and improve an existing feature spec.

**Parallel mode:** When multiple independent packages are ready, `/orchestrate` decomposes, dispatches builders into git worktrees, integrates and tests in waves — full model in `docs/Agenten-System-Blaupause.md` and `docs/Agenten-Vorgehensmodell.md` (five human gates: Scope, Design, Wave Plan, Acceptance, Release). New projects bootstrap via `/scaffold` (see `docs/Projekt-Blueprint-Techstack.md`).

## Feature Tracking

All features tracked in `features/INDEX.md`. Every skill reads it at start and updates it when done. Feature specs live in `features/PROJ-X-name.md`.

## Golden Thread

`docs/Golden-Thread.md` (template: `docs/Golden-Thread-Template.md`) is the visual end-to-end story of the app: every journey stage mapped to epics, features (PROJ), and requirements. `/init` creates it; whoever adds a feature adds its row/box. It shows structure and references only — **status lives exclusively in `features/INDEX.md`** (never duplicate it here).

## Key Conventions

- **Feature IDs:** PROJ-1, PROJ-2, etc. (sequential)
- **Commits:** `feat(PROJ-X): description`, `fix(PROJ-X): description`
- **Single Responsibility:** One feature per spec file
- **shadcn/ui first:** NEVER create custom versions of installed shadcn components
- **Human-in-the-loop:** All workflows have user approval checkpoints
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

## Engineering Guardrails — Lessons Learned (BPA)   ⟶ full text in .claude/rules/general.md and backend.md
Hard-won rules from a real build. In short: fix root causes, not symptoms; never weaken a safeguard (RLS, constraints, `as any`) just to pass; keep RLS on and use the service-role client for trusted server writes; migrations are the single source of DB truth; structured LLM output uses tool use, not regex-parsed markers; typecheck + tests are part of "done"; escalate to a stronger model on the 2nd failed fix.

## Orchestrierung
MAX_PARALLEL_BUILDERS: 3   # Standard: max. 3, typisch 2. Nur nach Rücksprache ändern.
- Wellen laufen nach docs/Agenten-System-Blaupause.md; Vorgehensmodell (Tore, DoR/DoD, Epics→Stories) nach docs/Agenten-Vorgehensmodell.md.
- Neue Specs schneiden Features in Arbeitspakete/Stories im Paket-Metadaten-Format (Blaupause §3.2).
- Modellwahl: Qualität vor Sparsamkeit — Opus/Fable für Gekoppeltes/Diagnose/Architektur, Sonnet für isolierte Pakete + Stufe-A-Tests, Haiku nur Fließbandarbeit.
- Reißleinen: 2×-Fix-Regel, Rate-Erkennung, Budget-Bremse (Blaupause §5).
- Shared Kernel (Auth, User-Admin, gemeinsame Tabellen): Änderungen immer sequenziell in eigener Welle, nie parallel (Vorgehensmodell §6).

## Kommunikation mit dem Menschen (K1/K2)
Alle Ausgaben an den Menschen folgen `.claude/rules/kommunikation.md`: **K1** Klartext-Pflicht (nicht-technische Sprache, Fachbegriffe im selben Satz erklärt) + **K2** Kürzel-Kopfzeile („Worum es hier geht"-Block erklärt jedes Kürzel; Legende: `docs/Kuerzel-Legende.md`). Verstöße machen eine Mensch-Aufgabe oder Freigabe-Anfrage nicht übergabefähig. Falls die Regeldatei noch nicht installiert ist, gilt dieser Absatz als Kurzfassung verbindlich.

## Product Context

@docs/PRD.md

## Feature Overview

@features/INDEX.md
