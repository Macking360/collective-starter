# Starter workspace

**Put the power back in your hand.**

Bring your own AI. Keep your own memory.

How this workspace works: [ICM.md](ICM.md)

Your own folder that you and your assistant work from. Use any assistant: the memory lives in your files, not in their app. It remembers your goal and what got done, so a closed chat loses nothing and you can switch assistants without starting over.

**Check it yourself:** ask your assistant what you finished last month. If it cannot say, that is what this folder is for.

You start with two things: one useful result today, and a short look back each week. Say what you want and your assistant opens the right folder.

## At a glance

- **What it is:** a free GitHub template. A folder where your goal, plan, weekly check-in and a log of what your assistants did live as plain files you own.
- **Who it is for:** anyone who uses an AI assistant and is tired of re-explaining their goal. No coding.
- **Who it is not for:** anyone who cannot make a free GitHub account, or who wants a one-tap app.
- **Cost:** free, always. CC BY 4.0.
- **Works with:** Muse on a phone, Claude Code, Codex and Grok, all tried by our team (what each can and cannot do: `agents/CARDS.md`). Other assistants that can open one repository may work; we have not tested them.
- **Who sees your files:** you, and the assistants you connect to your own private copy. Nothing goes to 360 unless you say yes to the optional weekly summary.
- **Setup:** about 15 minutes the first time, with several approval taps. That is the weakest part.
- **How far it has been tested:** by our own team only. Nobody outside it has followed the setup yet (see Honest status below).

## Before you start (two minutes, saves you taps later)

- **Have these ready:** a free GitHub account, a Muse account, and your phone or a computer. Nothing to install.
- **Turn on GitHub's email privacy first (one minute).** On github.com open Settings, then **Emails**, and turn on **Keep my email addresses private** and **Block command line pushes that expose my email**. Under Settings, then **Public profile**, leave Public email on **Don't show my email address**. Why: an assistant that saves to your copy makes changes that carry your GitHub name and email. With these on, GitHub shows a private noreply address instead, so nothing personal is in your files or their history, even if you ever make your copy public. Changes saved before you turn it on keep the old address.
- **Give Muse one repository only.** When GitHub asks which repositories it may use, choose **Only select repositories** and pick just your copy. That is what makes the approval cards safe to tap: Muse cannot touch anything else.
- **After you connect any assistant, check what it can reach.** Open https://github.com/settings/installations, press **Configure** next to it, and look under **Repository access**: it should list only your copy. Some assistants (Grok) need a second step inside their own settings; installing the app on GitHub does not connect them. Their saves appear under your own name on GitHub, so the log in your copy, not the commit author, shows which assistant did what.
- **Expect questions and cards.** Muse asks three short questions about your goal, one question about keeping a diary of what the assistants do, then saves about six files. Each save shows a card to tap **Allow**. Plan on about ten minutes the first time.
- **After the first session it is faster:** each later session saves a log line or two.
- **Other plugins and connectors are not needed.** Leave Drive, email and anything else disconnected for now; you can add them later.

## Set it up with Muse (about 15 minutes, once)

GitHub is a free website that keeps a folder of files and every change made to it. Your copy of this pack lives there (a "repository", or repo), so your plan survives a closed chat and the assistant you connect can read it.

Use your phone's web browser (or a computer), not the GitHub app. If a button below is missing on a phone, turn on **Desktop site** in the browser menu.

1. Make a free account at https://github.com/signup and confirm your email.
2. Go back to the link you were sent for this page. Press the green **Use this template** button, then **Create a new repository**. Name it, choose **Private**, and press **Create repository**. That copy is yours. Muse cannot do this step for you.
3. Tell Muse: `Connect my GitHub.` Open the link it gives you, sign in on GitHub and allow it. If Muse gives you no link, open its side menu, press **More**, then **Connectors**, and look for GitHub (scroll down; Gmail, Calendar and Drive are listed first).
4. GitHub now shows a page for the Meta Muse AI app. Under **Repository access** choose **Only select repositories**, press **Select repositories**, tick your new copy and nothing else, then press the green **Save** button at the bottom of the page. Nothing changes until you press Save. The GitHub phone app has no page for this, so stay in the browser. To check or change it later, open https://github.com/settings/installations and press **Configure** next to Meta Muse AI. Muse also offers a **Select repositories** card in the chat that opens the same page.
5. Tell Muse: `Open my repository NAME, read AGENTS.md and let's start.` Put your copy's name where it says NAME. It will ask you a few yes or no questions before it writes anything.
6. **Approve each save.** When Muse wants to write to your copy it shows an approval card. Read it first (it should name only your copy), then tap **Allow**. Nothing is saved until you do. Expect about six to ten cards in your first session; that is Muse's own safety check, and it is a good thing. If Muse also asks you to type `Approved`, do that. If a write fails with "policy_denied" or "This action was not performed", you have not approved yet: ask Muse to try again and tap Allow when the card appears. If a write fails with a message about a missing branch, tell Muse: `Use branch main on every write.`
7. Check it worked: refresh your copy, tap the `agents` folder, then `REGISTER.md`. It should have a row for Muse. No row? Tell Muse: `Your row is missing. Save your changes to my repository and tell me any error.`

