# What each AI can do with your repo

This page is about whether an AI can open and save to your folder. For which assistant suits which job (posting, listening on X, building, drafting), see `ROLES.md`.

Checked 14 December 2026 (the Grok and Gemini app rows and the Grok section: 19 December 2026). These change often: your own test beats this page.

| AI | Your repo | How we know | Good for here |
|---|---|---|---|
| **Muse** (Meta) | Read and write through its GitHub connector, limited to the one repo you pick. Every save shows an approval card: read it and tap **Allow** (Muse's own safety check). Expect about six to ten cards in a first session. Muse must be told to pass `branch: main` on each write, or the write fails. A deploy key does not work from Muse's network (git over SSH is blocked). | Two full first sessions run by the author on a phone, 14 December 2026. First: 8 saves took 10 cards (one write failed on a missing branch) plus 9 typed "Approved". Second, after the folder changed: one up-front yes, 8 saves, 8 cards, no wasted card, no typed "Approved" per save. Muse cannot run `tools/log_check.py` (connector only): run it on a computer, or ask Claude Code or Codex to. Several tool calls per reply and scheduled runs: Muse says yes, not tested by us | Facebook and Instagram work you ask for; keeping the log |
| **Claude Code** (Anthropic) | Read and write, on a computer | Tested on the author's setup | Building files, checks, filing other agents' lines |
| **Codex** (OpenAI) | Read and write, on a computer or by pull request | Used on the author's setup | Same as above |
| **ChatGPT** chat app | Reads and searches; pushing goes through Codex | [OpenAI help](https://help.openai.com/articles/11145903); an author note records one successful write, route not recorded | Thinking, drafting, review |
| **Gemini** app | **It cannot save to your repo, and in our test it could not read it either.** On a phone, `Open my repository LINK` opened the GitHub app instead. On gemini.google.com it would not open the link, showed no GitHub option, and saw only the file names inside a ZIP. With `AGENTS.md`, `START.md` and `01_first-win/CONTEXT.md` attached by hand it followed them and gave the text of each file for you to paste. | Tested by the author on one Google Workspace account, phone and web, 19 December 2026. [Google help](https://support.google.com/gemini/answer/16176929) describes importing a repo; we did not find that option on this account and have not tried a personal one. | Thinking and drafting; text for you to paste |
| **Gemini CLI** (Google, on a computer) | Reads and writes through the GitHub tool server, with a token you create and keep yourself | [Gemini CLI docs](https://geminicli.com/docs/tools/mcp-server/); not tested by us. The usual token settings cover issues and pull requests, not file contents, so writing may need a wider token (our inference) | Same as Claude Code or Codex, once tested |
| **Gemini Enterprise** (Google Cloud) | A GitHub connector that can write files, commit and open pull requests | [Google Cloud docs](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/github); a business product, not the Gemini app; not tested by us | Teams already on it |
| **Grok** (xAI) | Reads and writes through its GitHub connector, limited to the repository you pick, after two steps: install the Grok app on GitHub (**Only select repositories**), then press Connect inside Grok's own settings. Installing alone does not connect it. **It shows no approval card: after your yes in chat it saves without asking again, and may not show you the text first.** | Tested by the author on one private repository, 17 and 19 December 2026. On the 17th it showed its line and waited for a yes; on the 19th it listed the file names, then saved a whole first session with no card and no preview. A repository that was not installed answered "404 Not Found". A fresh chat read the last log line correctly. Two planted instructions in repo files were reported to the owner, not followed. Its commits carry the owner's name and are unsigned, so the log line and a `log: grok@x:` start to the commit message are the record. On the 17th it added its register row only when asked; on the 19th it added it unprompted. On the free plan it sometimes says "High Demand": try again. Its list of tools changed between answers, so do not rely on a tool you have not seen it use. Grok's GitHub app asks GitHub for wide permissions (including administration and workflows) that cannot be narrowed: one repository only is what limits it | Research and drafting; notes in the log |

## Connecting Muse

0. First lock your GitHub account with two-factor sign-in (Settings, Password and authentication), then turn on GitHub's email privacy (Settings, Emails: **Keep my email addresses private** and **Block command line pushes that expose my email**). Muse's saves carry your GitHub name and email; this makes them a private noreply address.
1. In Muse, say `Connect my GitHub`, open the link it gives, sign in on GitHub and allow it. If Muse gives no link: open its side menu, then **More**, then **Connectors**, and look for GitHub (scroll; the list shows Gmail, Calendar and Drive first).
2. When GitHub asks, choose **Only select repositories**, pick just your copy, and press the green button at the bottom: **Install** the first time, **Save** later (nothing changes until you do). The GitHub phone app has no page for this; use the browser.
3. Say `Open my repository NAME, read AGENTS.md and let's start.`
4. When Muse shows an approval card to save something, read it (it should name only your copy), then tap **Allow**. Until you do, nothing is saved and Muse may report `policy_denied`. If Muse also asks you to type `Approved` first, do that. In our first run it asked every time; in our second, with one up-front yes, it did not.
5. Expect about six to ten cards in your first session. Muse writes the log in a few batches, not after every line, to keep the number down.

If the connector will not connect, do not fall back to a deploy key from Muse: its network blocks git over SSH.

## Connecting Grok

0. Turn on GitHub's email privacy first (same two settings as for Muse): Grok's saves carry your name and email too.
1. Open https://github.com/apps/grok-by-xai/installations/new. The page starts on **All repositories**: choose **Only select repositories**, pick just your copy, then press **Install & Authorize**.
2. In Grok open Settings, then Connect apps, then GitHub, and press **Connect**. Until you do, Grok says GitHub is not connected.
3. Check: https://github.com/settings/installations, **Configure** next to Grok. Repository access should list only your copy.
4. Say `Open my repository NAME, read AGENTS.md and let's start.` **Grok shows no approval card:** once you have said yes to the diary and given your time zone, it saves without asking again. If you want to see the text before each save, say so when you answer (we have not tested how well it keeps to that). Check that it added its own row to `agents/REGISTER.md`.
5. To undo: on GitHub press **Configure** then **Uninstall** (and revoke it at https://github.com/settings/apps/authorizations), and in Grok choose Disconnect.

## Connecting an agent that uses a deploy key (not Muse)

1. In Muse, ask it for a **public** key for this repo.
2. On GitHub: your repo, **Settings**, **Deploy keys**, **Add deploy key**.
   Paste the public key, tick **Allow write access**.
3. Ask Muse to read `BOOTSTRAP.md`.

A deploy key with write access can change everything in that repo and its
history. Use one repo per purpose, and never paste a private key anywhere.
