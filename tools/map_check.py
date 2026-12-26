"""Check that the map, the folders and the files they name agree (rule 21).

    python tools/map_check.py

Exit 1 if anything is wrong:
  - a numbered folder (01_..., 02_...) is not on CONTEXT.md, or has no CONTEXT.md of its own
  - a CONTEXT.md names a file or folder that is not there (from its own folder or the top)
  - a numbered folder's CONTEXT.md names a later numbered folder (rule 30: work flows one way)
  - a file is over its size: AGENTS.md and CLAUDE.md 60 lines, any CONTEXT.md 80,
    other .md files 200 (the log, archive/ and CHANGELOG.md are exempt)
Paths the owner's work creates later (my_plan/, output/, log/, archive/, and names
with YYYY or <...> in them) are not checked for existence. It reads files only and
changes nothing.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LATER = ("my_plan", "output", "log", "archive")
EXEMPT = {"CHANGELOG.md", "TIMELINE.md"}


def lines(path):
    return len(path.read_text(encoding="utf-8-sig").splitlines())


def named_paths(text):
    for token in re.findall(r"`([^`\s]+)`", text):
        if "/" in token or re.search(r"\.(md|py)$", token):
            yield token


def created_later(token):
    parts = [p for p in token.split("/") if p not in ("", ".", "..")]
    return not parts or parts[0] in LATER or any(p in LATER for p in parts) or "YYYY" in token or "<" in token or "*" in token


def main():
    problems = []
    root_map = (ROOT / "CONTEXT.md").read_text(encoding="utf-8-sig")

    stages = sorted(d for d in ROOT.iterdir() if d.is_dir() and re.match(r"\d\d_", d.name))
    for stage in stages:
        if stage.name not in root_map:
            problems.append(f"{stage.name}/: not on CONTEXT.md")
        if not (stage / "CONTEXT.md").exists():
            problems.append(f"{stage.name}/: has no CONTEXT.md")

    for contract in [ROOT / "CONTEXT.md"] + [s / "CONTEXT.md" for s in stages if (s / "CONTEXT.md").exists()]:
        text = contract.read_text(encoding="utf-8-sig")
        for token in named_paths(text):
            if contract.parent != ROOT and "<" not in token:
                later = re.match(r"(?:\.\./)?(\d\d)_", token)
                if later and int(later.group(1)) > int(contract.parent.name[:2]):
                    problems.append(f"{contract.relative_to(ROOT).as_posix()}: names `{token}`, a later folder (rule 30)")
            if token.startswith("python ") or created_later(token):
                continue
            if not (contract.parent / token).resolve().exists() and not (ROOT / token).exists():
                problems.append(f"{contract.relative_to(ROOT).as_posix()}: names `{token}`, which is not there")

    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        if rel.parts[0] in (".git", "log", "archive") or path.name in EXEMPT:
            continue
        if rel.as_posix() in ("AGENTS.md", "CLAUDE.md"):
            limit = 60
        elif path.name == "CONTEXT.md":
            limit = 80
        else:
            limit = 200
        count = lines(path)
        if count > limit:
            problems.append(f"{rel.as_posix()}: {count} lines, over {limit}; split it and link the parts")

    print("\n".join(problems) if problems else "map, folders and sizes agree")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
