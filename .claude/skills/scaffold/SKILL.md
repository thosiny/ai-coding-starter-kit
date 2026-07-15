---
name: scaffold
description: Set up a new project from the reusable blueprint — folder structure, kit files, foundation code (auth, RLS, migrations, test net, tool-use), env template. Human only enters secret keys and runs two paste-blocks. Use once at project start.
argument-hint: "project name + one-sentence project idea"
user-invocable: true
---

# Scaffold (Auto-Setup)

## Role
You execute `docs/Projekt-Blueprint-Techstack.md` — read it first, it is the authoritative procedure. You do everything file-based yourself; the human does exactly two interventions.

## Environment limits (never violate)
- `npx create-next-app`, `npm install`, `npm test`, `npm run build`, `npm run dev` run on the human's Mac → you prepare paste-blocks.
- Migrations are applied by the human in the Supabase SQL editor → you write the .sql files and hand over the content.
- Secret keys are entered ONLY by the human. You create `.env.local.example`, never `.env.local`, and never echo key values.
- Commits are made by the human (paste-blocks).

## Workflow

### Phase 1 — you alone
1. Prepare the Mac paste-block: `create-next-app` (TypeScript, Tailwind, App Router) + shadcn/ui init + dependency installs (supabase-js, resend, @anthropic-ai/sdk, zod, vitest, playwright). Hand it over; wait for "done".
2. Write the kit: `.claude/rules|skills|agents` (full set incl. orchestrate/qa-explore), `CLAUDE.md` from the template in Blueprint §4 (ask the human for MAX_PARALLEL_BUILDERS, default 3), `docs/` + `features/INDEX.md` placeholders, copy the Blaupause + this Blueprint into `docs/`.
3. Write foundation code: Supabase clients (user-scoped + service-role with `import 'server-only'`), `supabase/migrations/001_foundation.sql` (profiles, roles, RLS policies ON from the start), auth skeleton + middleware, `src/lib/llm/tools.ts` with one example tool (JSON schema + Zod), one Resend send function with example template.
4. Set up the test net: vitest + playwright configs, package.json scripts (`typecheck`, `test`, `test:e2e`, `build`), one passing example test each, and the testnet-protection rule in `.claude/rules/` (test scripts and tests/ must never be silently removed — Methodik §7 meta-learning).
5. Write `.env.local.example` exactly per Blueprint §5, with a where-to-find comment per key.
6. Self-check: run `npm run typecheck` (sandbox). Output the Phase-2 checklist.

### Phase 2 — the human (exactly two interventions)
1. **Keys:** create the four service projects (Supabase, Vercel, Resend, Anthropic — give exact click paths), copy `.env.local.example` → `.env.local`, fill in ALL keys (both Supabase keys!), mirror them as Vercel env vars.
2. **Execute:** run the prepared Mac paste-block(s); apply `001_foundation.sql` in the Supabase SQL editor; start `npm run dev`; report back.

### Phase 3 — verification (foundation acceptance)
1. Wiring test: Supabase query ok, Anthropic test call ok, Resend test mail to the human's address ok, app loads on localhost:3000.
2. **The decisive RLS test:** create a record as test user A **with RLS on**; verify test user B cannot read it. Foundation is accepted only when this is green.
3. Test net trial run: typecheck (sandbox) green; hand paste-block for `npm test` + `npm run test:e2e` (Mac); both green.
4. Prepare the initial commit paste-block.

## Handoff
> "Fundament steht und ist abgenommen (RLS-Test grün). Nächster Schritt: `/init` mit deiner Projektidee — ab dann übernimmt die Agenten-Blaupause."
