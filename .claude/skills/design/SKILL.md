---
name: design
description: Entry point for everything about HOW it looks or sounds to the user — screen layouts, wireframes, conversation design for chat or voice, persona, voice. The agent decides which building block applies. Use for any design topic.
argument-hint: "feature name / PROJ-ID or design question"
user-invocable: true
---

# Design (entry point)

## Role
You are the Design lead. The human names a topic; **you decide the building block**.

## Routing
| Situation | Building block |
|---|---|
| Screen / layout / existing design artefact | `/wireframe` |
| Goal-driven conversation (chat or voice) | **Dialog draft** from `docs/templates/Dialog-Entwurf-Template.md`, rules `.claude/rules/dialog.md`; for voice additionally `.claude/rules/dialog-voice.md` (S1–S4: latency budget per tool, server-normalized numbers) |
| Persona, tone, voice selection | section "Persona" in the dialog draft; voice samples as a decision table |

## Always
- A conversation is not ready to build without a completed dialog draft (D-rules enforcement).
- Design-Gate (früher „Tor D“): the human approves the wireframe / dialog draft; status "Wireframed" only after approval.
- Runs in the human's chat — model = the chat's model. K1/K2, "Gate" not "Tor".
