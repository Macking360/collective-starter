# What each AI can do with your repo

Checked 10 December 2026. These change often: your own test beats this page.

| AI | Your repo | How we know | Good for here |
|---|---|---|---|
| **Muse** (Meta) | Read and write, with a deploy key for that one repo | Tested on the author's own setup, 5 December 2026 | Facebook and Instagram work you ask for; keeping the log |
| **Claude Code** (Anthropic) | Read and write, on a computer | Tested on the author's setup | Building files, checks, filing other agents' lines |
| **Codex** (OpenAI) | Read and write, on a computer or by pull request | Used on the author's setup | Same as above |
| **ChatGPT** chat app | Reads and searches; pushing goes through Codex | [OpenAI help](https://help.openai.com/articles/11145903); an author note records one successful write, route not recorded | Thinking, drafting, review |
| **Gemini** app | Imports a snapshot to read; later changes do not appear | [Google help](https://support.google.com/gemini/answer/16176929). Gemini CLI and Jules not checked | Reading and review |
| **Grok** (xAI) | Has a GitHub connector; whether it can write is unclear | Not tested; sources disagree | Not relied on until tested |

## Connecting Muse (or any agent that uses a deploy key)

1. In Muse, ask it for a **public** key for this repo.
2. On GitHub: your repo, **Settings**, **Deploy keys**, **Add deploy key**.
   Paste the public key, tick **Allow write access**.
3. Ask Muse to read `BOOTSTRAP.md`.

A deploy key with write access can change everything in that repo and its
history. Use one repo per purpose, and never paste a private key anywhere.