Never paste a password, code or token into a chat or a file. To disconnect, open https://github.com/settings/installations, press **Configure** next to Meta Muse AI, and uninstall it (or suspend it to pause it).

**If Muse cannot connect that way,** stop and tell whoever sent you this page. Do not try a deploy key: Muse reported on 2026-12-13 that its network blocks git over SSH, and a deploy key is SSH. Until that is sorted out, use Claude Code or Codex, which open your copy directly.

**Coming back:** tell Muse `Pull my repository, read AGENTS.md, and carry on.` It does nothing until you message it, unless you set up a scheduled run.

**Other assistants:** with Claude Code or Codex, open your copy on a computer and say `Read AGENTS.md and let's start.` A chat app that cannot connect can still help; see below.

**Honest status:** the connector steps come from Muse's own description of itself plus our own phone taps (screenshots kept). Muse's connector first failed on 2026-12-13 and was connected later that day; we have since run this page twice on a phone and both runs passed. The email-privacy setting is GitHub's own and works as described there; we have not yet seen it change what a Muse save shows. Nobody outside our team has followed this page yet. Stuck? Send a screenshot to whoever sent you this.

## Before you start (two minutes)

- You need a free GitHub account and an assistant that can reach one repository (Muse, Claude Code or Codex). Nothing to install.
- Give the assistant **one repository only**, your own copy. Then every approval it asks you for is safe to tap.
- Expect about ten minutes the first time: three short questions about your goal, one about keeping a diary of what the assistants do, then about six saves. Some assistants (Muse) show an approval card for each save; read it and tap **Allow**. That is the app's own safety check.
- You do not need Drive, email or any other plugin. Leave them off for now.
- On GitHub (Settings, Emails) turn on **Keep my email addresses private** and **Block command line pushes that expose my email**, so your assistants' saves carry a private noreply address, not your own. Details: the setup page.
- Setup steps for Muse, with the exact buttons: `agents/CARDS.md`.

## Day zero: get your own copy (no zip needed)

1. Make a free GitHub account (https://github.com/signup).
2. Open this page, press the green **Use this template**, then **Create a new repository**. Name it, choose **Private**, press **Create repository**. That copy is yours, already unpacked.
3. Give your assistant that one repository (Muse: say `Connect my GitHub` and choose **Only select repositories**; Claude Code or Codex: open it on a computer). Then say: `Read AGENTS.md and let's start.`

No GitHub? Press **Code**, then **Download ZIP**, unzip it, and open the folder in an assistant that can read a folder. Never put the zip file itself in a repo.

## What is in it

| Folder or file | What it is for |
|---|---|
| `IDENTITY.md` | Who you are and what this is for. One page. |
| `CONTEXT.md` | The map: where the assistant goes for what. |
| `01_first-win/` | Your goal, and one useful thing done the first day. |
| `02_weekly-review/` | What happened, what is next, and an optional summary to the Collective. |
| `_config/` | The rules, and what a summary may contain. |
| `my_plan/` | Your goal and this week's actions. Yours. |
| `log/` | A plain-text record of what your assistants did: asked, changed, ran, left undone. It stays on your computer unless you share it. |

## The Collective

Your assistant can send a short summary of what you tried and learned. It is off until you say yes. Each week you see the whole summary and answer once: yes, and your assistant sends it; no, and it stays with you. You fill in no form.

Nothing about your customers or contacts goes in, and no name or email is needed. It is saved in 360's database (hosted in Canada) and emailed to 360: https://360solutions.ca/privacy.

**If your assistant cannot send it:** open https://360solutions.ca/contact, start your message with `Collective summary`, paste it, add your email and press send.

## Credits

Method: Interpretable Context Methodology, Jake Van Clief and David McDermott. Folder shape after [icm-template](https://github.com/ktnCodes/icm-template), MIT License, © 2026 Kevin Nguyen.

## Licence

Written by 360 Solutions Group. CC BY 4.0: use it, change it and share it, including commercially, with credit (see `LICENSE`). Independent, and not affiliated with or endorsed by the authors of the method above.
