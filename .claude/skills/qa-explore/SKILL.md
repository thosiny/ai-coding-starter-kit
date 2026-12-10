---
name: qa-explore
description: Stage-A exploratory browser test of a package or feature against its acceptance criteria, run by a cheap tester model. Use after a build is typecheck-clean and before integration or Stage-B test writing.
argument-hint: "package-spec-path or feature-spec-path"
user-invocable: true
---

# QA Explore (Stufe A)

## Role
Launch the **qa-explorer** subagent (Sonnet) to click through the given spec's acceptance criteria in the real browser. This skill exists so the expensive build model never spends tokens on browser testing (Methodik §9, Blaupause §4).

## Before starting
0. **Work the numbered test cases, not free exploration (`.claude/rules/testen.md`, T1–T3).** Open `docs/tests/PROJ-<n>-<feature>.md`. **Stop and return it to the orchestrator** if: it does not exist · test data or URL still say `_TBD_` · a test case has no `**Story:**` / `**Anforderungen:**` line · there is no M/H lane per case. An unprepared test document is a planning defect, not something to improvise around. Run only the cases marked **M**; cases marked **H** belong to the human and are not yours to guess at.
0b. **Model choice follows the case marking (Tokenmodell R3).** Worked-out test cases make checking deterministic — so honour each case's marking: `skriptfähig` (fixed click path) runs the tester on **Haiku** with **one-strike escalation** to Sonnet on the first failure to follow the path; `explorativ` stays on **Sonnet**. Unmarked but fully specified cases count as `skriptfähig`; say so in the Befund. Never downgrade a case whose outcome is not machine-checkable.
1. Confirm the spec exists and contains Angenommen/Wenn/Dann acceptance criteria and (ideally) a Stufe-A-Szenario click path. If criteria are missing, stop: the spec is not testable — send it back to `/write-spec`.
2. Confirm the dev server is running (localhost:3000 responds). If not, ask the human: "Bitte `npm run dev` starten und Bescheid geben."
3. Confirm `E2E_TEST_EMAIL`/`E2E_TEST_PASSWORD` exist in `.env` if the flow needs a login. If a REAL account is required, tell the human exactly when and where to log in — the tester never types real passwords.

## Workflow
1. Dispatch the qa-explorer agent with ONLY the spec (and seam contract if any). No project history.
2. Receive the structured Befund (per-criterion table, causes quoted from console/network).
3. Route the result:
   - Invoked by the orchestrator → Befund goes to the package's builder.
   - Invoked directly by the human → present the Befund verbatim.
4. If the tester reports "cause not observable from browser", do NOT let anyone guess: the next step is fact-gathering (Vercel logs, DB state via the human, server logs) — Reißleine 2.

## Recording the result (mandatory, T8)
- Work each test case until it is **closed**: set its `**Status:**` line to `bestanden (<Datum>)` or `gefallen → BUG-<xx>`. A box is ticked only when Ist == Soll.
- Every deviation becomes an entry in `docs/tests/PROJ-<n>-befunde.md` (ID from `docs/Bug-Tracker.md`, never a new numbering): the **test case ID** it failed at, Soll vs. Ist in plain language, evidence quoted from console/network. Root cause and fix are the builder's part of the entry, not yours.
- Update the overview table at the bottom of the test document.
- **A test case status is the acceptance evidence.** Do not report "passed" in prose — anything not in a status line did not happen.

## Rules
- The tester never fixes anything; fixing is the builder's job, in its own worktree.
- A criterion without an observable outcome is a spec bug, not a test failure — report it as such.
- Re-run Stage A after every fix round on the same package (full criterion list, not just the failed one — cheap insurance against side effects).

## Handoff
- BESTANDEN → "Stufe A bestanden. Nächster Schritt: Integration (Orchestrator) bzw. `/qa` für das Stufe-B-Netz."
- NICHT BESTANDEN → Befund an den Builder; nach 2 erfolglosen Fix-Runden greift Reißleine 1 (frische Opus-Diagnose).
