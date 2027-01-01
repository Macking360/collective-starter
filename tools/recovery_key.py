"""Make a recovery key for the Collective, and the scrambled check the Collective keeps.

    python3 tools/recovery_key.py

Prints the key ONCE and writes only the check (salt and verifier) to
02_weekly-review/output/outbox/recovery-check.json. The key is never written to a file.
Standard library only. The check is scrypt(key, salt, n=16384, r=8, p=1, 32 bytes), so the Collective can
recompute it from the key later without ever having held the key.
"""

import hashlib
import json
import secrets
import sys
from pathlib import Path

ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"        # no I, L, O or U: nothing to misread on paper


def new_key():
    raw = "".join(secrets.choice(ALPHABET) for _ in range(20))
    return "-".join(raw[i:i + 4] for i in range(0, 20, 4))


def verifier(key, salt_hex):
    k = "".join(key.split()).replace("-", "").upper().translate(str.maketrans({"O": "0", "I": "1", "L": "1"}))
    return hashlib.scrypt(k.encode(), salt=bytes.fromhex(salt_hex), n=2 ** 14, r=8, p=1, dklen=32).hex()


def main():
    out = Path(__file__).resolve().parent.parent / "02_weekly-review" / "output" / "outbox"
    out.mkdir(parents=True, exist_ok=True)
    key, salt = new_key(), secrets.token_hex(16)
    (out / "recovery-check.json").write_text(json.dumps({"salt": salt, "verifier": verifier(key, salt)}, indent=2) + "\n")
    print("Your recovery key (shown once, not saved anywhere):\n\n    " + key + "\n")
    print("Write it down or put it in your password manager now. It cannot be shown again.")
    print("Saved only the scrambled check: " + str(out / "recovery-check.json"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
