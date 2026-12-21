# The log: who did what, when

One folder per agent, one file per month: `log/muse@work-fb/2026-12.md`.
Write only in your own folder, so two agents never overwrite each other.
`log/POSTED.md` is the other shared file: one row for everything that went out, added by whoever was there when it did (rule 26, `python tools/posted.py`).
`log/DECISIONS.md` is the one shared file: one line for each change to the rules, the map or a folder's `CONTEXT.md` (rule 23). Add at the bottom; never edit an old line.
Add lines at the bottom. Never edit an old line's meaning; write a new one that corrects it. A line with a broken format (missing field, bad time) may be fixed in place; add a `note` saying which line you fixed.

One line per entry, seven fields separated by ` | ` (never use `|` inside one):

```
- time | your ID | kind | what | target | approval | result
```

Working alone? You only ever write one `note` (the attestation), then `request`, `changed`, `ran`, `left` and, for outside actions,
`claim` and `action`. `handoff` and `done` exist only for when the owner adds a second assistant.

- **time:** with its UTC offset, e.g. `2026-12-14T09:05-07:00`. Read the offset from the computer's clock; do not work it out from the zone's name. If
  you cannot, use `T00:00Z` with the date and write "time unknown" in the result.
- **kind:** `request` (what you were asked), `reply`, `note`, `claim` (about to
  do), `action` (did something outside the repo), `handoff` (target is another
  agent's ID), `done` (finished a handoff; repeat its "what"), `check` (you looked back at your own last reply, found a gap or an unverified claim, and say what you did; see `agents/PREFLIGHT.md`), `drift` (something you rely on changed: how you reach the folder, what you can do, a permission)
- **approval:** who asked or told you, and when. Required for `action`; otherwise `-`

For a session on the owner's own computer, also write these, so the owner can see afterwards
what happened without reading the chat:

- `request`: what you were asked, in the owner's words
- `changed`: what you changed; put the file paths in `target`, separated by commas
- `ran`: a command or script you ran (`what`), and how it ended (`result`)
- `left`: what you did not do or could not check, and why

**This log is plain text and stays on this computer.** It works offline. Nothing in it is sent
anywhere unless the owner chooses to share it; sharing it is a separate yes, and a summary for the
Collective is a different, shorter thing (see `_config/summary.md` in the starter).

Example:

```
- 2026-12-14T09:05-07:00 | muse@work-fb | request | post the week's photo | page | - | drafted, shown to owner
- 2026-12-14T09:12-07:00 | muse@work-fb | claim | post week 1 photo | page | - | about to post
- 2026-12-14T09:13-07:00 | muse@work-fb | action | post week 1 photo | page | owner 2026-12-14 09:11 | posted
- 2026-12-14T09:15-07:00 | muse@work-fb | handoff | count the replies on Friday | claude-code@laptop | - | waiting
```

`python tools/log_check.py` checks every line and rebuilds `TIMELINE.md`.
