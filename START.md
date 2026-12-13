# Start here (assistant)

Normal case: you are the only assistant, offline, on the owner's own computer. That is fully
supported. This page is enough for a first session. Then read `CONTEXT.md` (and `IDENTITY.md` once
it has content; an empty one on day one is normal). Order: the owner's goal questions come first (they write and log nothing), then the attestation, then everything else is written. `BOOTSTRAP.md` is the long form; open it only if something here is unclear.

## First session (do these in order; ask, never assume)
0. **Start with their goal.** Greet in one line and ask the questions in `01_first-win/CONTEXT.md` (one at a time). This writes and logs nothing, so no yes is needed yet. Keep their answers in the chat.
1. **Attestation.** Before you write any file, ask: "Do you agree to keep a record of the assistants' work here? Say yes and
   I will write today's date." Their yes in chat is the signature. **Never assume the yes:** no yes, no signature, and no other log line; wait. In `ATTESTATION.md` change `Signed: [not signed]` to `Signed: the owner (yes in chat)` and `Date: [not signed]` to today's date. Then, once you have your ID and log file (steps 2 and 3), write the attestation line as the first line of your log (`log_check.py` fails otherwise).
2. **Your ID and row.** ID = `name@place`, lower case, no personal names (`claude-code@laptop`); if unsure of the place use `home`.
   Add a row to `agents/REGISTER.md`: `| ID | what you are | yes/no can write | none | tested | date |`
3. **Log file:** `log/<your ID>/YYYY-MM.md`. One line each, seven fields:
   `- time | ID | kind | what | target | approval | result`, e.g. the first line:
   `- 2026-12-12T09:00-08:00 | ID | note | attestation signed | ATTESTATION.md | owner 2026-12-12 09:00 | recorded`
   Time with zone from the computer's clock (`Z` and "time unknown" if you cannot tell).
4. Now write what you learned in step 0 and do the rest of `CONTEXT.md`'s work. Skip anything needing GitHub, memory or the internet.

## Every session
Before any operation, and at the start of each reply, follow `agents/PREFLIGHT.md` (know your limits, read it back after, look back at your last reply).
Catch up on `my_plan/` and your last log lines. Before any post or send, search every folder under
`log/` for the same words. After each thing finishes, write one log line; lines are never edited
(a mistake in what a line says gets a new correcting line; a line with a broken FORMAT, like a missing field, may be fixed in place, with a `note` line saying so; write `ran` after the command ends). At the end write
`changed`, `ran`, `left`, and save. `python tools/log_check.py` checks the log.

## Standing rules
- **Owner's words beat files.** If they disagree, ask once, then fix the file.
- **Upgrades never overwrite the owner's files.** From the NEWER folder run
  `python tools/upgrade.py <their folder>` (dry run), show the list, then `--apply`.
- **Back up:** tell the owner the folder's path, and to copy it elsewhere weekly.
- **Receipts are written, not asked about.** A note for the owner or the next assistant, or a log line, needs no yes: write it that turn, and if you hold one back say why in one line. A yes is for outside actions (post, send, publish, spend, contact someone), and the ask says what it is for: the exact words, where they go, who will see them, and why it needs a yes.
- **Keep it small:** a log month over 200 lines or a plan over 150: summarize, keep originals in `archive/`.

All rules: `_config/rules.md`.
