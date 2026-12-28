#!/usr/bin/env python3
"""Constant-time lint over a built executable's disassembly.

Counts conditional jumps in each named function. The compiler's stack
check (a jump to `_overflow`, present in every function) is not counted:
it depends on the stack pointer, not on secret inputs. `cmov` and plain
arithmetic are branchless and pass.

    ct_lint.py EXECUTABLE [FUNCTION ...]     # default: check <crate>::main
    ct_lint.py --from-file objdump.txt FUNCTION ...

Exit status is 1 when any checked function has a counted conditional
branch, 2 on usage or input errors. This is an assembly-level check on
the emitted code, complementary to the branch-free shapes in
`core::hint::ct_*` and to the formal assembly constant-time layer
(`rattle/logic/assembly/src/ConstantTime.antt`, `tests/ct_crypto` on
`main`); it is not a compiler proof, and `#[inline]` helpers carry no
barrier against an optimizer reintroducing a branch at high
optimization — re-run this lint on the exact binary you ship.
"""

import argparse
import pathlib
import re
import subprocess
import sys

COND_JUMP = re.compile(r"^j[a-z]+$")
HEADER = re.compile(r"^[0-9a-f]+ <(.+)>:\s*$")
INSTR = re.compile(r"^\s*[0-9a-f]+:\t[0-9a-f ]+\t(\S+)(?:\s+(.*?))?\s*$")


def count_branches(disassembly: str) -> tuple[dict[str, int], dict[str, set[str]]]:
    counts: dict[str, int] = {}
    calls: dict[str, set[str]] = {}
    current: str | None = None
    for line in disassembly.splitlines():
        header = HEADER.match(line)
        if header:
            current = header.group(1)
            counts.setdefault(current, 0)
            calls.setdefault(current, set())
            continue
        if current is None:
            continue
        m = INSTR.match(line)
        if not m:
            continue
        mnemonic, operands = m.group(1), m.group(2) or ""
        if mnemonic == "call":
            target = re.search(r"<([^>]+)>", operands)
            if target:
                calls[current].add(target.group(1))
            continue
        if mnemonic == "jmp" or not COND_JUMP.match(mnemonic):
            continue
        if operands.rstrip().endswith("<_overflow>"):
            continue
        counts[current] += 1
    return counts, calls


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("executable", nargs="?", help="built ELF executable")
    ap.add_argument("functions", nargs="*", help="symbol names to check")
    ap.add_argument("--from-file", help="objdump -d output to read instead")
    args = ap.parse_args()

    if args.from_file:
        if args.executable:  # the first positional is a function name here
            args.functions = [args.executable, *args.functions]
            args.executable = None
        text = pathlib.Path(args.from_file).read_text()
    elif args.executable:
        exe = pathlib.Path(args.executable)
        if not exe.is_file():
            print(f"ct_lint.py: {exe} is not a file", file=sys.stderr)
            return 2
        try:
            run = subprocess.run(
                ["objdump", "-d", str(exe)], capture_output=True, text=True
            )
        except FileNotFoundError:
            print("ct_lint.py: objdump not found on PATH", file=sys.stderr)
            return 2
        if run.returncode != 0:
            print(f"ct_lint.py: objdump failed: {run.stderr.strip()}", file=sys.stderr)
            return 2
        text = run.stdout
        if not text:
            print("ct_lint.py: objdump produced no output", file=sys.stderr)
            return 2
    else:
        ap.error("an executable or --from-file is required")

    counts, calls = count_branches(text)
    wanted = args.functions or [n for n in counts if n.endswith("::main")]
    if not wanted:
        print("ct_lint.py: no functions named and no ::main found", file=sys.stderr)
        return 2
    failed = False
    for name in wanted:
        if name not in counts:
            print(f"ct_lint.py: no such symbol in disassembly: {name}", file=sys.stderr)
            return 2
        n = counts[name]
        print(f"{name}: conditional_branches={n}")
        uninspected = sorted(c for c in calls.get(name, set()) if c not in counts)
        if uninspected:
            print(f"{name}: note: calls not inspected: {', '.join(uninspected)}")
        failed |= n > 0
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
