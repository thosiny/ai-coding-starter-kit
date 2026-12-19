# General Project Rules

## New Project Detection (MANDATORY)
Before starting ANY work, check if the project has been initialized:
1. Read `docs/PRD.md` - if it still contains placeholder text like "_Describe what you are building_", the project is NOT initialized
2. Read `features/INDEX.md` - if the features table is empty, no features have been defined

**If the project is not initialized:**
- Do NOT write any code or create any components
- Do NOT skip ahead to implementation
- Instead, tell the user: "This project hasn't been set up yet. Let's start by defining what you want to build. Run `/init` with a description of your idea (e.g. `/init I want to build a task management app`)."
- If the user already described their idea in the current message, run `/init` automatically with their description

**If the project is initialized but the user requests a feature not yet in INDEX.md:**
- Guide them to run `/write-spec` first to create the feature spec before any implementation

## Feature Tracking
- All features are tracked in `features/INDEX.md` - read it before starting any work
- Feature specs live in `features/PROJ-X-feature-name.md`
- Feature IDs are sequential: check INDEX.md for the next available number
- One feature per spec file (Single Responsibility)
- Never combine multiple independent functionalities in one spec

## Git Conventions
- Commit format: `type(PROJ-X): description`
- Types: feat, fix, refactor, test, docs, deploy, chore
- Check existing features before creating new ones: `ls features/ | grep PROJ-`
- Check existing components before building: `git ls-files src/components/`
- Check existing APIs before building: `git ls-files src/app/api/`
- **Git ownership (v3.9, B1):** agents commit and push themselves — announced first, never `--force`.
  Merging into `main` / a release branch is the Product Manager's responsibility (via the integrator).
  The human never types or pastes git, npm or SQL commands. Check: a hand-over to the human that
  contains a command block for him to run is not hand-over-ready (see also `kommunikation.md` K4).
- **Never push a state with failing tests (v3.9, C2):** typecheck and the relevant tests run before
  every push; a red result is fixed or the commit stays local. "Will fix in the next commit" is not
  allowed on a shared branch.

## Human-in-the-Loop
- The human decides at the gates (Start Projekt, Design-Gate, Start Mx, Abnahme Mx, POC-/Phasen-Gate,
  Release-Gate — see `docs/Glossar.md` §4). Each decision comes as **one bundled decision package**
  with options, a recommendation, cost and consequences (`docs/Agenten-Vorgehensmodell.md` §8).
- Within an approved package (budget, scope, project intent) the Product Manager decides and acts
  without asking again; wave approvals ("Wellen-Prüfung") are his. Escalate only for: budget overrun,
  scope change, a one-way door outside the package, secrets / payment / identity.
- Present options using clear choices rather than open-ended questions
- Never move to the next milestone without the human's decision at its gate

## Status Updates (MANDATORY - Write-Then-Verify)
After completing work on any feature, you MUST update tracking files. Follow this exact sequence:

1. **Read** the feature spec (`features/PROJ-X-*.md`) and `features/INDEX.md` BEFORE editing
2. **Write** your changes using the Edit tool — do NOT just describe what you would write
3. **Re-read** the file AFTER editing to verify the changes are actually present
4. **If changes are missing**, repeat step 2 — never claim updates were made without verifying

**What to update in the feature spec:**
- Status field in the header (Planned → In Progress → In Review → Deployed)
- Implementation notes: what was built, what changed, any deviations from the original spec
- Bug fixes or design changes discovered during implementation

**What to update in `features/INDEX.md`:**
- Feature status column must match the feature spec header
- Valid statuses: Roadmap → Planned → Architected → Wireframed (optional) → In Progress → In Review → Approved → Deployed
  - **Roadmap**: after `/init` — feature identified, no spec file yet
  - **Planned**: after `/write-spec`
  - **Architected**: after `/architecture`
  - **Wireframed** (optional): after `/wireframe` — screen layout sketched and approved before build
  - **In Progress**: after `/frontend` or `/backend` starts
  - **In Review**: after `/qa` starts
  - **Approved**: after `/qa` passes (no critical/high bugs)
  - **Deployed**: after `/deploy`

