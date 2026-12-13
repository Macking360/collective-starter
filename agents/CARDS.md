# What each AI can do with your repo

Checked 13 December 2026. These change often: your own test beats this page.

| AI | Your repo | How we know | Good for here |
|---|---|---|---|
| **Muse** (Meta) | Read and write through its GitHub connector, limited to the one repo you pick. Each save needs you to reply **Approved** to its approval card. A deploy key does not work from Muse's network (git over SSH is blocked). | Tested on the author's own setup, 13 December 2026 (read, then write after approval). Tool calls per reply and scheduled runs: not yet tested | Facebook and Instagram work you ask for; keeping the log |
| **Claude Code** (Anthropic) | Read and write, on a computer | Tested on the author's setup | Building files, checks, filing other agents' lines |
| **Codex** (OpenAI) | Read and write, on a computer or by pull request | Used on the author's setup | Same as above |
| **ChatGPT** chat app | Reads and searches; pushing goes through Codex | [OpenAI help](https://help.openai.com/articles/11145903); an author note records one successful write, route not recorded | Thinking, drafting, review |
| **Gemini** app | Reads a snapshot of one repo you import on a computer (private repos need your GitHub linked to your Google account); later changes do not appear. Google's help page lists writing, but we have not seen how. One forum post (undated) reports file names listed and contents refused. | [Google help](https://support.google.com/gemini/answer/16176929); not tested by us | Reading and review; it can hand you text for you to save |
| **Gemini CLI** (Google, on a computer) | Reads and writes through the GitHub tool server, with a token you create and keep yourself | [Gemini CLI docs](https://geminicli.com/docs/tools/mcp-server/); not tested by us. The usual token settings cover issues and pull requests, not file contents, so writing may need a wider token (our inference) | Same as Claude Code or Codex, once tested |
| **Gemini Enterprise** (Google Cloud) | A GitHub connector that can write files, commit and open pull requests | [Google Cloud docs](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/github); a business product, not the Gemini app; not tested by us | Teams already on it |
| **Grok** (xAI) | Has a GitHub connector; whether it can write is unclear | Not tested; sources disagree | Not relied on until tested |

## Connecting Muse

1. In Muse, say `Connect my GitHub`, open the link it gives, sign in on GitHub and allow it.
2. When GitHub asks, choose **Only select repositories** and pick just your copy.
3. Say `Open my repository NAME, read AGENTS.md and let's start.`
4. When Muse shows an approval card to save something, read it, then reply **Approved** in the Muse chat. Until you do, nothing is saved and Muse may report `policy_denied`.

If the connector will not connect, do not fall back to a deploy key from Muse: its network blocks git over SSH.

## Connecting an agent that uses a deploy key (not Muse)

1. In Muse, ask it for a **public** key for this repo.
2. On GitHub: your repo, **Settings**, **Deploy keys**, **Add deploy key**.
   Paste the public key, tick **Allow write access**.
3. Ask Muse to read `BOOTSTRAP.md`.

A deploy key with write access can change everything in that repo and its
history. Use one repo per purpose, and never paste a private key anywhere.
