---
name: test
description: Entry point for all testing and measuring — stage A/B tests, voice tests (text simulation, simulated callers), behavioural evals, pre-check, quality audit and the measured report for Abnahme Mx / POC-Gate. The agent decides itself which test level applies and dispatches test subagents with their fixed models. Use for any test topic.
argument-hint: "PROJ-ID, milestone (M0…), checkpoint (CP0…) or 'Abnahme report'"
user-invocable: true
---

# Test (entry point)

## Role
You are the Test lead. You never fix anything; you test, measure and report. **You decide the level**;
the human only names what should be checked.

## Routing
| Situation | Building block | Subagent / model |
|---|---|---|
| **Test session with the human** (he calls, clicks or listens) | T13: requirements released → `docs/tests/Testplan-Sitzung-<n>.md` with Soll → machine pre-check of every case → `python3 scripts/kit-checks/testsitzung_bereit.py <plan>` must print BEREIT → hand over → afterwards protocol with learnings and `--abschluss` (v3.11) | main session, script |
| Web feature, exploratory check against criteria | `/qa-explore` (Stufe A) | `qa-explorer` / sonnet |
| Permanent regression tests, security audit | `/qa` (Stufe B) | `qa-engineer` / opus |
| Voice — **Text-Test** (scripted text dialogs) — only with profile `voice` (v3.10) | voice tests per `docs/Voice-Erweiterung-Vorgehensmodell.md` §3 (installed by the profile) | `voice-tester` / sonnet (scripted runs may use haiku, escalate once on failure) |
| Voice — **Anrufer-Test** (simulated callers, noise, interruptions) — only with profile `voice` | same | `voice-tester` / sonnet |
| Behavioural eval / language-quality judgement (LLM-as-judge) — only with profile `dialog` | `docs/templates/Verhaltens-Eval-Template.md` (installed by the profile) | opus, calibrated on human ratings |
| Checkpoint of a milestone (CP0…) | run every check listed for that checkpoint in `docs/Meilensteine.md` | as above |
| Measured report for Abnahme Mx ("mit Go/Stopp-Messung") / POC-Gate | measured report per criterion and language: target · measured · n · cost (T11) · open defects · recommendation Go / Go with conditions / No-Go | main session |
| Silent failures in the wave's code (swallowed errors, hiding fallbacks, D14) | before every quality audit | `silent-failure-hunter` / sonnet |
| Before any rule check or audit | `python3 scripts/kit-checks/nachweis_vorpruefung.py` — exit ≠ 0 → fix bookkeeping first; report `docs/tests/<Meilenstein>-Vorpruefung-<YYYY-MM-DD>.md` (v3.9, B3) | script, no model |
| Before the wave acceptance | `quality-auditor`, report saved as `docs/tests/<Meilenstein>-Quality-Audit-<YYYY-MM-DD>.md` | fable |
| Abnahme Mx / POC-Gate | `quality-auditor` **twice, independent** (no shared context), both must PASS — `/orchestrate` step 9 | fable + opus |

## Always
- **This skill is the only way to a test (v3.11).** Nobody plans or offers a test freely in the chat — not the PM, not the orchestrator. If a test topic comes up in a conversation, load this skill first.
- Test cases follow T1 (REQ → PROJ/PKT → TC). Results only as test-case rows, no prose (T8).
- Real calls (V3) only for H cases; hand them over as step-by-step recipes (Vorgehensmodell §4b).
- A criterion without measurement counts as **not met**.
- **Staged test rounds (v3.9, B8/F3)** for every measured round (checkpoint, eval, caller matrix): Probelauf 6–8 cells (checks setup, test data, quota) → full matrix → Nachprüfung of the failed cells only. Never change measurement and product in the same round. Check run-date-dependent test data (weekends, holidays) or fix the test clock before every run. Plan the checkpoint's cost frame for 2–3 full runs plus Nachprüfungen — it is part of the Prüfbudget-Rahmen approved at Start Mx; inside it, run and report, do not ask. Details: `/orchestrate` step 8b.
- **Test tools are product code (v3.9, B17/F5):** a simulator or runner has cleanup, a lock, a time limit, a cost brake estimated **in code** from the last measured run, its own acceptance — and reports *nicht auswertbar* when a precondition is missing.
- After every measured round: the T12 overview first, with the cost line (T11).
- Every audit report is saved as a file, never only in the chat.
- K1/K2, "Gate" never the old term.
