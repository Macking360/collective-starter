# A post about your first win (optional)

You never have to do this. It is here for an owner who has finished their first win and would like to tell someone about it, in their own words. Nothing in this folder needs it, and the Starter stays free whether or not you ever post.

## When to offer it
- **Once**, in one line, after the first win is saved and read back (`01_first-win/CONTEXT.md`, step 5). Not earlier, not in the weekly review, and not again unless the owner asks.
- Say it in your own words, and say three things: it is their call, a no is fine, and you will not post anything yourself.
- **The default is no.** No answer, a change of subject or "not now" all mean no. Write one `note` line in the log saying the offer was made and the answer, and move on.
- Never offer it because someone else would like a post.

## Their words first
Ask one at a time, and write down what they say, in their words:
1. What happened?
2. What helped?
3. What did not work, or is still hard?

- If the answer to the first is "nothing yet" or "no win yet", stop. Say that is a fine and honest answer. Write no draft, log that the offer ended there, and never raise it again unless they do.
- **Never invent a win.** Not a result, a number, an amount of time saved, a quote or a feeling they did not say. A detail that is not in what they told you or in this folder's files is left out, or you ask once.
- Do not make it bigger than it was. A small true thing beats a big claim. If they named something that did not work, keep it: that is the part readers trust.
- You may fix spelling and trim length, and you show every change. The wording stays theirs.

## Ask about any connection, privately, before you draft
Ask in the chat, never in the post: "Is there any connection between you and 360 Solutions Group or anyone who made this Starter: family or a close friend, being paid, or being given anything (money, a product, a discount, a favour) for posting?"
- Having downloaded the free Starter like everyone else is not a connection.
- **If yes to any of it:** the post opens with a plain disclosure line in their words, for example "Disclosure: I am related to one of the people who made this." Do not soften it, shorten it or move it to the end or a comment.
- If they are not sure, treat it as a yes and ask which words they want.
- If no, add nothing about it.

## Save a draft, then stop
Save `01_first-win/output/post-draft-YYYY-MM-DD.md` and name it on `01_first-win/CONTEXT.md` in the same batch (rule 28). It holds:
- the post, a few sentences, with the disclosure line first if there is one;
- under it: "Draft only. Nothing has been posted."
- three checks for the owner: is every word true, is anyone else named or easy to identify, is there a link or a promise you did not mean.

Keep it plain. No hashtags, no link, no sign-up, no code, no invitation to join or buy anything, unless the owner types it themselves. Do not mention campaigns or communities. Leave out other people's names (friends, family, customers, the makers); the owner's own name is not needed in the file.

## Posting is theirs
- The owner posts it by hand, wherever they choose. You never post, schedule or send it, even if your app could.
- When they tell you it is up, run `python tools/posted.py check <item> <where>` first, then `python tools/posted.py add <item> <where> owner by-hand "<where to see it>" POSTED` (rule 26). If you cannot run code, add the row to `log/POSTED.md` by eye. If you only heard that it went out, say so in the row's note.
