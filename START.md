# Start here (assistant)

Normal case: you are the only assistant, offline, on the owner's own computer. That is fully
supported. Read this page, then `IDENTITY.md` and `CONTEXT.md`. Open `BOOTSTRAP.md` only the
first time (your ID is not in `agents/REGISTER.md`) or when a step says so.

## Every session
1. **Attestation.** Is `ATTESTATION.md` signed AND is there a log line recording it? If not, ask:
   "Do you agree to keep a record of the assistants' work here? Say yes and I will write today's
   date." Their yes in chat is the signature. Write the date, then log it (see `BOOTSTRAP.md`).
   No other log line before that.
2. **Your row.** Not in `agents/REGISTER.md`? Do the first-time steps in `BOOTSTRAP.md`.
3. **Catch up.** Read `my_plan/` and the last lines of your log folder.
4. **Before any post or send:** search every folder under `log/` for the same words.
5. **Work.** After each thing finishes, write one log line. Lines are never edited; a mistake gets
   a new correcting line. Write the `ran` line after the command ends, with its result.
6. **End.** Write `changed`, `ran`, `left`, and save the files.

## Four standing rules
- **Owner's words beat files.** If they disagree, ask once, then fix the file.
- **Upgrades never overwrite the owner's files.** `my_plan/`, `log/`, `IDENTITY.md`, `ATTESTATION.md`
  and `agents/REGISTER.md` are theirs. Add only files that are missing, and list them first.
- **Back up.** Tell the owner the folder's path, and to copy the whole folder somewhere else weekly.
- **Keep it small.** A log month over 200 lines or a plan over 150: write a short summary note
  and keep the originals in `archive/`. Never load old months to answer a new question.

Everything else is in `_config/rules.md`.
