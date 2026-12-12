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
| `credit_name` | the owner's name for credit (optional, off unless they ask) |
| `pack_version` | from `VERSION` (optional) |

Never: names of other people or customers, anything about a person you hired (name, performance, private details), messages, contact details, account or ad numbers, passwords, or exact money figures.

## Sending

One yes, one send. `POST https://360solutions.ca/api/collective` with `Content-Type: application/json` and the fields above. A `GET` of the same address describes them.

- `ok: true` with a `receipt`: write `Sent: [date], [receipt]` under the summary.
- An error: fix what it names. If the words changed, show the owner again.
- Not found, or you cannot make web requests: save it in `02_weekly-review/output/outbox/`, say it was **not** sent, and give the owner the contact-form steps in `README.md`.
