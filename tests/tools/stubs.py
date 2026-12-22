#!/usr/bin/env python3
"""Generate proof-answer skeletons from a crate's `.dev` failures.

Runs `bazel run //CRATE:CRATE.dev` (or reads saved output with
`--from-file`) and prints one skeleton block per goal the trial left
open:

- grind failures in already-written answers (`.antt` errors quoting
  an `asks for` goal): the answer head with a `?todo` body;
- unanswered goals (`.rt` errors): the signature and clause the
  compiler itself suggests, copied into a skeleton.

Usage:
  stubs.py tests/rain
  stubs.py tests/rain --from-file dev-output.txt
"""

import argparse
import pathlib
import re
import subprocess
import sys

LOC = re.compile(r"-->\s*(\S+\.(?:antt|rt)):(\d+):(\d+)")
GOAL = re.compile(r"asks for\s+`([^`]+)`", re.S)
OPEN_GOAL = re.compile(r"goal (\S+), line (\d+) : (.*)")
SUGGESTED_SIG = re.compile(r"^pub (\S+) \{.+?\} : (\S+-goal) \{")
SUGGESTED_HEAD = re.compile(r"^([A-Za-z0-9_'-]+)\s+(.*?)\s*=\s*grind_qf\s*$")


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
    if proc.returncode not in (0, 1):
        tail = (proc.stderr or proc.stdout).strip().splitlines()[-5:]
        print(f"stubs.py: bazel run //{name}:{name}.dev exited {proc.returncode}:\n"
              + "\n".join(tail), file=sys.stderr)
        raise SystemExit(2)
    return proc.stdout + proc.stderr


def answer_head(source: pathlib.Path, lineno: int) -> str:
    """The head (`name binders`) of the answer clause covering `lineno`.

    Scans upward for a column-0 declaration head, so indented tactic
    lines, `let` bindings, and `= body` continuation lines resolve to
    their enclosing answer instead of being mistaken for the head.
    """
    lines = source.read_text().splitlines()
    if not (1 <= lineno <= len(lines)):
        return "?"
    for i in range(lineno - 1, max(-1, lineno - 40), -1):
        line = lines[i]
        if re.match(r"^(pub|from|mod|use|let)\b", line):
            continue
        m = re.match(r"^([A-Za-z0-9_'-]+)(?:\s+[^=\n]*)?\s*(=.*)?$", line)
        if not m:
            continue
        # A following indented `= body` line belongs to this head.
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if m.group(2) or re.match(r"^\s*=", nxt):
            head, sep, _ = line.partition(" = ")
            return (head.strip() if sep else line.strip().rstrip("=").strip())
    line = lines[lineno - 1]
    head, sep, _ = line.partition(" = ")
    return head.strip() if sep and head.strip() else line.strip()


def rt_skeleton(block: str, rel: str, line_no: int) -> str | None:
    """Skeleton from the compiler's own suggestion for an open goal."""
    sig = None
    clause = None
    for raw in block.splitlines():
        line = raw.strip()
        if SUGGESTED_SIG.match(line):
            sig = line
        elif sig and SUGGESTED_HEAD.match(line):
            clause = line
            break
    if not sig or not clause:
        return None
    goal_m = OPEN_GOAL.search(block)
    goal = " ".join(goal_m.group(3).split()) if goal_m else "(goal not quoted)"
    return f"-- {rel}:{line_no}: goal `{goal}`\n{sig}\n{clause}\n"


def antt_skeleton(block: str, rel: str, line_no: int, tests: pathlib.Path) -> str | None:
    goal_m = GOAL.search(block)
    if not goal_m:
        return None
    goal = " ".join(goal_m.group(1).split())
    src = tests / rel
    head = answer_head(src, line_no) if src.exists() else "?"
    return f"-- {rel}:{line_no}: goal `{goal}`\n{head} = ?todo\n"


def skeletons(output: str, tests: pathlib.Path) -> str:
    blocks = []
    # One error at a time: a goal quoted under a later error must never
    # be attributed to an earlier, unrelated one.
    for block in re.split(r"(?m)^(?=error: )", output):
        loc = LOC.search(block)
        if not loc:
            continue
        rel, line_no = loc.group(1), int(loc.group(2))
        if rel.endswith(".rt") and "has goals that" in block:
            skel = rt_skeleton(block, rel, line_no)
        elif rel.endswith(".antt"):
            skel = antt_skeleton(block, rel, line_no, tests)
        else:
            skel = None
        if skel:
            blocks.append(skel)
    if not blocks:
        return "-- no failures found\n"
    return "\n".join(blocks) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("crate", type=pathlib.Path, help="crate directory, e.g. tests/rain")
    ap.add_argument("--from-file", type=pathlib.Path, help="read dev output from this file instead of running bazel")
    args = ap.parse_args()
    crate = args.crate.resolve()
    try:
        output = args.from_file.read_text() if args.from_file else run_dev(crate)
    except OSError as e:
        print(f"stubs.py: {e}", file=sys.stderr)
        return 2
    print(skeletons(output, crate.parent), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
