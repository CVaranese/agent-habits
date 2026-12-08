#!/usr/bin/env python3
"""
Append one line to the project's problem log (habits.json "problems": a path, relative to the project or absolute).

    python -I problem.py "bench.py exits 0 when the fixture is missing" [--project DIR]

For anything in the setup that got in the way of the work: a missing file, a tool that fails without an error, a
script that does the wrong thing, a rule or hook that blocked needed work. One line each, appended, never edited
here; the audits read the file and turn repeats into fixes. Several sessions can append at once.
"""

import argparse
import json
import sys
import time
from pathlib import Path

HEADER = ("# Problem log\n\nOne line per problem the setup caused (tools, scripts, hooks, missing files), appended "
          "with agent-habits `scripts/problem.py`.\nThe audits read it: a line seen twice becomes a fix. Handled "
          "lines get `(fixed: <what>)` at the end.\n\n")


def find_log(start):
    """(project folder, its "problems" path) from the nearest .claude/habits.json at or above `start` that names
    one. Files without the key are passed over: the user-level ~/.claude/habits.json is not a project's."""
    for d in (start, *start.parents):
        try:
            target = json.loads((d / ".claude" / "habits.json").read_text(encoding="utf-8")).get("problems")
        except (OSError, ValueError, AttributeError):
            continue
        if target:
            return d, target
    return None, None


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("text", help="what happened and where, one line")
    ap.add_argument("--project", default=".", help="project folder (default: the nearest one above the current folder)")
    args = ap.parse_args()
    project, target = find_log(Path(args.project).resolve())
    if not project:
        sys.exit(f"problem.py: no .claude/habits.json with a \"problems\" path at or above {Path(args.project).resolve()}")
    log = Path(target) if Path(target).is_absolute() else project / target
    text = " ".join(args.text.split())
    if not text:
        sys.exit("problem.py: empty text")
    log.parent.mkdir(parents=True, exist_ok=True)
    new = not log.exists()
    with open(log, "a", encoding="utf-8", newline="\n") as f:
        f.write((HEADER if new else "") + f"- {time.strftime('%Y-%m-%d %H:%M')} | {project.name} | {text}\n")
    print(f"logged in {log.as_posix()}")


if __name__ == "__main__":
    main()
