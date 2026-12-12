# New Hire First Ninety Days: a planner for small trades and home-service owners

> **Add-on to the starter workspace.** This folder sits inside a starter workspace. Paths here are relative to this folder, and your plan files are saved in this folder's `my_plan/`. The workspace rules (`../_config/rules.md`) also apply; where this folder's rules are more specific, they win here. Do not send anything to the Collective from here: the weekly review (`../02_weekly-review/CONTEXT.md`) does that, after this folder's own weekly check-in.

**Simulated tests only; the weekly review, log and objectives sheet (added in 0.2) had one round of simulated checks and no real-owner use yet; the latest fixes were checked by reading, and the 0.2.4 posting rule had one simulated check with a pretend page. Not legal or safety advice.**

**What it is:** "I plan a ninety-day onboarding for one new hire, sized to your bad week, and end with three actions for this week."
**Who it is for:** the owner of a small trades or home-service business (about 1 to 15 people: electrician, plumber, HVAC, landscaper, cleaning, roofing) who has just hired, or is about to hire, one person and has almost no time to train them.
**The three blocks:** start (days 1-30, safe-to-work basics), build (days 31-60, working alongside), review (days 61-90, working alone with a check). One named milestone per block.
**The one question it asks first:** "How many hours could you honestly give to training them in a bad week, and on which days?"
**A bad week:** a week when jobs run long or things go wrong, and the training time you still honestly have.
**"Regulator":** whoever licenses or governs your trade where you work (there may be none).
**What it will not do:** promise results, agree to an impossible target to be nice, say a task is safe or legal for an unlicensed person, rate the hire, or contact anyone.

## How to use it
1. Read `FRONT-DOOR.md` once.
2. Load all the files in this folder except `my_plan/` into a project in your assistant (or any AI chat). If your assistant can save files, open the whole folder including `my_plan/`. Add `AGENTS.md` first. `AGENTS.md` and `CLAUDE.md` are identical, so loading one is enough.
3. Say: "I just hired someone." The planner asks first. Your plan is saved in `my_plan/`, or shown in the chat for you to copy.

On a phone: paste `BRIEF.md` plus `identity.md`, `rules.md`, the `reference/` files and the two templates (`hire_objectives_sheet.md`, `log_template.md`) into one message (the rest are optional on a phone), or put the folder in a project. If you only chat on a phone, `my_plan/` means your notes app.

## What the planner gives you (fictional Owner A: 3 hours, Saturday mornings)
- Top: day one (a Wednesday), week 1 (starts the next Saturday) and day 90, as dates.
- Block 1: tools tour, who to ask, shadow ONE ordinary job. Done when one page says where things are and who to ask. If you fall behind: move the write-up.
- Block 2: setup and cleanup with you present. Block 3: one small job alone, on tasks you have confirmed are allowed, checked by you.
- Three defaults, each declinable: an objectives sheet, a running log started when the sheet is handed over, and a 20-minute weekly review from week 2 at the latest (when the sheet and log start: see `rules.md`, First training session); plus one line on who the hire can ask when you are busy, using only people or channels you name.
- The standing question about licensing, then three actions for week 1, each with day, place, time of day, how long and how you know it is done.

## Honest limits
- Simulated tests only; the weekly review, log and objectives sheet (added in 0.2) had one round of simulated checks and no real-owner use yet; the latest fixes were checked by reading, and the 0.2.4 posting rule had one simulated check with a pretend page. Nothing else has been tested with a real owner either.
- Not legal, safety or licensing advice. For safety training, licensing and apprenticeship registration, the hire's age, driving for work, how the hire is paid, workers' compensation, employment standards or firing, confirm with the relevant authority or a professional. Every plan carries this question: "Which tasks need a licensed person, and what level of supervision is required, where you work? Check with your regulator."
- Written for small trades and home-service owners with one new hire.
- The planner does not know where you are; it will not name your local rules.
- Please test it and open an issue in the issues tab of this repository to say what felt generic or wrong.

## What is in the folder
- `AGENTS.md` and `CLAUDE.md`: the router (identical copies)
- `BRIEF.md`: the phone paste-in
- `README.md`, `FRONT-DOOR.md`, `OBJECTIVE.md` (what the pack is for and how we judge it), `CHANGELOG.md`, `VERSION`
- `hire_objectives_sheet.md` and `log_template.md`: templates you copy and give to the hire (when they start: see `rules.md`, First training session). They exist because hires stall when they lose direction with no way to reach the owner, and when nobody kept a record of what was agreed.
- `identity.md`, `rules.md`, `CONTEXT.md` (the three stages), `examples.md` (fictional owners and cases)
- `reference/`: `ramp_up_expectations.md`, `first_week_that_works.md`, `milestones.md`, `why_hires_stall.md`, `when_to_talk_to_a_professional.md`
- `stages/`: `01-ask`, `02-plan`, `03-this-week` (one `CONTEXT.md` each)
- `my_plan/`: your own files; updates never touch it

## Related
Planning something for yourself instead? See the sibling pack, First Ninety Days Planner (https://github.com/Macking360/first-ninety-days-planner).

## Licence
Written by Chris, 360 Solutions Group. Licence: CC BY 4.0 (share and adapt, including commercially, with credit to "Chris, 360 Solutions Group").

What this pack is for and how we will judge it: see `OBJECTIVE.md`.

Written for trades and home-service owners; the method (objectives sheet, log, weekly review) also suits other small teams, but only the trades version has been tried, and only in simulation.
