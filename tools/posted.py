#!/usr/bin/env python3
"""Read and append log/POSTED.md, the shared list of what has gone out.

  python tools/posted.py check ITEM WHERE      exit 1 if ITEM is already POSTED or SCHEDULED at WHERE
  python tools/posted.py list [ITEM]
  python tools/posted.py add ITEM WHERE POSTED_BY HOW WHERE_TO_SEE STATUS [NOTE]

Exit codes: 0 clear, 1 already out (a line starting STOP), 2 bad usage,
3 the check itself failed. Only 1 with STOP means "already out"; 2 or 3 means
look at the place yourself. A missing list means nothing has been logged yet.
Standard library only. Appends rows; never edits or deletes one.
"""
import sys
from datetime import datetime
from pathlib import Path

LEDGER = Path(__file__).resolve().parent.parent / "log" / "POSTED.md"
LIVE = {"POSTED", "SCHEDULED"}
STATUSES = LIVE | {"FAILED", "REMOVED"}
HEADER = (
    "# POSTED: the one list of what has gone out\n\n"
    "Row format: time | item | where | posted_by | how | where_to_see | status | note\n"
    "Add at the bottom; never edit a row. Rules: log/POSTED.md in the starter, rule 26.\n\n## Posted\n"
)


def rows():
    if not LEDGER.exists():
        return []
    out = []
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 7 and parts[0][:2] == "20" and parts[0][4:5] == "-":
            out.append(parts)
    return out


def main(argv):
    if len(argv) < 2 or argv[1] not in {"check", "list", "add"}:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "list":
        for r in rows():
            if len(argv) < 3 or r[1] == argv[2]:
                print(" | ".join(r))
        return 0
    if cmd == "check":
        if len(argv) < 4:
            print("usage: check ITEM WHERE")
            return 2
        state = None
        for r in rows():
            if r[1] == argv[2] and r[2] == argv[3]:
                state = r[6]  # later rows win
        if state in LIVE:
            print(f"STOP: {argv[2]} is already {state} at {argv[3]}. Tell the owner; do not post again.")
            return 1
        print(f"clear: no live row for {argv[2]} at {argv[3]}. Still look at the place itself before posting.")
        return 0
    if len(argv) < 8:
        print("usage: add ITEM WHERE POSTED_BY HOW WHERE_TO_SEE STATUS [NOTE]")
        return 2
    vals = argv[2:8] + [argv[8] if len(argv) > 8 else ""]
    if vals[5] not in STATUSES:
        print("status must be POSTED, SCHEDULED, FAILED or REMOVED")
        return 2
    if any("|" in v for v in vals):
        print("do not use | inside a field")
        return 2
    stamp = datetime.now().astimezone().isoformat(timespec="minutes")
    line = " | ".join([stamp] + vals)
    LEDGER.parent.mkdir(exist_ok=True)
    text = LEDGER.read_text(encoding="utf-8") if LEDGER.exists() else HEADER
    with LEDGER.open("w", encoding="utf-8", newline="") as f:
        f.write(text + ("" if text.endswith("\n") else "\n") + line + "\n")
    print("added:", line)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except Exception as exc:  # a broken check must never look like "already out"
        print(f"CHECK FAILED ({type(exc).__name__}: {exc}). This is not an already-posted result; look at the place itself.")
        sys.exit(3)
