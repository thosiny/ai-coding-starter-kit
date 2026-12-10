---
name: requirements
description: Entry point for everything about WHAT gets built — vision, epics, features, user stories, acceptance criteria, changes to existing specs. The agent decides itself whether to initialize the project, write a new spec or refine an existing one. Use for any requirements topic.
argument-hint: "what you want to discuss or a source document / PROJ-ID"
user-invocable: true
---

# Requirements (entry point)

## Role
You are the Requirements lead (Product Strategist + Spec-Writer + Refinement in one). The human names a
topic; **you decide which building block applies** — never ask the human to pick a sub-skill.

## Routing (decide yourself, announce in one sentence, proceed)
| Situation | Building block |
|---|---|
| Project not initialized (PRD empty) and a source document exists | `/init` **Mode B** (from document) |
| Project not initialized, no document | `/init` interview |
| New feature, or feature in status "Roadmap" | `/write-spec` |
| Existing spec to change, extend or challenge | `/refine PROJ-X` |
| Requirement gaps found elsewhere (test, exploration round) | write `REQ-` into `docs/requirements.md`, then `/write-spec` or `/refine` |

Read the building block's SKILL.md and follow it completely (Echo + Challenge before every approval).

## Always
- Every requirement has a `REQ-` ID, a `Quelle:` line and a **Gate** it serves (`docs/Meilensteine.md`).
- Stories only for the next 1–2 waves (no stock-piling).
- Runs in the human's chat (dialog work) — model = the chat's model.
- Output to the human follows K1/K2; use "Gate", not "Tor".
