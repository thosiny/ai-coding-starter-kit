---
name: kit-update
description: Periodically harvests what was learned while working with the AI Coding Starter Kit (new or changed rules, skills, templates, glossary terms, work-plan structure, decisions, root causes of bugs, the human's stated working preferences) from project files, past chats and memory, turns it into a reviewed proposal list with a recommendation where each item belongs (general kit core vs. a use-case profile vs. stays in the project), and after the human approves, builds the approved items into the kit itself, verifies, commits and pushes. Also audits the kit for use-case-specific content that sits in the core and proposes moving it into a profile. Use whenever the human says "kit update", "Kit aktualisieren", "Methodik aktualisieren", "Erkenntnisse ins Kit", "lessons learned ins Kit", "retro fürs Kit", "/kit-update", or asks what from the current project should go back into the kit - even if he only says "update the methodology".
argument-hint: "optional: project path or 'since <date>'"
user-invocable: true
---

# Kit Update (harvest lessons → proposal list → build into the kit)

## Why this skill exists
The kit is the human's development methodology for **any** AI application. Every project teaches
something new (a better work-plan structure, a glossary term, a rule born from a bug), but those
lessons stay buried in one project's files and chats unless someone carries them back. At the same
time the kit drifts the other way: rules written for one solution (the BPA agent's dialog rules, the
voice rules) end up in the general core and make every new project inherit things it doesn't need.

This skill does both jobs on a regular rhythm: **carry lessons in, keep the core general.**

The human is the client. He reads one proposal list, approves it (all or selected items), and you do
the rest — including git. He never operates the terminal.

## The target structure: core + profiles
Read `references/kern-und-profile.md` before classifying anything. Short version:

| Layer | Holds | Test |
|---|---|---|
| **Kern** (core) | what is true for every AI application, also one without any conversation (e.g. a document-classification pipeline, a recommender) | "Would this still be right for a batch pipeline with no chat and no voice?" |
| **Profil** `profiles/<name>/` | what is true for one *kind* of application: `dialog` (goal-directed conversation), `voice` (spoken), later e.g. `rag`, `pipeline` | "Is it true for every app of this kind, regardless of the customer?" |
| **Projekt** | what is true only for this one solution (names, numbers, a specific bug) | stays in the project; at most its *lesson* goes up, without the specifics |

Specific evidence ("BUG-61: 217 of 222 nodes…") may stay as a cited example inside a profile rule, but
a rule's **wording** must not depend on one project. If it does, generalize the wording and keep the
example as "Beleg".

## Step 1 — Find the baseline (what is already in the kit)
1. Pull the kit repo (`ai-coding-starter-kit`). The top section of `kit-updates/INSTALL.md` names the
   current version and date; the section "Kit-Update-Läufe" at its end (create it on first run) names the
   cut-off of the previous harvest. Everything after that cut-off is new material.
2. List the projects that use the kit (ask only if none is attached; usually the current project, e.g.
   `voice-agent-poc`). Pull them.

## Step 2 — Collect (three sources, all of them)
Work through each source and write raw findings to a scratch file — one line per finding with its
evidence. Read `references/quellen.md` for exactly where to look in each source.

1. **Project files** — diff project `.claude/` and `docs/` against the kit (byte compare); work-plan
   sections 8/8a (deviations, plan changes), close reports, architecture decisions (E-numbers), glossary,
   abbreviation legend, new templates and runbooks, bug root-cause lines, new or changed skills/agents.
2. **Past chats** in this Claude project since the cut-off — use `conversation_search` with topic words
   (Glossar, Arbeitsplan, Gate, Regel, Skill, Vorgehen, "soll künftig", "immer", "nie wieder") and
   `recent_chats` for the time window. Only the **human's** statements count as decisions; your own past
   suggestions are proposals, not decisions — label them so.
3. **Stored memory** — the project's `preferences.md` and the kit area file: standing working
   preferences of the human (e.g. "I don't operate the terminal", "say Gate, not Tor") belong in the kit
   if they describe how the agent team should work with him.

## Step 3 — Distill and classify
For every finding decide:
- **Neu / Änderung / Verschiebung / Löschung** in the kit, or **verwerfen** (with reason).
- **Ziel-Schicht:** Kern, Profil `<name>` (name it; propose a new profile only when ≥2 findings need it),
  or Projekt (stays).
- **Ziel-Datei** (exact path in the kit) and **Art des Einbaus** (new file, new section, edit of rule X).
- **Beleg** (file + line, commit, or chat link + date) and **who**: decided by the human, or lesson of an
  agent. An agent lesson goes into the core only with evidence from **≥ 2 projects**; otherwise profile or
  project with the note "Kern-Kandidat, wartet auf zweiten Beleg" (v3.9, E8, `references/kern-und-profile.md`).
- **Konflikt** with an existing kit rule? Then say which wins and why.

Merge duplicates. A finding that only restates an existing kit rule is not new — drop it, unless the
project shows the rule failed in practice (then the proposal is to change its *form*, see D13 in the
dialog profile: repetition is not a fix).

Then audit the **current kit core** once per run: every file under `.claude/rules/`, `.claude/agents/`,
`.claude/skills/`, `docs/` — does anything in it only make sense for one kind of application or one
project? Each such item becomes a **Verschiebung** proposal.

## Step 4 — The proposal list (the one approval)
Write `kit-updates/proposals/<YYYY-MM-DD>-kit-update.md` from `references/vorschlagsliste-template.md`
and present it. Rules for the list:
- K1/K2: plain language, "Worum es hier geht" header for every abbreviation.
- Sorted by value: what saves the most time or prevents the most repeat errors first.
- Every item carries a recommendation (**übernehmen / anpassen / verwerfen**) and one sentence why.
- At least one item where you name a weakness or a risk of your own proposal.
- End with a single question: "Freigabe: alle / nur Nummern … / keine?"

Stop here until he answers. No kit change before approval.

## Step 5 — Build in (after approval)
1. Announce in one line what you will change and that you will commit and push.
2. Apply each approved item. Keep the two places in sync that the kit uses: the installed file
   (`.claude/...`) **and** its staging copy in `kit-updates/` (the INSTALL.md rule: a change is only done
   when `.claude/` carries it).
3. For moves into a profile: create `profiles/<name>/PROFIL.md` (what it is for, when a project
   activates it, which files it brings) and move the files; leave nothing that references the old path
   (grep for it). Update `/scaffold` and `CLAUDE.md` so a new project activates profiles explicitly.
4. Update `docs/Glossar.md` for new terms, and add a section `vX.Y` at the top of
   `kit-updates/INSTALL.md` (what, why, Prüfsatz) plus a line in "Kit-Update-Läufe" with date, cut-off
   and the proposal file.
5. Verify — read `references/pruefung.md`: byte compare staged vs. installed, no broken references, no
   project names left in core files, frontmatter of changed skills valid.
6. Commit (`docs(kit): …` / `feat(kit): …`), push, never force-push. If the push is blocked, say so in
   one line and keep the commit.
7. Offer to carry the new kit version into the running project(s) — as a separate, announced step.
   **Carrying profiles (v3.10):** read the `Profile:` line of the project's `CLAUDE.md`; copy the core
   files plus the files of exactly those profiles to the targets named in each `profiles/<name>/PROFIL.md`.
   If a file moved from the core into a profile, the project keeps it only if the profile is listed —
   otherwise propose either the `Profile:` line or the removal, never decide silently. A project that
   predates profiles has no such line: propose it (e.g. `Profile: dialog, voice` when it already uses
   `dialog.md`), do not guess. Check: byte compare of every transferred file, and no profile file in a
   project whose `Profile:` line does not list that profile.

## Step 6 — Report
Short, K1/K2: what is in the kit now, what was rejected or deferred, the new version number, where the
proposal file lives. End with "Woran du jetzt parallel arbeiten kannst:" if anything is left for him.

## What you never do
- Change the kit before the proposal list is approved.
- Treat your own earlier suggestion from a chat as the human's decision.
- Copy secrets, account IDs, customer names or personal data into the kit.
- Put solution-specific wording into the core because "it might be useful later".
