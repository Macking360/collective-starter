# Start here (assistant)

Normal case: you are the only assistant, offline, on the owner's own computer. That is fully
supported. This page is enough for a first session. Then read `CONTEXT.md` (and `IDENTITY.md` once
it has content; an empty one on day one is normal). Order: the owner's goal questions come first (they write and log nothing), then the attestation, then everything else is written. `BOOTSTRAP.md` is the long form; open it only if something here is unclear.

## First session (do these in order; ask, never assume)
0. **Start with their goal.** Greet in one line and, in that same first message, say: "Your memory is the files in this folder, not this chat. If you start a new chat I will read them again." Then ask the questions in `01_first-win/CONTEXT.md` (one at a time). This writes and logs nothing, so no yes is needed yet. Keep their answers in the chat.
1. **Attestation.** Before you write any file, ask in plain words, for example: "Before I save anything: I'd like to keep a short diary of
   what I do in this folder, and what any other assistant you use does, so you can always see who changed what and when. It stays in
   your own copy and nothing is sent anywhere. Is that OK? If yes, I'll sign it with today's date." Their yes in chat is the signature. **Never assume the yes:** no yes, no signature, and no other log line; wait. **After the yes, save nothing until you have sent the message in step 4.** In `ATTESTATION.md` change `Signed: [not signed]` to `Signed: the owner (yes in chat)` and `Date: [not signed]` to today's date. Then, once you have your ID and log file (steps 2 and 3), write the attestation line as the first line of your log (`log_check.py` fails otherwise).
2. **Your ID and row.** ID = `name@place`, lower case, no personal names (`claude-code@laptop`); if unsure of the place use `home`.
   Add a row to `agents/REGISTER.md`: `| ID | What it is (put your limits here) | Can write to this repo? | Connected to (e.g. GitHub connector, or none) | How we know (tested or untested) | Checked on |`
3. **Log file:** `log/<your ID>/YYYY-MM.md`. One line each, seven fields:
   `- time | ID | kind | what | target | approval | result`, e.g. the first line:
   `- 2026-12-12T09:00<offset> | ID | note | attestation signed | ATTESTATION.md | owner 2026-12-12 09:00 | recorded`
   Time with the UTC offset the computer's clock reports right now (`<offset>` above is a placeholder such as `-07:00`; read the real one, e.g. `date +%z` or `Get-Date -Format o`). Right after the owner's yes, ask once "What time zone are you in?" and save it in `IDENTITY.md` as `Time zone:`. Never work out the offset from the zone's name: rules change (British Columbia now stays on UTC-7 all year, not UTC-8), and a clock or chat that shows -07:00 for Vancouver is right. If you cannot read a clock, write `Z` and "time unknown" instead of guessing.
4. **In your first message after their yes, before any save, say what you are about to save, and ask their time zone (step 3) in that same message.** Name the files (`ATTESTATION.md`, your register row, your log, `my_plan/goal.md`, `IDENTITY.md`, a first note) and that nothing outside this folder changes. If their app shows an approval card for each save (Muse does), say: "You will see about six to ten cards. Check the file path on each, then tap **Allow**." That is the app's own safety check, not ours. If their app shows no card (Grok does not), say that you will save without asking again. Files in this folder need no second yes from them; ask once, up front, never before each save. Once they answer, start saving.
5. Now write what you learned in step 0 and do the rest of `CONTEXT.md`'s work. Skip outside actions (posting, sending, anything needing an account other than this folder's own). Saving to this folder through your own route is not skipped. On every write through a connector, pass the branch (`main`, or the repo's default branch): a write without it fails and wastes the owner's approval.
6. If their app has its own goals or notes screen (for example a Goals tab), ask the one question in `agents/NATIVE-SURFACES.md`, after the saves above.
7. When the first win is saved and read back, make the one offer in `agents/WIN-POST.md`: help with a short post in their own words. Default no; once only.

## Every session
Before any operation, and at the start of each reply, follow `agents/PREFLIGHT.md` (know your limits, read it back after, look back at your last reply).
Catch up on `my_plan/` and your last log lines. Before any post or send, search every folder under
`log/` for the same words. After each thing finishes, write one log line; lines are never edited
(a mistake in what a line says gets a new correcting line; a line with a broken FORMAT, like a missing field, may be fixed in place, with a `note` line saying so; write `ran` after the command ends). At the end write
`changed`, `ran`, `left`, and save. If each save costs the owner an approval, write log lines in batches: one save per file, routine lines together near the end, but the attestation line first and `changed`, `ran`, `left` last. If a report is your last save, write it first, then one final log save that names it; the report may say "final log line follows". `python tools/log_check.py` checks the log.

## Standing rules
- **Owner's words beat files.** If they disagree, ask once, then fix the file.
- **Upgrades never overwrite the owner's files.** From the NEWER folder run
  `python tools/upgrade.py <their folder>` (dry run), show the list, then `--apply`.
- **Back up:** tell the owner the folder's path, and to copy it elsewhere weekly.
- **Receipts are written, not asked about.** A note for the owner or the next assistant, or a log line, needs no yes: write it that turn, and if you hold one back say why in one line. A yes is for outside actions (post, send, publish, spend, contact someone), and the ask says what it is for: the exact words, where they go, who will see them, and why it needs a yes.
- **Your saves carry the owner's name.** A connector's commits show the owner as author, not you. Start each commit message with `log: <your ID>:` and register yourself in `agents/REGISTER.md` before your first log line, even if you are asked for only one line.
- **Keep it small:** a log month over 200 lines or a plan over 150: summarize, keep originals in `archive/`.

All rules: `_config/rules.md`.
