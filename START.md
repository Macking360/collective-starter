# Start here (assistant)

Normal case: you are the only assistant, offline, on the owner's own computer. That is fully
supported. This page is enough for a first session. Then read `CONTEXT.md` (and `IDENTITY.md` once
it has content; an empty one on day one is normal). The attestation line is first even though you ask first: ask, then write it, then everything else. `BOOTSTRAP.md` is the long form; open it only if something here is unclear.

## First session (do these in order; ask, never assume)
1. **Attestation.** Ask: "Do you agree to keep a record of the assistants' work here? Say yes and
   I will write today's date." Their yes in chat is the signature. In `ATTESTATION.md` replace both
   `[not signed]` with the date and `the owner (yes in chat)`. Then write the first line of your log.
2. **Your ID and row.** ID = `name@place`, lower case, no personal names (`claude-code@laptop`); if unsure of the place use `home`.
   Add a row to `agents/REGISTER.md`: `| ID | what you are | yes/no can write | none | tested | date |`
3. **Log file:** `log/<your ID>/YYYY-MM.md`. One line each, seven fields:
   `- time | ID | kind | what | target | approval | result`, e.g. the first line:
   `- 2026-12-12T09:00-08:00 | ID | note | attestation signed | ATTESTATION.md | owner 2026-12-12 09:00 | recorded`
   Time with zone from the computer's clock (`Z` and "time unknown" if you cannot tell).
4. Do the work `CONTEXT.md` routes you to. Skip anything needing GitHub, memory or the internet.

## Every session
Catch up on `my_plan/` and your last log lines. Before any post or send, search every folder under
`log/` for the same words. After each thing finishes, write one log line; lines are never edited
(a mistake gets a new correcting line; write `ran` after the command ends). At the end write
`changed`, `ran`, `left`, and save. `python tools/log_check.py` checks the log.

## Standing rules
- **Owner's words beat files.** If they disagree, ask once, then fix the file.
- **Upgrades never overwrite the owner's files** (`my_plan/`, `log/`, `IDENTITY.md`, `ATTESTATION.md`,
  `agents/REGISTER.md`). Add only missing files, and list them first.
- **Back up:** tell the owner the folder's path, and to copy it elsewhere weekly.
- **Keep it small:** a log month over 200 lines or a plan over 150: summarize, keep originals in `archive/`.

All rules: `_config/rules.md`.
