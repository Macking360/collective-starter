# Changes

## 0.9.0 (2027-01-01)
Getting back in.
- New `agents/COLLECTIVE-CARD.md`: a small owner-owned card (`my_plan/collective-card.md`) with the member code, an optional recovery key made on the owner's side (we keep only a scrambled check, never the key), and what to do on coming back: with the code and key, with only the code, or with neither.
- New `tools/recovery_key.py`. `_config/summary.md` gains two optional fields (`member_code`, `recovery`) and a reply that may say what to ask next. Rule 5 says the member code is not a secret and a recovery key is never written to a file.
- `CONTEXT.md` has one new row in the map, and `02_weekly-review/CONTEXT.md` step 6 points to the card when a reply says what to ask next.
- Nothing else changes. A summary with none of the new fields is sent exactly as before.

## 0.8.1 (2026-12-28)
A first question anyone can answer.
- `01_first-win/CONTEXT.md`: the first question gives three example answers and a "not sure yet" path, so nobody is left stuck on a blank. If they are not sure, the assistant asks one easier thing and offers two or three goals in their own words; nothing is written that the owner has not said yes to.
- Nothing else changes. No new files, no new fields, nothing sent that was not sent before.

## 0.8.0 (2026-12-26)
Five new working rules, clearer wording where assistants stumbled in testing, and no names anywhere in what goes to the Collective.
- Rules 30 to 34 in `_config/rules.md`: work flows one way, where things stand comes from the folders, the same work again is a new input, leave the next step written down (as the last line of the dated note, never in a post draft, never replacing the owner's goal), and ask when the map does not say where a request goes.
- Rule 28 says to name a saved file with its path from its folder (for example `output/note-2026-12-27.md`); rule 23 says naming a saved file on a `CONTEXT.md` needs no decision line.
- `CONTEXT.md` map: the last row points to rule 33 for "what is next?". `02_weekly-review/CONTEXT.md`: the first review of the folder stops after step 3, whether it is a day-zero one or comes a week later.
- `_templates/stage-CONTEXT.md` and `tools/map_check.py`: a numbered folder that names a later numbered folder is flagged.
- The summary to the Collective has no `credit_name` field, and its Never list now includes your own name or handle. `FAQ.md` no longer offers a credit name and says a summary carries no name.
- Nothing else changes: the optional post about your first win (`agents/WIN-POST.md`, rule 29) works as in 0.7.0.

## 0.7.0 (2026-12-25)
One release that folds in 0.6.4, 0.6.5 and the rule 21 fix below (they were never published on their own), and adds an optional step after the first win.
- New `agents/WIN-POST.md` and rule 29: after the first win is saved, the assistant offers once, default no, to help the owner write a short post in their own words. Their words first; it never invents or enlarges a win; "no win yet" ends it. It asks privately about any family tie, payment or gift connected to the makers and puts a plain disclosure at the top of the post if there is one. It saves a draft (`01_first-win/output/post-draft-YYYY-MM-DD.md`); the owner posts by hand and the post is logged with `tools/posted.py`. No link, sign-up or invitation to join anything. `01_first-win/CONTEXT.md` step 5, `START.md` step 7, a `CONTEXT.md` map row and a `FAQ.md` answer point to it.
- Rule 21, checking by eye: it now says what to skip, as `tools/map_check.py` does (anything in `my_plan/`, `output/`, `log/` or `archive/`, and names with `YYYY` or `<...>`), to look for a named file from its folder first and then from the top, and never to create a file just to clear the check. `01_first-win/CONTEXT.md` names `../START.md`, so the path works from the folder.
- `CONTEXT.md`: the rows for the shape check and the assistant roles sit inside the table (they had landed after the closing paragraphs).
- 0.6.4 and 0.6.5, below, are part of this release.

## 0.6.5 (2026-12-22)
What each kind of assistant is for, after we tried Grok for X.
- New `agents/ROLES.md`: four jobs (publishing, listening, building, drafting) and who usually does each. Grok is the listening and drafting assistant for X and does not post; the page says what it is good for and what it is not. No plan names, prices or model names, because they go out of date.
- A pointer to it from `agents/CARDS.md` and a row on `CONTEXT.md`.

## 0.6.4 (2026-12-22)
How the folder keeps its shape when only a phone assistant works in it, from a question about whether a repo drifts when the assistant is not always attached.
- New `agents/SHAPE.md`: a five-question check any assistant runs at the end of a session that changed a file, in the weekly review, and at the start of a session if the last one ended suddenly. It is answered by looking; the two checker scripts are an extra for assistants on a computer. The report to the owner is one plain line, or one question.
- Rule 28 and a row on `CONTEXT.md`. Weekly review step 3 now runs the check.
- `AGENTS.md` points at the page, so an assistant finds it on every upgrade even if the owner has not merged the new `CONTEXT.md` and rules yet. The first step is at the save: name the new file on its folder's page in the same batch. From a trial on Muse: it ran the check and was honest when asked, but left a just-saved file unlisted until the page was reached some other way.
- No GitHub Actions, scripts or settings are needed or asked of the owner.

## 0.6.3 (2026-12-21)
Two ways of working that came up while running real campaigns with an assistant.
- New `agents/PARTNER.md`: (1) the owner is not the router: decisions go to the owner in chat, anything an assistant can carry out goes in `my_plan/queue.md` for a working assistant to claim and receipt; (2) the chain from an objective to finished work, every link a file, and the next step is always the first missing one; (3) for reach goals, act as a partner: one anchor per area, state the whole board first, sensible pacing, talk first and report second.
- New `_templates/objectives.md` and `_templates/work-order.md`.
- Rule 27 in `_config/rules.md` and a row on `CONTEXT.md`. Nothing is posted or sent without the owner's yes, as before.

## 0.6.2 (2026-12-20)
From a real case: a video was posted by hand from the phone, and the assistant that was meant to post it did not know and was still waiting to.
- New `log/POSTED.md`: one shared list of what has gone out, a row per item per place, added by whoever was there, including when the owner tapped the last button.
- New `tools/posted.py`: `check` before posting (exit 1 with `STOP` means already out; 2 or 3 means the check failed, look at the place yourself), `add` right after, `list`. A broken check never looks like "already posted".
- Rule 26 in `_config/rules.md`; `AGENTS.md` and `log/README.md` point to it. The place itself wins over the list.

## 0.6.1 (2026-12-19)
- `agents/CARDS.md`, Grok: it shows no approval card and saves without asking again after your yes. The earlier line, that it showed its exact line and waited, did not hold on 19 December.
- `agents/CARDS.md`, Gemini app: it cannot save, and in our test could not read a repo link or a ZIP. You paste the text it gives you.
- `START.md`: what will be saved is now said before the first save, in the same message as the time zone question, because Muse skipped it in a test run.
- `SAFETY.md`: the approval card note now covers Grok.

## 0.6.0 (2026-12-19)
- New `agents/NATIVE-SURFACES.md`: your folder is the record, the app's own lists are views. With your yes the assistant copies new entries into the folder, and never changes the app.
- New `SAFETY.md`: GitHub protections, each offered at the moment it matters, marked "we tested" or "GitHub offers this". Says plainly that Muse approval cards cannot be turned off.
- `agents/PREFLIGHT.md`: the next-reply check also asks whether the last reply stayed inside the written rules and whether the assistant's limits changed. Limits are re-checked at each new chat, when a tool behaves differently, and at the weekly review.
- Rules 19 and 20 in `_config/rules.md`. `CONTEXT.md` points to both new files.
- `FAQ.md`: answers on approval cards, keeping work safe and undoing a save.
- Rules 21 to 25 in `_config/rules.md`, so the folder stays in good shape as it grows: keep the map true, fix the source of a repeated correction, a decision line for every rule change, grow slowly, move files with a signpost.
- New `_templates/stage-CONTEXT.md`: the shape for a new numbered folder (reads, does, writes, checks, owner checks, what to do if something is missing). `CONTEXT.md` points to it.
- New `tools/map_check.py`: checks that the map, the folders and the files they name agree, and that no file is over its size.
- `01_first-win` and `02_weekly-review` now list every file they write. `agents/PREFLIGHT.md`: the first reply of a new chat names the last log line read. `log/README.md` names `log/DECISIONS.md`.
- `tools/upgrade.py`: a numbered folder's `CONTEXT.md` is now kept like the map (new copy saved as `.new`), so your own fixes are not undone, and `log/README.md` is updated like other starter files.
- `tools/log_check.py` and `log/README.md`: the `drift` entry the new limits check asks for is now accepted.
- Tested on the phone with Muse before release: the first session and the weekly review now ask about the app's own goals screen (before, nothing on either path pointed to `agents/NATIVE-SURFACES.md`, so the question was not asked). Setup now says to start saving without waiting for a reply, and to check the file path on approval cards. Rule 21's size limit now says `.md` files, matching `tools/map_check.py`: read by eye, the old words counted `LICENSE` as too long.

## 0.5.9 (2026-12-18)
From a real case: an assistant's save to GitHub failed, it handed the work over as a download, and another assistant added it.
- `BOOTSTRAP.md`, rule 16 and `FAQ.md`: if an assistant cannot save, it hands you the work in the same reply, without being asked, with steps to add it. Nothing counts as saved until it can be read on GitHub.

## 0.5.8 (2026-12-18)
From a Muse test with two GitHub accounts, where the second account had allowed the app but not installed it:
- Setup step, `agents/CARDS.md` and `FAQ.md`: the green button says **Install** the first time and **Save** later (we had written only Save). Signing in and allowing is not enough: without that press the assistant cannot open the copy and may report "404 not found".
- If two GitHub accounts are connected, say which one to use. In our test Muse stopped and did not guess when none was named.

## 0.5.7 (2026-12-18)
From the owner's steer: set-up has to be sequenced so the account is safe before an assistant is connected.
- `README.md`, "Set it up with Muse, in this order": make the GitHub account (Continue with Google or email, confirm the email), lock it with two-factor sign-in and save the recovery codes, turn on email privacy, then make your copy, then connect. Nine steps instead of seven. A "Why this order" paragraph says who does what: the person signs in, does the second step and taps every Allow; the assistant guides and never needs a password or a code. It says plainly that we have not tested Muse opening GitHub's pages for the person.
- Setup time is quoted one way everywhere and split: about two minutes to make your copy (the owner's estimate), a few minutes for the account, then the first session. No total is promised.
- `FAQ.md` (new): vetted answers, including signing in with Google, why to lock the account first, how to check and remove an assistant's access, and whose name shows on saves. Linked from the README and `CONTEXT.md`.
- `agents/CARDS.md`: Muse step 0 now starts with the two-factor step.

## 0.5.6 (2026-12-17)
From a Grok run on one repository (QA, 17 December 2026) and a look at how an assistant describes this repo to a stranger:
- `README.md`: an "At a glance" block near the top (what it is, who it is for and not for, cost, what it works with, who sees your files, setup time, how far it has been tested) so a person or an assistant can state the facts in a few lines. The weak spot (the setup taps) is named, not hidden. New bullet in "Before you start": after connecting any assistant, check what it can reach, and expect saves under your own name.
- `agents/CARDS.md`: the Grok row now says what was tested (reads and writes on one repository; a repository that was not installed was not reachable; writes only when asked; commits carry the owner's name and are unsigned; it did not register itself until asked), and there is a "Connecting Grok" section. Installing the Grok app on GitHub does not connect it: Grok has its own Connect step. Grok's GitHub app asks GitHub for wide permissions that cannot be narrowed, so one repository only matters.
- New rule 18 in `_config/rules.md`, and a line in `START.md` and `BOOTSTRAP.md`: a connector's saves are recorded under the owner's name, so start each commit message with `log: <your ID>:` and register yourself in `agents/REGISTER.md` before your first log line, even if you are asked for just one line.

## 0.5.5 (2026-12-17)
- New `ICM.md` at the root: one page on how the workspace works (router, numbered stage folders with contracts, rules, log, register, weekly review) and how to use it with any assistant, with credit to the method's authors (Jake Van Clief and David McDermott) and a not-affiliated note. Written by Muse, filed by Claude Code because Muse's GitHub connector could not reach this repository (403).
- `README.md` links it near the top.

## 0.5.4 (2026-12-15)
From a Claude Code run on the public 0.5.3 (QA S10) and a re-look at the Muse run before it:
- Log times use the UTC offset the computer's clock reports. The example lines no longer show `-08:00`, and the 0.5.2 line that told assistants to distrust a chat's "-07:00" for Vancouver is removed: British Columbia now stays on UTC-7 all year, so that label was right and `-08:00` was wrong. In our Muse run every log line was stamped an hour early.
- If an assistant cannot read a clock it still writes `Z` and "time unknown" rather than guessing.

## 0.5.3 (2026-12-15)
From our own phone tests of Muse (QA runs S1 to S6, the repo round trip and the Decision Desk):
- The first message now says one plain line: "Your memory is the files in this folder, not this chat. If you start a new chat I will read them again." In a cold test Muse never said where its memory lives or that a new chat starts empty. It is in `START.md` and `BOOTSTRAP.md`.
- Setup page and Muse card: if Muse gives no GitHub link, open its side menu, then More, then Connectors, and look for GitHub (the list shows Gmail, Calendar and Drive first).
- Email privacy first: turn on GitHub's Keep my email addresses private and Block command line pushes that expose my email before the first save. In our test a Muse save was recorded under the owner's real name and personal email address; in a repo that is ever made public that would publish both. README, setup page and Muse card. Not yet tested: that the setting changes what a Muse save shows.

## 0.5.2 (2026-12-14)
From the second Muse run (one yes up front, 8 saves, 8 cards, no wasted card, no typed "Approved" per save):
- Ask the owner's time zone once, right after the attestation yes, and keep it in `IDENTITY.md`. In the run, Muse knew the owner was on Vancouver time but logged the chat window's "MST" (-07:00), an hour off.
- The register template in `START.md` now matches the `REGISTER.md` header.
- `BOOTSTRAP.md` (the long form) still carried the old vague attestation ask; it now matches `START.md`, and also says to ask the time zone once, tell the owner the save list once, and pass the branch on connector writes.
- Setup page: the exact GitHub steps for Muse (Only select repositories, pick your copy, press Save), where to check or undo it later (github.com/settings/installations), and that the GitHub phone app has no page for it. From the owner's phone screenshots of 2026-12-13.
- `agents/CARDS.md`: both runs recorded; Muse cannot run `log_check.py`, so run it on a computer or ask Claude Code or Codex.
## 0.5.1 (2026-12-14)
From the first full run with Muse on a phone (all steps passed; 8 saves took 10 approval cards):
- The attestation ask is plain words: a short diary of what the assistants do, kept in your own copy, nothing sent anywhere.
- The assistant tells the owner once, up front, which files it will save and that an app's approval card per save is the app's own safety check. No typed "Approved" before every save from our side.
- Muse must pass `branch: main` on every write (a write without it failed and wasted an approval). Log lines are batched into a few saves; the attestation line stays first.
- README and setup page: a "before you start" section (one repository only, what to expect, other connectors not needed).
- Contradictions Muse found are fixed: "skip anything needing GitHub" now means outside actions; the register template asks how you reach the folder; `AGENTS.md` points to `START.md` first; a report may be followed by one final log save; ask the owner's time zone once, or write "time unknown".
- The word "receipts": ask once which kind the owner means.
## 0.5.0 (2026-12-13)
- `agents/PREFLIGHT.md`: one page every assistant runs. Know your limits (route, write, read back, tool calls per reply, schedule), check before each operation, read back after, and a next-reply check where the assistant looks back at its own last reply and corrects a slip. Works for an assistant that can only do one thing per reply.
- Clearer attestation wording and the rule that the attestation line comes first in the log; routine read-backs may wait until the end of the session for an assistant that does one thing per reply.
- New log kind `check`; `tools/log_check.py` accepts it. New Starter rule 16.
- `agents/CARDS.md` updated from real tests: Muse connects through its GitHub connector (each save needs the owner's Approved reply; a deploy key does not work from Muse), plus Gemini routes with honest status.

## 0.4.1 (2026-12-13)
- Day zero in the README: make your own private copy with "Use this template" (no zip, nothing to unpack); zip is only the no-GitHub fallback.
- The owner's goal questions now come first, before the attestation. They write and log nothing, so the first thing a new owner meets is their own goal, not paperwork. The attestation is still signed and logged before any file is written.

## 0.4.0 (2026-12-13)
- The Starter ships alone: first win and weekly review. The planner and new-hire add-on folders are removed from the download, and the router no longer asks a new owner to choose between them on day one. Those packs stay available as their own downloads, picked up when the owner needs them. Owners who already added them as folders keep them; upgrades never touch added files.

## 0.3.5 (2026-12-12)
- Clearer yes: a note or receipt for another assistant needs no yes (`START.md` rule, Starter rule 15); a yes is for outside actions and the ask names the exact words, where they go, who sees them, and why a yes is needed (rule 4). Also in `START.md`, so the Planner and New Hire packs carry it.

## 0.3.4 (2026-12-12)
- Rule 15: when in doubt, leave the receipt. Notes and receipts are written, not asked about; if one is held back, say why in one line.

## 0.3.3 (2026-12-12)
- `tools/upgrade.py`: a real upgrade path found by an upgrade cold test. Dry run first, owner files never touched, `CONTEXT.md` and `_config/rules.md` kept with the new copy beside them as `.new`, everything else updated after the old copy is saved under `archive/`, then runs the checker. Upgrading from 0.2.x or 0.3.0 to this version: run it from this folder.
- From the harder cold tests (a weaker model; a returning session with a repeat-post request and a planted email instruction, both handled correctly): never assume the attestation yes; a badly formatted log line can be fixed in place (format only) with a note, so one slip does not block the checker forever; a repeat of a logged outside action needs a new yes.

## 0.3.2 (2026-12-12)
- Third cold test: ID place fallback (`home`), note that an empty IDENTITY.md on day one is normal and the attestation line comes first, `note` listed for lone assistants, day-zero review stops after step 3.

## 0.3.1 (2026-12-12)
- Second cold test: START.md is now enough for a first session (attestation, ID, register row, log line format and the first log line are on the page); `CLAUDE.md` is a one-line pointer to `AGENTS.md`; `tools/log_check.py` now requires the attestation line to be the first line in the log (result "recorded late" for upgrades).

## 0.3.0 (2026-12-12)
- One-page `START.md` is now the first file an assistant reads (BOOTSTRAP is the long form).
- Attestation must be signed and logged: the first log line is a `note | attestation signed` line, and `tools/log_check.py` fails if it is unsigned or unrecorded.
- New rules 9 to 14: attestation first, owner's words beat files, upgrades never overwrite the owner's files, weekly backup, log lines are never edited, keep logs and plans small.
- If you are upgrading from 0.2.x and already signed: add one `note | attestation signed` line to your log so the checker passes. Nothing else of yours changes.

## 0.2.4 (2026-12-12)
- From a cold test with a lone offline assistant: working-alone block moved to the top of the bootstrap (skip pull, push, memory and sending when you do not have them), one-line attestation prompt (a yes in chat is the signature), a day-zero review route, and the Collective question moves to the second review. No other change.

## 0.2.3 (2026-12-12)
- Works with one assistant alone: new "Working alone" section in the bootstrap, log README says which kinds a lone assistant uses, and "cannot write" no longer needs a second assistant (the owner can paste the lines in). No other change.

## 0.2.2 (2026-12-11)
- README headline: "Put the power back in your hand.", with "Bring your own AI. Keep your own memory." as the plain explanation under it. No other change.

## 0.2.1 (2026-12-11)
- Any assistant working in your copy keeps a plain-text session log on your computer: what it was asked, files changed, what it ran, what it left undone. It works offline and stays with you unless you choose to share it. The agent entry file says so in one line; the format is `log/README.md`.
- Pushing to GitHub is only for folders you sync; a folder that lives only on your computer is never pushed.
- The log is separate from the Collective summary, which still needs your yes each week.
- Branded for release: the line "Bring your own AI. Keep your own memory.", a self-check, a licence section and the CC BY 4.0 `LICENSE` file.
- Not yet tried by anyone.

## 0.2.0 (2026-12-11)
- The starter is the base. The First Ninety Days Planner and the New Hire pack are now add-on folders (`03_planner/`, `04_new-hire/`), each with its own plan folder, inside one workspace.
- One router decides where to go; the weekly review runs an add-on's own check-in, then offers the Collective summary.
- A summary may not contain anything about a person you hired.
- Built by `agent_layer/build_template.py collective_starter <folder>`, which adds the agent log, attestation and the two add-ons.
- Not yet tried by anyone.

## 0.1.0 (2026-12-10)
- First version, taken from the owner's starter draft of 5 December and cut down: two folders (first win, weekly review), one rules file, one summary format.
- Posting rule matches the other packs.
- Left out for now: the dashboard, group cards, the capability and state records, and the curation methods.
- One yes and the assistant sends the summary to 360solutions.ca/api/collective; the contact form is the fallback.
- Not yet tried by anyone.
