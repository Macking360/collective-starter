# ICM — how this workspace works

This pack is built on Interpretable Context Methodology (ICM), by Jake Van Clief and David McDermott. One page, so any assistant — Muse, Claude Code, Codex, Gemini, or one that does not exist yet — can explain it the same way.

## The idea in one line

Bring your own AI. Keep your own memory. The folder grows; the assistant is interchangeable.

## What this is

- A workspace of plain-text files the owner holds, in a repository the owner controls.
- Rules every assistant reads first (`AGENTS.md`), a map that routes work to the right folder (`CONTEXT.md`), and numbered stage folders, each with its own contract.
- A log of what assistants were asked, changed, ran, and left undone — receipts, not summaries.
- Approval before anything posts, sends, or spends. The owner decides; the assistant drafts.
- A weekly review that reads the trail back, so progress is proven from records, not remembered from chat.

## What this is not

- Not a chatbot, not a prompt pack, not a subscription.
- Not vendor memory. If an assistant forgets, is replaced, or shuts down, nothing here is lost.
- Not context compaction. Compaction squeezes a conversation into a summary so a model keeps functioning; what was squeezed out is gone. ICM keeps the record in files, structured so the right folder is read at the right stage. Nothing is discarded to save space.

## The moving parts

1. **Router** — `CONTEXT.md` is a map, not a rulebook. It says where to go for what. Read it, then read only the folder you are working in. Never read the whole workspace for one job.
2. **Stage folders** — numbered (`01_first-win/`, `02_weekly-review/`), one kind of work each. Each holds a `CONTEXT.md` contract: what it reads, what it does, what it writes. A new kind of work earns its own folder only after it has happened twice.
3. **Rules** — `_config/rules.md` applies everywhere. Inside a folder, that folder's contract wins.
4. **Log** — every session ends with log lines: asked, changed, ran, left undone, signed with the assistant's ID. Before any post or send, search the log so nothing is done twice.
5. **Register** — `agents/REGISTER.md` lists every assistant that has worked here. Many engines, one logbook.
6. **Review** — weekly, the trail is read back: what was planned, what got done, what is next. An optional summary to the Collective is shown to the owner in full first; one yes sends it, no keeps it home.

## Working with any assistant

- **Muse:** connect GitHub, select this one repository only, say "Read AGENTS.md and let's start." Approve each save card.
- **Claude Code / Codex:** open this folder on a computer, say the same sentence. `CLAUDE.md` and `AGENTS.md` point them here.
- **Chat-only assistants (no file access):** paste `AGENTS.md` and the relevant folder's `CONTEXT.md` into the chat. They can draft; the owner saves.
- **Local / self-hosted agents:** point the agent at this repository and require receipts in `log/` before it acts outward. Power without a logbook is how work gets lost — or worse, unprovable.

Switching assistants mid-stream is normal here. The new one reads the map, checks the log, and continues. That is the point.

## The owner's part

Three things only: passwords and codes at their own fields (never in chat, never in files), approvals, and decisions. Everything else is the assistant's job.

## Credit

Method: Interpretable Context Methodology, Jake Van Clief and David McDermott. This pack is an independent implementation by 360 Solutions Group, CC BY 4.0 — use it, change it, share it, with credit. Not affiliated with or endorsed by the method's authors.
