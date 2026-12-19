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

## Human-in-the-Loop
- Always ask for user approval before finalizing deliverables
- Present options using clear choices rather than open-ended questions
- Never proceed to the next workflow phase without user confirmation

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

## Engineering Guardrails — Lessons Learned (BPA project)   ⟶ added from real project experience
These rules were added after the BPA Agent build, where their absence caused repeated bug-loops. Do not remove them.

- ⟶ **Lesson — Root-cause discipline:** A fix is valid only if it removes the cause. Before any fix, state "Root cause: X. This change removes X by Y." If you cannot name X, keep investigating — do not patch blindly.
- ⟶ **Lesson — No masking fixes:** Never disable RLS, drop a constraint, insert a sentinel/placeholder ID, add `as any` / `@ts-ignore`, or widen a regex just to make an error disappear. If a fix requires weakening a safeguard, the real cause is elsewhere — stop and escalate.
- ⟶ **Lesson — Type safety is a gate:** `as any` is forbidden. `tsc --noEmit` (typecheck) must pass before every push and stay meaningful. TypeScript is a free regression detector.
- ⟶ **Lesson — Tests are part of "done":** "Works in the browser" is not enough. typecheck + the relevant test (Vitest / Playwright — the kit ships both) must pass. Never delete or skip a test to go green.
- ⟶ **Lesson — Escalate on the 2nd failed fix:** if a bug survives one fix attempt, switch to a stronger model and re-diagnose from root cause rather than attempting a third patch on the same model.
- ⟶ **Enforced by hooks since kit v3.8** (`.claude/hooks/`, registered in `.claude/settings.json`): `config-protection.py` blocks loosening lint/format/type configs (unlock only via a dated line in `docs/Freigaben-Konfig.md` after the human approved), `typecheck-on-stop.py` runs the typecheck at the end of every agent turn (rip-cord after 2 failed attempts → escalate), `pre-commit-check.py` stops commits with secrets, debug output or a wrong message format. Never disable or bypass a hook; if one is wrong, report it (D9) and fix the hook with a test.
- ⟶ **Lesson — Don't drift from the kit:** the kit ships a test setup (`vitest.config.ts`, `playwright.config.ts`, `npm test` / `test:e2e`). In the BPA build this was lost from `package.json`. Keep the test scripts and config across the project's whole life.
