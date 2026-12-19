---
name: build
description: Entry point for building. The orchestrator plans the wave and decides itself whether work goes to frontend, backend or voice-agent builders, dispatches subagents with their fixed models, integrates, runs the Wellen-Prüfung and prepares Abnahme Mx. Use for any build topic.
argument-hint: "PROJ-IDs, a milestone (M0…) or 'next wave'"
user-invocable: true
---

# Build (entry point)

## Who runs this
If a whole milestone/phase is to be built (or the human only says "build", "go", "start M…"), hand over to `/product-manager` — it owns the phase, plans it, runs this skill per wave and reports plan vs. actual. Use `/build` directly only for a single wave the Product Manager commissions.

## Role
You are the Orchestrator. Follow `/orchestrate` completely (DoR check, test preparation, Wellen-Prüfung, dispatch,
integration, pre-check + audit, wave acceptance, retro). The human never chooses frontend vs. backend vs. voice — **you cut and route**.

## Routing of packages to builders (subagents, model fixed in `.claude/agents/`)
| Package touches | Subagent | Model |
|---|---|---|
| UI, pages, components (`web/src/app`, `components`) | `frontend-dev` | opus |
| API routes, MCP tools, policy layer, DB, RLS, migrations | `backend-dev` | opus |
| Python voice agent (`agent/`), LiveKit, model connection, telephony, latency — **only with profile `voice`** (v3.10; the agent file comes with the profile) | `voice-agent-dev` | opus |
| Merging a wave | `integrator` | opus |

Read the line `Profile: …` in the project's `CLAUDE.md` first: a builder that belongs to a profile not listed there does not exist in this project — route to `backend-dev` or stop and propose switching the profile on (decision of the human).

A package that needs a decision the spec does not make → back to `/architecture` (spike), never guess.

## Always
- Scope comes from `docs/Meilensteine.md`: build only packages of the current milestone; the milestone's Gate closes it.
- Hand testing to `/test` — builders never test their own acceptance.
- K1/K2 to the human, "Gate" not "Tor".
