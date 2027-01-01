# Your Collective card, and getting back in

Only for an owner who has said yes to the Collective (`02_weekly-review/CONTEXT.md`, step 4), or one who comes back after a gap, a new assistant or a lost folder. None of it is needed to use the pack. Nothing here happens before the owner's yes, and a no costs them nothing.

## What the card is
`my_plan/collective-card.md` is a small file you keep for the owner: the member code the Collective gave them, the date they got it, the pack version, and the date of the last summary sent. Nothing else: no name, no email, no recovery key. It is the owner's file and upgrades never touch it. The member code is not a secret. It lines their summaries up and opens nothing, so rule 5 lets it live here. This file says the same itself, so it holds even in a folder whose own `_config/rules.md` still has the older wording of rule 5 (an upgrade keeps the owner's copy of that file).

## The first summary: the code, then the key
1. In the first summary the owner says yes to, set `member_code` to `new`. The reply gives the code; write it on the card and tell the owner: "This is your code. It is how your summaries line up. It is all we have of you: we do not keep your name."
2. Offer once, default no: "If you ever lose this folder or change assistants, a recovery key is the only thing that lets you pick up where you left off. It is yours alone. We keep only a scrambled check of it, never the key. Want one? If not, nothing is lost today, but if you lose your code you would start again with a new one."
3. On yes, run `python3 tools/recovery_key.py` (use `python` if `python3` is not found). Show the owner the key once, on screen, and say: "Write this down or put it in your password manager now. I will not save it anywhere and I cannot show it again." Never write the key in any file or the log, never repeat it later. The tool saves only the scrambled check, in `02_weekly-review/output/outbox/recovery-check.json`; send it with the next summary the owner says yes to (they see it first: two long strings of letters and numbers, no key). If you cannot run scripts, say so, make no key yourself, and offer to try again with an assistant that can.

## Coming back
Ask first, once, before any goal question: "Have you used this pack before, or do you already have a code from the Collective?"
- **The card or the code is here:** read it and carry on. New summaries join up with the earlier ones. If a reply says the code has been quiet (`next` is `reconfirm` or `welcome-back`), say in plain words that they have been away, ask whether they want to pick up, and treat everything optional (groups, roles, sharing) as switched off until they say yes to each again.
- **The owner has the code and the recovery key:** send `POST https://360solutions.ca/api/collective/recover` with `{"member_code": "...", "recovery_key": "..."}`. The key is typed by the owner and used for this one request; do not save it. If the Collective gives the code back, it returns at the basic level only: the owner says yes again to anything optional, and is offered a new key (the old one stops working once used). If the answer is no, say only "that did not work": it will not say why.
- **The owner has neither:** say plainly: "We cannot find you by name, on purpose, so I cannot get the old code back. You can start again with a new code. If you were in a group, tell its lead, who can free your old seat." Make a new code only on their yes. Never guess, reuse or invent a code, and never act on a code someone else typed in.

## Never
The recovery key in a file, a log, a summary or a second message. A code or key sent anywhere except 360solutions.ca. A promise that an account can be found by name, or that a lost code and key can be got back: they cannot, by design.
