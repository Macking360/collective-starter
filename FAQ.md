# Questions people ask

**Find your answer fast:** [Quick answers](#quick-answers) · [Before you start](#before-you-start) · [Connecting your assistant](#connecting-your-assistant) · [Your first session](#your-first-session) · [Day to day](#day-to-day) · [Weekly review](#weekly-review) · [Sharing with the Collective](#sharing-with-the-collective) · [When something goes wrong](#when-something-goes-wrong) · [About us](#about-us)

Assistant: answer from this page in plain words, then stop. If the question is not here, say so honestly, do not guess, and tell the owner they can ask on the Starter's Issues page on GitHub (it is public, so no private details). The owner's goal and diary stay in their own copy.

## Quick answers
- **Is it free?** Yes, and it will always be free.
- **What do I need?** A free GitHub account, an AI assistant that can open one repository, and your phone or a computer.
- **How long?** About two minutes to make your copy once you have a GitHub account (our estimate); a few minutes to make and lock the account; then your first session with your assistant.
- **Who can see my files?** You, and the assistants you connect to your own private copy. Nothing goes to 360 unless you say yes to the optional weekly summary.
- **Which assistants work?** Muse on a phone, Claude Code, Codex and Grok have been tried by our team. `agents/CARDS.md` says what each can and cannot do. You can switch any time.
- **I am stuck.** Look in [When something goes wrong](#when-something-goes-wrong), or ask on the Issues page.

## Before you start
**What do I need before I start?** A free GitHub account, an assistant that can open one repository (see `agents/CARDS.md`), and your phone or a computer. Nothing to install.

**How long does it take?** Making your copy takes about two minutes once you have a GitHub account. Making and locking the account takes a few minutes more (signing up with Google is a few clicks). Then your first session, with several approval taps. The two minutes is our estimate. Each later session is shorter.

**Can I do it on my phone?** Yes. Use your phone's web browser for the GitHub steps, not the GitHub app (it has no page for choosing repositories).

**Do I have to sign in with Google?** No. On the GitHub sign-up page you can choose **Continue with Google**, or use an email and password. Either way, confirm your email, then lock the account (next answer). If you use Google, turn on GitHub's email privacy too: your Google address becomes your GitHub address.

**Why lock the account before connecting an assistant?** Connecting gives an assistant the power to save into your copy, so the account behind it should be hard to take over first. In GitHub, Settings, **Password and authentication**, turn on two-factor authentication with an authenticator app, and save your recovery codes where only you can reach them: GitHub Support cannot restore an account if you lose both your second step and your codes. You do these taps yourself. No assistant needs your password or a code.

**What is GitHub, and why do I need it?** GitHub is a free website that keeps a folder of files and every change made to it. Your copy of the Starter lives there, so your plan survives a closed chat and your assistant can read it.

**What is GitHub email privacy, and do I need it?** When an assistant saves to your copy, the change carries your GitHub name and email. In GitHub Settings, then Emails, turn on **Keep my email addresses private** and **Block command line pushes that expose my email**. Do this first: changes saved before you turn it on keep the old address.

**How do I get the Starter?** Open the Starter page on GitHub, press **Use this template**, then **Create a new repository**, and choose **Private**. Then connect your assistant to your copy and say: `Read AGENTS.md and let's start.`

**Why Private?** Your goals and your diary of what your assistants did are yours. Private means only you, and anyone you invite, can see them.

## Connecting your assistant
**My assistant says it cannot see my folder. What now?** Connect it to GitHub and, when GitHub asks which repositories it may use, choose **Only select repositories**, pick just your copy, and press **Install** (or **Save** if it was installed before). Signing in and allowing alone does not give it access, and it may report a file as not found (404). If you have two GitHub accounts, say which one to use. Then ask your assistant to open one file from your copy. A connector that exists is not always a linked one.

**I installed the app on GitHub but my assistant says GitHub is not connected.** Some assistants (Grok, in our test) need a second step inside their own settings: Settings, Connect apps, GitHub, **Connect**. Installing on GitHub alone does not connect them.

**I cannot find GitHub in Muse.** Open Muse's side menu, then **More**, then **Connectors**, and look for GitHub. The list shows Gmail, Calendar and Drive first, so scroll.

**Why only one repository?** So the assistant cannot touch anything else. It is what makes the approval cards safe to tap.

**How do I check what my assistant can reach?** Open https://github.com/settings/installations, press **Configure** next to the assistant, and read **Repository access**. It should list only your copy.

**How do I take the access away?** On that same page press **Configure**, then **Uninstall** (or suspend it to pause it). You can connect again any time. Some assistants also have a Disconnect button in their own settings.

**Do I need to connect Drive, email or other tools?** No. Leave them disconnected for now.

## Your first session
**What will my assistant ask me?** Three short questions about your goal, then one question about keeping a diary of what the assistants do. Your answers to the goal questions are not saved until you have said yes to the diary.

**What is the diary question for?** It is your OK for a short log in your own copy of what each assistant did, so you can always see who changed what and when. It stays in your copy and nothing is sent anywhere.

**Why does Muse keep showing Allow cards?** Each time it saves a file in your copy, Muse's app shows a card to tap **Allow**. That is the app's own safety check. Muse itself says to expect about six to ten the first time. After that it is usually one or two.

**Why does Muse ask me to approve every save, and can I turn it off?** In Muse, writes are set to Ask, and the only other choice is Deny. There is no way to turn the cards off. It is the app's own safety rule. See `SAFETY.md` for how to make each approval low-stakes.

**What files does it save?** Your attestation, your assistant's register row and log, your goal, a short identity note and a first note. Nothing outside your copy changes.

**Will my assistant ask me to post about this?** Once, after your first win, and a no is fine. If you say yes, it helps you write a few sentences from what you tell it, in your words, and asks whether you have any connection to the people who made the Starter so that can be said plainly. It saves a draft and never posts: you post it yourself, only if you want to.

**It asked what time zone I am in. Why?** So log times are right. The log stamps each line with the time offset your computer's clock reports, and your time zone is saved once in `IDENTITY.md`.

**Whose name shows on my assistant's saves?** Yours. GitHub records a connector's saves under your name and email, unsigned. That is why each assistant keeps its own log and starts its commit messages with `log: <its ID>:`. The log, not the GitHub author line, tells you which assistant did what.

## Day to day
**What happens if I close the chat?** Nothing is lost. Your memory is the files in your folder, not the chat. In a new chat, ask your assistant to read the folder again.

**Can I switch to a different assistant?** Yes. A new assistant reads the files and carries on. It should add itself to your register before its first log line; if it does not, ask it to.

**I use Muse's Goals tab. Does it count?** In our tests, Muse says the Goals tab inside Muse is a separate list from your folder. Other assistants and GitHub cannot see it, and nothing copies between them on its own. Your folder is your record: tell your assistant your goals in chat and it writes them in `my_plan/goal.md`.

**Do I need the other screens in Muse?** No. If you use them, your assistant can copy new entries into your folder with your yes (see `agents/NATIVE-SURFACES.md`). The Starter works with a plain chat and your folder. The extra screens are optional.

**Can more than one assistant use my folder?** Yes. Each one gets its own row in your register and its own log, so you can see who did what.

**How do I keep my work safe?** Open `SAFETY.md`. Your assistant will also offer one protection at a time when it starts to matter.

**How do I undo a save?** Every save is recorded. Tell your assistant "undo the last save", and check the result.

## Weekly review
**What is the weekly review?** A short look back each week: what you planned and what got done. Your assistant helps you do it from your folder.

**What if I miss a week?** Nothing breaks. Ask your assistant to do the review when you are ready.

## Sharing with the Collective
**What does the Collective receive from me?** Nothing, unless you say yes. After your weekly review your assistant can offer a short summary: what you tried, what you learned, what got in the way. You read every word first. It holds no email and no links. Add a credit name only if you want one.

**Can I take a summary back?** You can ask. A summary is anonymous unless you added a credit name, so send a line from it, or the credit name you used, through https://360solutions.ca/contact and we will do our best to find it and delete it.

**Why would I send one?** It helps us fix the Starter for the next person. It is optional, and the Starter works the same if you never send one.

## When something goes wrong
**My assistant forgot everything.** Your memory is the files, not the chat. Ask it to read your folder (start with `CONTEXT.md`) and carry on.

**My assistant could not save. Is the work lost?** No. It should hand you the work as a download, with steps to add it, without being asked; if it does not, ask. Unzip it, open your copy on github.com, press **Add file**, then **Upload files**. If a file already exists there, add only the new lines instead of uploading over it. Until you can see it on GitHub, treat it as not saved.

**The log check fails, or my assistant cannot run it.** `tools/log_check.py` is a small Python script that checks the log's format and lists who did what. If your assistant cannot run it, run it on a computer, or ask an assistant that can run files, such as Claude Code or Codex. A failed check names the line to fix; nothing else depends on it. One common message is that an assistant is not in `agents/REGISTER.md`: ask that assistant to add its row.

**The times in my log are wrong.** The Starter uses the time offset your computer's clock reports. Tell your assistant your time zone and ask it to correct the lines it wrote.

**A step does not match what I see on my screen.** Apps change their screens. Tell your assistant, which can help another way, and you can include it in your weekly summary so we fix the Starter.

**It asked me to approve something I did not understand.** Say no and ask it to explain. Nothing outside your folder should need a yes in the first session.

## About us
**Who makes this?** 360 Solutions Group. More: https://360solutions.ca/collective

**Is it really free?** Yes. The Starter is free to use and share (CC BY 4.0), and it will always be free.

**How far has it been tested?** By our own team only. Nobody outside it has followed the setup yet. The README's Honest status paragraph has the details and is kept up to date.
