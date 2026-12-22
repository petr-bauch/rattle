#!/usr/bin/env python3
"""Generate proof-answer skeletons from a crate's `.dev` failures.

Runs `bazel run //CRATE:CRATE.dev` (or reads saved output with
`--from-file`), extracts each error's location, the answer head on
that source line, and the goal statement the error quotes, and
prints one skeleton block per failure: the goal as a comment and
the answer head with a `grind` placeholder to fill in.

Usage:
  stubs.py tests/rain
  stubs.py tests/rain --from-file dev-output.txt
"""

import argparse
import pathlib
import re
import subprocess
import sys

LOC = re.compile(r"-->\s*(\S+\.antt):(\d+):(\d+)")
GOAL = re.compile(r"asks for\s+`([^`]+)`", re.S)


def run_dev(crate: pathlib.Path) -> str:
    tests = crate.parent
    name = crate.name
    proc = subprocess.run(
        ["bazel", "run", f"//{name}:{name}.dev"],
        cwd=tests,
        capture_output=True,
        text=True,
        timeout=600,
    )
    return proc.stdout + proc.stderr


def answer_head(source: pathlib.Path, lineno: int) -> str:
    lines = source.read_text().splitlines()
    if not (1 <= lineno <= len(lines)):
        return "?"
    line = lines[lineno - 1]
    head, sep, _ = line.partition(" = ")
    if sep and head.strip():
        return head.strip()
    return line.strip()


def skeletons(output: str, tests: pathlib.Path) -> str:
    blocks = []
    for m in LOC.finditer(output):
        rel, line_no = m.group(1), int(m.group(2))
        rest = output[m.end():]
        goal_m = GOAL.search(rest)
        goal = " ".join(goal_m.group(1).split()) if goal_m else "(goal not quoted)"
        src = tests / rel
        head = answer_head(src, line_no) if src.exists() else "?"
        blocks.append(
            f"-- {rel}:{line_no}: goal `{goal}`\n{head} = grind (TODO)\n"
        )
    if not blocks:
        return "-- no failures found\n"
    return "\n".join(blocks)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("crate", type=pathlib.Path, help="crate directory, e.g. tests/rain")
    ap.add_argument("--from-file", type=pathlib.Path, help="read dev output from this file instead of running bazel")
    args = ap.parse_args()
    crate = args.crate.resolve()
    output = args.from_file.read_text() if args.from_file else run_dev(crate)
    print(skeletons(output, crate.parent), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
