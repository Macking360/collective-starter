"""Upgrade an existing Starter folder from this newer one.

    python tools/upgrade.py <your-live-folder>            shows what would change
    python tools/upgrade.py <your-live-folder> --apply    does it

Run it from the NEWER folder. Three kinds of file:
  owner    my_plan/, log/ (not log/README.md), archive/, output/ folders, IDENTITY.md,
           ATTESTATION.md, agents/REGISTER.md, and any file you added: never touched.
  shared   CONTEXT.md, each numbered folder's CONTEXT.md and _config/rules.md (owners
           edit them on purpose): never
           overwritten; the new copy is saved beside yours as <name>.new to compare.
  starter  everything else (instructions, tools, add-on packs): updated if different, after
           the old copy is saved in archive/pre-upgrade-<old>-to-<new>/.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

NEW = Path(__file__).resolve().parent.parent
OWNER_FILES = {"IDENTITY.md", "ATTESTATION.md", "agents/REGISTER.md", "TIMELINE.md"}
OWNER_DIRS = ("my_plan/", "log/", "archive/", "output/")
SHARED = {"CONTEXT.md", "_config/rules.md"}
SKIP = {".git", "__pycache__"}


def kind(rel):
    if rel == "log/README.md":
        return "starter"
    if rel in OWNER_FILES or rel.startswith(OWNER_DIRS) or "/my_plan/" in rel or "/output/" in rel:
        return "owner"
    stage = re.fullmatch(r"\d\d_[^/]+/CONTEXT\.md", rel)
    return "shared" if rel in SHARED or stage else "starter"


def same(a, b):
    return a.read_bytes().replace(b"\r\n", b"\n") == b.read_bytes().replace(b"\r\n", b"\n")


def version(folder):
    path = folder / "VERSION"
    return path.read_text(encoding="utf-8").strip() if path.exists() else "unknown"


def main():
    args = [a for a in sys.argv[1:] if a != "--apply"]
    apply = "--apply" in sys.argv
    if len(args) != 1:
        sys.exit(__doc__)
    live = Path(args[0]).resolve()
    if live == NEW or not (live / "AGENTS.md").exists():
        sys.exit(f"Not a starter folder, or the same folder as this one: {live}")
    plan = {"add": [], "update": [], "review": [], "same": 0}
    for path in sorted(NEW.rglob("*")):
        rel = path.relative_to(NEW).as_posix()
        if not path.is_file() or SKIP & set(path.relative_to(NEW).parts) or rel.endswith(".new"):
            continue
        target, k = live / rel, kind(rel)
        if k == "owner":
            if not target.exists():
                plan["add"].append(rel)
        elif not target.exists():
            plan["add"].append(rel)
        elif same(path, target):
            plan["same"] += 1
        else:
            plan["review" if k == "shared" else "update"].append(rel)
    old, new = version(live), version(NEW)
    print(f"Upgrade {old} -> {new}   ({'APPLYING' if apply else 'dry run: nothing changed'})")
    for label, key in (("Add (missing)", "add"), ("Update (starter files; old copy saved first)", "update"),
                       ("Compare (yours is kept; new copy saved as <name>.new)", "review")):
        print(f"\n{label}: {len(plan[key])}")
        for rel in plan[key]:
            print("  " + rel)
    print(f"\nNever touched: your plan, log, identity, attestation, register, outputs, and any file you added.")
    if not apply:
        print("\nRun again with --apply to do it.")
        return
    backup = live / "archive" / f"pre-upgrade-{old}-to-{new}"
    for rel in plan["update"]:
        (backup / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(live / rel, backup / rel)
    for rel in plan["add"] + plan["update"]:
        (live / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(NEW / rel, live / rel)
    for rel in plan["review"]:
        shutil.copy2(NEW / rel, live / (rel + ".new"))
    print(f"\nDone. Old copies of updated files: {backup.relative_to(live).as_posix()}/")
    if plan["review"]:
        print("Compare these with the owner in plain words, keep or merge, then delete the .new files:")
        for rel in plan["review"]:
            print(f"  {rel}  vs  {rel}.new")
    check = live / "tools" / "log_check.py"
    if check.exists():
        result = subprocess.run([sys.executable, str(check)], capture_output=True, text=True, cwd=live)
        print("\nlog_check: " + (result.stdout + result.stderr).strip())
        if result.returncode:
            print("If it says the attestation is not recorded: add one line to your log, kind `note`, what "
                  "`attestation signed`, target `ATTESTATION.md`, result `recorded late`. Then run it again.")
    print("Then write a `changed` log line for this upgrade.")


if __name__ == "__main__":
    main()
