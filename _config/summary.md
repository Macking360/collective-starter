# The summary to the Collective

Only these fields. Anything else is refused.

| Field | What goes in it |
|---|---|
| `owner_approved` | `true`, only after the owner saw this exact summary and said yes |
| `period_start`, `period_end` | `YYYY-MM-DD` |
| `done_count` | how many actions got done, as a number |
| `tried` | what was tried, up to 500 characters |
| `lesson` | what you did, what happened, when it would apply, up to 1000 |
| `blocker` | what got in the way (optional), up to 500 |
| `assistant` | which assistant helped (optional) |
| `pack_version` | from `VERSION` (optional) |
| `member_code` | optional, only if the owner said yes to a code: `new` the first time, then the code the reply gave (`agents/COLLECTIVE-CARD.md`) |
| `recovery` | optional, only if the owner made a recovery key: the two values in `output/outbox/recovery-check.json` (`salt`, `verifier`). Never the key itself |

Never: your own name or handle, names of other people or customers, anything about a person you hired (name, performance, private details), messages, contact details, account or ad numbers, passwords, or exact money figures.

## Sending

One yes, one send. `POST https://360solutions.ca/api/collective` with `Content-Type: application/json` and the fields above. A `GET` of the same address describes them.

- `ok: true` with a `receipt`: write `Sent: [date], [receipt]` under the summary. If the reply has a `member_code` (you asked for `new`), write it on the card. If it has a `next`, follow "Coming back" in `agents/COLLECTIVE-CARD.md`; an older reply without these changes nothing.
- An error: fix what it names. If the words changed, show the owner again.
- Not found, or you cannot make web requests: save it in `02_weekly-review/output/outbox/`, say it was **not** sent, and give the owner the contact-form steps in `README.md`.