**NEVER do this:**
- Do NOT say "I've updated the feature spec" without actually calling the Edit tool
- Do NOT summarize changes in chat as a substitute for writing them to the file
- Do NOT skip updates because "it's obvious" or "minor"

## File Handling
- ALWAYS read a file before modifying it - never assume contents from memory
- After context compaction, re-read files before continuing work
- When unsure about current project state, read `features/INDEX.md` first
- Run `git diff` to verify what has already been changed in this session
- Never guess at import paths, component names, or API routes - verify by reading

## Handoffs Between Skills
- After completing a skill, suggest the next skill to the user
- Format: "Next step: Run `/skillname` to [action]"
- Handoffs are always user-initiated, never automatic

## Engineering Guardrails — learned in real projects   ⟶ added from real project experience
These rules were added after real builds (first: a business-process-analysis agent), where their absence caused repeated bug-loops. Do not remove them.

- ⟶ **Lesson — Root-cause discipline:** A fix is valid only if it removes the cause. Before any fix, state "Root cause: X. This change removes X by Y." If you cannot name X, keep investigating — do not patch blindly.
- ⟶ **Lesson — Root-cause claims are checked against primary data (v3.9, F2):** before merging a fix, the Product Manager / integrator verifies a sub-agent's stated cause against primary data (database rows, logs, telemetry, the failing test output). A sub-agent without data access delivers a **check path** (which field, which query) instead of a verdict; the PM runs it. Evidence: in a real project a fix agent first named a wrong cause; a database cross-check refuted it before the merge. Check: every BUG entry's cause line says "belegt (<source>)" or "Vermutung".
- ⟶ **Lesson — Same pattern in several places → one place (v3.9, B19):** when a bug is fixed in one copy of a pattern (logging, argument validation, a list of reasons, a tool loop), search for **all** copies before closing the bug and pull them into **one** shared function or list. Evidence: the same log pattern sat in 25 places; a second list of ticket reasons and a validator that did not know newer tools each produced a repeat bug. Check: the fix commit names the search (pattern + number of hits). Merging copies of shared code is Shared-Kernel work (own, sequential wave).
- ⟶ **Lesson — No masking fixes:** Never disable RLS, drop a constraint, insert a sentinel/placeholder ID, add `as any` / `@ts-ignore`, or widen a regex just to make an error disappear. If a fix requires weakening a safeguard, the real cause is elsewhere — stop and escalate.
- ⟶ **Lesson — Type safety is a gate:** `as any` is forbidden. `tsc --noEmit` (typecheck) must pass before every push and stay meaningful. TypeScript is a free regression detector.
- ⟶ **Lesson — Tests are part of "done":** "Works in the browser" is not enough. typecheck + the relevant test (Vitest / Playwright — the kit ships both) must pass. Never delete or skip a test to go green.
- ⟶ **Lesson — Local check = CI check (v3.9, B18):** the commands an agent runs locally before "done" are the **same** commands CI runs (one script, e.g. `npm run check`, used by both). Tests carry no hidden environment assumptions: no locally installed tools the CI lacks, no database-version-specific error codes without a note, no fixed dates compared against `now()`. Evidence: four red CI phases in one project had exactly this cause (local type check only, a DB error code, a silently used local media tool, a fixed date). Check: CI config and the local check script call the same entry point.
- ⟶ **Lesson — Escalate on the 2nd failed fix:** if a bug survives one fix attempt, switch to a stronger model and re-diagnose from root cause rather than attempting a third patch on the same model. *Evidence (v3.9, F7):* in a real project a bug survived the first fix; the re-diagnosis on a stronger model found two causes the first attempt had missed.
- ⟶ **Quality over workaround — also against the deadline (v3.9, B23):** a deadline never justifies a workaround that masks the cause. Speed-ups are allowed only without a workaround; if the clean fix costs noticeably more time, the PM re-plans and reports it (escalation only above 25 % schedule overrun). Evidence: after the 2nd failed fix a conversation ending was redesigned (+43 % time, approved) instead of a third patch — the bug did not return.
- ⟶ **Gaps are reported, never filled (core principle, v3.10):** when data, a lookup or a precondition is missing, the only valid outcome is *empty + finding*, never *plausible + silence* — for code, models and checks alike (a check without its precondition reports "not checkable", never "OK"). Dialog projects find the detailed form as D14 in profile `dialog`. Wherever the core cites "(D14)", this principle is meant.
- ⟶ **Enforced by hooks since kit v3.8** (`.claude/hooks/`, registered in `.claude/settings.json`): `config-protection.py` blocks loosening lint/format/type configs (unlock only via a dated line in `docs/Freigaben-Konfig.md` after the human approved), `typecheck-on-stop.py` runs the typecheck at the end of every agent turn (rip-cord after 2 failed attempts → escalate), `pre-commit-check.py` stops commits with secrets, debug output or a wrong message format. Never disable or bypass a hook; if one is wrong, report it (a lock can err in both directions — check the normal case too) and fix the hook with a test.
- ⟶ **Lesson — Don't drift from the kit:** the kit ships a test setup (`vitest.config.ts`, `playwright.config.ts`, `npm test` / `test:e2e`). In a real build this was lost from `package.json`. Keep the test scripts and config across the project's whole life.

