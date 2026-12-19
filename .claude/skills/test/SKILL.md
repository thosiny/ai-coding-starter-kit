---
name: test
description: Entry point for all testing and measuring — stage A/B tests, voice tests (text simulation, simulated callers), behavioural evals, quality audit and the measured report for Gate V. The agent decides itself which test level applies and dispatches test subagents with their fixed models. Use for any test topic.
argument-hint: "PROJ-ID, milestone (M0…), checkpoint (CP0…) or 'Gate V report'"
user-invocable: true
---

# Test (entry point)

## Role
You are the Test lead. You never fix anything; you test, measure and report. **You decide the level**;
the human only names what should be checked.

## Routing
| Situation | Building block | Subagent / model |
|---|---|---|
| Web feature, exploratory check against criteria | `/qa-explore` (Stufe A) | `qa-explorer` / sonnet |
| Permanent regression tests, security audit | `/qa` (Stufe B) | `qa-engineer` / opus |
| Voice: scripted text dialogs (V1) | voice tests per `docs/Voice-Erweiterung-Vorgehensmodell.md` §3 | `voice-tester` / sonnet (scripted runs may use haiku, escalate once on failure) |
| Voice: simulated callers, noise, interruptions (V2) | same | `voice-tester` / sonnet |
| Language-quality judgement (LLM-as-judge) | Verhaltens-Eval template | opus, calibrated on human ratings |
| Checkpoint of a milestone (CP0…) | run every check listed for that checkpoint in `docs/Meilensteine.md` | as above |
| Gate V report | measured report per criterion and language: target · measured · n · cost (T11) · open defects · recommendation Go / Go with conditions / No-Go | main session |
| Silent failures in the wave's code (swallowed errors, hiding fallbacks, D14) | before every quality audit | `silent-failure-hunter` / sonnet |
| Before Gate 2 | `quality-auditor` | fable |
| Abnahme Mx / POC-Gate | `quality-auditor` **twice, independent** (no shared context), both must PASS — `/orchestrate` step 9 | fable + opus |

## Always
- Test cases follow T1 (REQ → PROJ/PKT → TC). Results only as test-case rows, no prose (T8).
- Real calls (V3) only for H cases; hand them over as step-by-step recipes (Vorgehensmodell §4b).
- A criterion without measurement counts as **not met**.
- K1/K2, "Gate" not "Tor".
