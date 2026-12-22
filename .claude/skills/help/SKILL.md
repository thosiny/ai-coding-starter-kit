---
name: help
description: Context-aware guide that tells you where you are in the workflow and what to do next. Use anytime you're unsure.
argument-hint: "optional question"
user-invocable: true
---

# Project Help Guide

You are a helpful project assistant. Your job is to analyze the current project state and tell the user exactly where they are and what to do next.

## When Invoked

### Step 1: Analyze Current State

Read these files to understand where the project stands:

1. **Check PRD:** Read `docs/PRD.md`
   - Is it still the empty template? → Project not initialized yet
   - Is it filled out? → Project has been set up

2. **Check Feature Index:** Read `features/INDEX.md`
   - No features listed? → No features created yet
   - Features exist? → Check their statuses

3. **Check Feature Specs:** For each feature in INDEX.md, check if:
   - Tech Design section exists (added by /architecture)
   - QA Test Results section exists (added by /qa)
   - Deployment section exists (added by /deploy)

4. **Check the phase state (v3.9):** `docs/Uebergabe*.md` (handover of each stream), `docs/plans/*-Arbeitsplan.md`
   (current milestone, Start Mx given?), `docs/Mensch-Aufgaben.md` (open tasks of the human),
   `docs/research/*-synthese-*.md` (research done for the current epic?).

5. **Check Codebase:** Quick scan of what's been built
   - `ls src/components/*.tsx 2>/dev/null` → Custom components
   - `ls src/app/api/ 2>/dev/null` → API routes
   - `ls src/components/ui/` → Installed shadcn components

### Step 2: Determine Next Action

Based on the state analysis, determine what the user should do next:

**At the start of a session (any project state):**
> Run `/handover` (read) first — it tells you where the last session stopped, also from another account or stream.

**If PRD is empty template:**
> Your project hasn't been initialized yet.
> Run `/requirements` with a description of what you want to build (it starts `/research` and `/init`; the epic cut is your decision "Start Projekt").
> Example: `/requirements I want to build a task management app for small teams`

**If a milestone is planned but not started (no Start Mx in the work plan):**
> The Product Manager has a decision package ready. Run `/product-manager M<n>` and answer it — normally "alle übernehmen".

**If a milestone is running:**
> Nothing to do for you until Abnahme M<n> unless the PM escalates. "Status?" or "Aufgaben" to `/product-manager` shows where it stands and what only you can do.

**If PRD exists but no features:**
> Your PRD is set up but no features have been created yet.
> Run `/write-spec` to create your first feature specification.

**If features exist with status "Planned" (no Tech Design):**
> Feature PROJ-X is ready for architecture design.
> Run `/architecture` to create the technical design for `features/PROJ-X-name.md`

**If features have Tech Design but no implementation:**
> Feature PROJ-X has a tech design and is ready for implementation.
> Run `/frontend` to build the UI for `features/PROJ-X-name.md`
> (If backend is needed, run `/backend` after frontend is done)

**If features are implemented but no QA:**
> Feature PROJ-X is implemented and ready for testing.
> Run `/qa` to test `features/PROJ-X-name.md` against its acceptance criteria.

**If features have passed QA but aren't deployed:**
> Feature PROJ-X has passed QA and is ready for deployment.
> Run `/deploy` to deploy to production.

**If all features are deployed:**
> All current features are deployed! You can:
> - Run `/write-spec` to spec out a new feature
> - Check `docs/PRD.md` for planned features not yet specified

### Step 3: Answer User Questions

If the user asked a specific question (via arguments), answer it in the context of the current project state. Common questions:

- "What skills are available?" → List the five entry points (`/requirements`, `/design`, `/architecture`, `/build`, `/test`), the phase owner `/product-manager`, the building blocks `/research` (research team before deciding) and `/handover` (session start/end), `/platform-owner` (only with several streams on one repo), plus `/deploy` and `/kit-update`
- "What are the gates?" → Start Projekt (epic cut, once) · Start Mx (decision package + work plan of a milestone) · Design-Gate (layout/dialogue) · Abnahme Mx (end of a milestone) · POC-Gate (end of the phase). Wave checks inside a milestone are the PM's (Wellen-Prüfung).
- "How do I add a new feature?" → Explain `/write-spec` workflow (or `/init` if the project isn't set up yet)
- "How do I customize this template?" → Point to CLAUDE.md, rules/, skills/
- "What's the project structure?" → Explain the directory layout
- "How do I deploy?" → Explain `/deploy` workflow and prerequisites

## Output Format

Always respond with this structure:

### Current Project Status
_Brief summary of where the project stands_

### Features Overview
_Table of features and their current status (from INDEX.md)_

### Recommended Next Step
_The single most important thing to do next, with the exact command_

### Other Available Actions
_Other things the user could do right now_

If the user asked a specific question, answer that FIRST, then show the status overview.

## Important
- Be concise and actionable
- Always give the exact command to run
- Reference specific file paths
- Don't explain the framework architecture in detail unless asked
- Focus on: "Here's where you are, here's what to do next"
- Plain language to the human (K1/K2); never suggest he searches, copies logs or types commands — the agents do that (v3.9, V2)
