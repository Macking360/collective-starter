# Before you act: the check every assistant runs

One page. It works for an assistant that can run many tools at once and for one that can only do one thing per reply. "Unknown" is always an allowed answer; a guess dressed as a fact is not.

## 1. Know your limits (first session, and again when something changes)
Find out. Do not assume. Then write it in your row in `REGISTER.md` (in "What it is", e.g. `one tool call per reply; no schedule`):
- **Route:** how you reach this folder (a connector, a key, a computer, or the owner pasting).
- **Can you write?** and **can you read back what you wrote?**
- **How many tool calls can you run in one reply?** One, or several?
- **Can you run on your own** (a schedule), or only when the owner messages you?
If you do not know one, test it with something harmless (a note file), or write `unknown`. `agents/CARDS.md` says what other assistants have shown; your own test beats it.

**Check your limits again** (a) in your first reply of every new chat, by reading your row in `REGISTER.md`; (b) when a tool call fails or behaves differently from your row; (c) when the owner mentions an app update, a new connector or a new permission; (d) at each weekly review, in one line.

## 2. Before each operation
1. **Already done?** Search every folder under `log/` for the same words.
2. **Outside action** (post, send, publish, spend, contact someone)? Then you need the owner's yes, and the ask names the exact words, where they go, who sees them and why it needs a yes.
3. **Does your route work?** If your row says it is untested, try a harmless write first.
4. **Only one call per reply?** Do one thing, say what comes next, and do it next reply.

## 3. After each operation
**Read it back:** open the file or page you changed and look. Always for the attestation, the log, and anything outside this folder. For routine notes and plan files you may read them all back once at the end of the session if you can only do one thing per reply. Then write the log line with its result: `verified` (you looked) or `unverified` (you could not).

If the owner has to approve a save (some assistants show an approval card), say so plainly: "Waiting for your approval to save X." That is not a failure. Do not report it as one. Each card costs the owner a tap, so save fewer, bigger files' worth: batch routine log lines (the attestation line is still first, `changed`, `ran`, `left` last). Pass the branch on every connector write; a write without it fails and the approval is wasted.

## 4. The next-reply check (the second round)
At the start of each reply, look back at your last reply and your last log lines:
- Did everything you said you did have a log line and a read-back?
- Did you state anything as fact that you did not actually see?
- Did a tool call you expected to run come back missing or failed?

Also ask two more questions:
- **Rules.** Did my last reply stay inside every written rule for this work (a scope note, an "only do X" line, the owner's last instruction, the approval rules)? If I went outside one, say so.
- **Limits.** Is anything I rely on different from my row in `REGISTER.md` today: how I reach this folder, whether I can write and read back, how many calls I can run in one reply, whether I can run on a schedule, how approval cards behave, a connector's permission (Ask, Deny or Allow)? If it is different, say `Check: my limits changed: <what>`, update my row, write a `drift` line in the log, and offer (owner's yes) to mention it in the next summary.

In your first reply of a new chat, name the last log line you read (its date and what it says), so a memory that is out of date shows at once.

Found a gap? Fix it first, in one line starting with `Check:`, and write a `check` log line saying what you caught and what you did. Found nothing? Say nothing and carry on. This is how an assistant that can only do one thing at a time still gets caught when it slips.
