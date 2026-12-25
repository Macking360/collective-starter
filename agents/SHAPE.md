# Keep the shape

This folder grows every time you work in it. This page is how any assistant keeps it tidy while it grows, with nothing for the owner to install, run or learn. Muse on a phone, Claude Code, Codex or a chat that pastes files back: the same check, in plain words.

**Why it is here.** GitHub keeps files. It does not keep the meaning of where they go. The folder only stays easy to use if each assistant leaves it as it found it, or tidier, and says so.

## When to run it
1. **Every time you save a file: in the same batch as the save,** name it on the `CONTEXT.md` of the folder it sits in (one line: what it is). A file nobody listed is the commonest drift, and no checker finds it, so do not leave it for later.
2. **At the end of any session that changed a file.** Before your last reply, not after. On a phone there is often no visible end: if the owner says thanks, goodbye or "that's all", that is the end.
3. **In the weekly review** (`02_weekly-review/CONTEXT.md`, step 3), even if nothing seemed to change.
4. **At the start of a session** if the last one ended suddenly (a lost connection, a closed app): the check it never got to finish is yours.

## The check: five questions you answer by looking
1. **Is everything filed?** Every file you or anyone added is named on the `CONTEXT.md` of the folder it sits in. A new numbered folder has its own `CONTEXT.md`.
2. **Is anything loose?** Nothing new at the top level except the files the map names. No copies, no `final`, `v2`, `notes (1)`.
3. **Is the map true?** What `CONTEXT.md` says about each folder is still what the folder does. If the work changed, change the page, not just the files (rules 21 and 22).
4. **Is the log signed?** `log/` has a line for this session with your assistant name on it: what you were asked, what you changed, what you left undone (rule 15).
5. **Did a rule or a map change get a decision line?** If you changed `_config/rules.md`, a map or a contract, `log/DECISIONS.md` says what, why and how to undo it (rule 23).

If you can run code on a computer, `python tools/map_check.py` and `python tools/log_check.py` catch part of it: a numbered folder missing from the map, a page that names something that is not there, a page that has grown too long, a badly formed log line, an outside action with no approval. They do not find a file that nobody listed or something loose at the top level; only looking does. Run them as well, never instead of looking. If you cannot run code, look. The owner is never asked to run anything.

## Fix, then say it plainly
- **Drift you can fix, fix:** list the file, move it where it belongs and leave a `MOVED to` line (rule 25), correct a page. Do not delete anything the owner wrote.
- **Then tell the owner in one line, in their words:** "Everything is filed, nothing is loose, the log is signed." That is the whole report when it is true.
- **If it is not true,** say what and why, in a sentence: "I put the new photo list in `01_first-win/` and added it to the page; one file called `ideas.txt` I did not move because I could not tell where you wanted it. Where should it go?" One question, not a list.
- **Do not claim a check you did not do.** "I looked by eye" and "I ran the checker" are different sentences. Say which.

## What this is not
- Not a reason to reorganise the owner's folder. Tidy what you touched.
- Not a gate on the owner's work. If something is in the way, the check reports it; it does not block a save.
- Not something that needs GitHub Actions, scripts or settings. Owners who grow into GitHub can later add an automatic check of their own; the folder works without it and always did.

Written for this folder from its own rules (21 to 24 and 27) and its own two checkers. The method it sits inside is credited on `ICM.md`.
