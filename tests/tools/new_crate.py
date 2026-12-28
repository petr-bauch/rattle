#!/usr/bin/env python3
"""Scaffold a new Rattle crate that passes its `.dev` trial unedited.

Writes BUILD.bazel, src/lib.rt (one contracted function), specs/Lib.antt and
proofs/Lib.antt with the exact ThisTarget header, plus an Invariants.antt
header, into tests/<name>/. Run the trial with:

    (cd tests && bazel run //<name>:<name>.dev)

Usage:
  new_crate.py NAME [--force]
"""

import argparse
import pathlib
import re
import sys

IMPORTS = """from Prim.Native.Nat use suc, zero
from RattleGenerated.Prelude use
    Bool, Err, List, None, Ok, Option, Result, Some, [], bit_and, bit_or, bit_xor, cond, drop, eqb, false,
    inl, inr, leb, length, ltb, max, min, not, pos, refl, take, true, ℕ, ℤ, ⊤, ◌%◌, ◌&&◌, ◌*◌, ◌*ℤ◌, ◌++◌,
    ◌+◌, ◌+ℤ◌, ◌-◌, ◌-ℤ◌, ◌/◌, ◌<◌, ◌<ℤ◌, ◌>◌, ◌^◌, ◌||◌, ◌↔◌, ◌∷◌, ◌≡◌, ◌≢◌, ◌≤◌, ◌≤ℤ◌, ◌≥◌, ◌⊎◌
from std.Path use ap, subst, sym, ◌∙◌
"""


def files(name: str) -> dict[str, str]:
    header = (
        "from RattleGenerated.Prelude use ThisTarget\n"
        "mod {mod} ⦃this_target : ThisTarget⦄ where\n"
    )
    return {
        "BUILD.bazel": f"""# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0

load("@rattle//bazel:rules.bzl", "rattle_library")

rattle_library(name = "{name}")
""",
        "src/lib.rt": """#![targets("x86_64-linux")]

#[total]
pub fn larger_of(x: u8, y: u8) -> u8
    ensures { result ≡ specs.larger x y }
{
    if x < y { y } else { x }
}
""",
        "specs/Lib.antt": IMPORTS + """
abbrev pub larger : ℕ → ℕ → ℕ
larger x y = cond (ltb x y) y x
""",
        "proofs/Lib.antt": (
            header.format(mod="proofs")
            + f"""
from Rattle.core.specs.Lemmas.Auto use auto

pub ruleset default_tactic = (auto)
"""
        ),
        "proofs/Invariants.antt": (
            header.format(mod="invariants")
            + "\n-- Loop and recursion invariants for this crate go here.\n-- Add one as needed: `abbrev pub <fn> {𝓁} : <fn>-given {𝓁, _}`.\n"
        ),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("name", help="crate name (identifier; hyphens are mapped to _) ")
    ap.add_argument("--force", action="store_true", help="overwrite an existing crate")
    args = ap.parse_args()

    raw = args.name
    name = raw.replace("-", "_")
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
        print(f"new_crate.py: `{raw}` is not a crate name", file=sys.stderr)
        return 2
    if name in {"_", "crate", "self", "Self", "super", "extern"}:
        print(f"new_crate.py: a crate can't be named `{name}`", file=sys.stderr)
        return 2

    root = pathlib.Path(__file__).resolve().parent.parent / name
    if root.exists() and not args.force:
        print(f"new_crate.py: {root} already exists (use --force)", file=sys.stderr)
        return 2
    for rel, text in files(name).items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    print(f"wrote {root}")
    print(f"check it with: (cd tests && bazel run //{name}:{name}.dev)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
