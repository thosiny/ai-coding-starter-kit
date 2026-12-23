---
name: handover
description: Writes or reads the handover between work sessions so any account, any parallel stream or any team member can continue seamlessly — the repo is the only shared truth. Keeps docs/Uebergabe.md (state), docs/kontext/Projekt-Kontext.md (dated decision log of the human only; agent readings marked "zu bestätigen") and WIP branches. Use at the end of a work block, before a break, when a usage limit is near, when the user says "Übergabe", "handover", "ich wechsle den Account", "Stand sichern" — and at the start of every session ("wo stehen wir", "weiter").
argument-hint: "write | read (default: read at session start, write otherwise)"
user-invocable: true
---

# Handover — one handover every session understands (v3.9, B14)

Several Claude accounts, parallel streams (e.g. two milestones on one repo) and people work on the same repo.
No session remembers another. **The only shared truth is the repo.** This skill makes sure the state lives
there and not in a chat. Setup for further accounts and team members: `docs/Team-Sync.md` (if the project has
several accounts — create it from the kit's Team-Sync section of this skill below when the second account
appears).

## Files
| File | Content | Who writes |
|---|---|---|
| `docs/Uebergabe.md` (one per stream, e.g. `docs/Uebergabe-<Strang>.md`) | current state, overwritten at every handover | the session that ends |
| `docs/kontext/Projekt-Kontext.md` | dated **decision log of the human only** + standing context | appended, never rewritten |
| `docs/Team-Sync.md` | who works with which account, how to set up a new one | on change |

## Read (session start)
1. `git pull` on the current branch (and `main`).
2. Read `docs/Uebergabe*.md` (**all** streams — another stream's notes can block you: shared CI queue,
   big runs announced, quota), `docs/kontext/Projekt-Kontext.md`, `features/INDEX.md`.
3. Check with `git log --oneline -10` and `git status` whether the handover matches the repo. If it differs
   (newer commits than the handover), say so in one sentence and follow the repo.
4. **Kit check (v3.11):** `python3 scripts/kit-checks/kit_abgleich.py --kit <path to the kit>`. If the kit is not in
   the session, attach or clone it; if that is impossible, say "Kit-Stand nicht prüfbar". Differences are reported in
   one sentence with the proposal to carry the new version over (`/kit-update` step 7) — wanted ones belong in
   `docs/Kit-Abweichungen.md` with a reason.
5. Open entries "Einschätzung Agent — zu bestätigen" in the context file: list them for the human at the next
   natural moment as a bundled question (never as facts).
6. Tell the human in 3–5 plain sentences (K1/K2): where we stand, what comes next, what he must decide
   (normally nothing between Start Mx and Abnahme Mx). Then continue with the next step.

## Write (end of a work block)
1. Overwrite your stream's `docs/Uebergabe.md` completely with the pattern below. Only facts from repo and
   session, nothing invented (D14). Gaps are named "offen".
2. **Decision log — only the human's decisions** go into `docs/kontext/Projekt-Kontext.md`: date, **exact
   time and exact wording** (quote, never paraphrase or round — K-T9), source (chat, decision package E-number).
   Proposals, readings and interpretations of agents are **not** decisions: if you need one recorded, write it
   as "Einschätzung Agent — zu bestätigen: …" and ask at the next touchpoint.
3. Unfinished work: commit it on its own branch `wip/<topic>` and push — never half-finished on `main`.
   Finished work per `general.md`.
4. Announce big upcoming runs (checkpoints, eval runs, migrations) in "Achtung", so a parallel stream does not
   collide (shared CI queue, model quota).
5. Commit `docs(handover): Stand <Datum Uhrzeit>` and push. Never force-push.
6. Tell the human in one sentence that the state is saved and where.

## Usage limit near
Write the handover **before** the limit, then schedule a planned re-entry (timed message / scheduled task at
the limit reset) that starts with "Read". Prüfsatz: no session ends at a limit without a handover commit
younger than the last code commit.

## Pattern `docs/Uebergabe.md`
```markdown
# Übergabe <Strang> — Stand <TT.MM.JJJJ HH:MM>, geschrieben von <Account oder Person>

## Wo wir stehen
<2–4 Sätze Klartext: Meilenstein, Fortschritt in %, was zuletzt fertig wurde>

## Woran gerade gearbeitet wird
| Thema | Branch | Stand | Nächster Schritt |
|---|---|---|---|

## Wartet auf den Menschen
- <Entscheidung oder Eingabe, mit Datei und A-Nummer aus docs/Mensch-Aufgaben.md>

## Zu bestätigen (Einschätzungen der Agenten, keine Entscheidungen)
- <Lesart, Datei>

## Nächster Schritt für die nächste Sitzung
<ein konkreter Satz, mit Skill-Aufruf, z. B. „/product-manager M3 status, dann Welle 2">

## Achtung (auch für parallele Stränge)
- <laufende/geplante Großläufe mit Zeit, wartende CI-Läufe, Kosten, offene Bugs mit BUG-Nummer, Fallen>
```

## Team-Sync (when a second account or person joins)
- The repo is the single shared truth; no state in chats, project memories or personal notes.
- Every account starts with "Read" and ends with "Write".
- Every account commits under its own identity; nobody force-pushes; parallel streams use their own branches
  and handover files.
- Decisions are recorded only by what the human said, with exact time — whoever was in the chat writes them.