## Mehrere Agenten / Stränge auf einem Repo — several agents / strands on one repo (v3.9, B4, K-T1, F11)
Applies whenever more than one builder, worktree or work strand (e.g. two milestone streams of
one project) writes to the same repository. Evidence: in a real project two strands on one repo
produced number collisions five times in two days, red CI on `main` caused by the other strand,
and one deployment despite red CI.

- **(a) Wait for CI on `main`:** after every merge into `main`, wait for that CI run to finish
  green before the next merge. Report "green" only with the **run number** (e).
- **(b) Deploy only behind green CI:** check chains run with `set -o pipefail` and steps joined by
  `&&` (never `;`), and the deployment step comes last in that chain — ideally as a script, not as
  a typed command.
- **(c) Number ranges only for BUG/TC numbers:** each parallel agent gets a fixed range of BUG and
  TC numbers in its brief (`docs/Bug-Tracker.md` stays the only place that assigns ranges).
- **(K-T1) Contract, migration and config versions are assigned by the integrator:** builders work
  with a placeholder (e.g. `NNN_<name>.sql`, `contract: <next>`); the final number is set when the
  package is merged, in merge order. Ranges would create gaps where order matters.
- **(d) No `git stash` in parallel worktrees** — stashes are shared across worktrees; use a patch
  file or a WIP commit on the own branch instead.
- **(e) "Green" only with evidence:** every status "tests/CI green" names the run (number or link).
- **(F11) Before deploying a shared state, check the other strand's effect on your channel:** before
  each deployment of a shared `main`, verify that changes of the other strand do not alter your own
  channel/behaviour — compare a snapshot of your instructions, tool definitions **and shared data
  (word lists, configuration)** against the last deployed state. A difference is a finding, not a
  detail.
- **Check:** the integrator's merge report lists, per merge: CI run number, assigned
  versions/numbers, and the snapshot comparison result.

## Deployment counts only when live (v3.9, B5, E13)
A deployment is **done** only when the live system reports the **new code version** (build id,
commit hash or version endpoint) — not when the deploy command returned. Until then a fix is
"merged, not live". Evidence: twice a fix was reported "closed live" while the deploy step had
not run. **Check:** every "live" statement quotes the version reported by the live system; an
automatic post-deploy check that reads it is the target state (full check in the MVP).

