# Triage of the external-agent feedback appendix

This file records what became of the external-agent feedback appendix (the
`rattle-base64` build). The main feedback items themselves shipped in PR #8;
this covers the appendix, which concerns Rattle Agentic Forge and
`rattle-forge.py`. There is no Forge in this repository, so most bullets are
not actionable here; they are recorded so nobody re-derives the mapping later.

## Already solved by this repository's tooling

- **No local check.** Here, `bazel run //PACKAGE:NAME.dev` rechecks proofs
  locally after each edit, with no push involved. The Forge gap is real but
  belongs to the Forge.

## Transferable to this repository

- **`elf_lint` branch information.** A count of conditional branches (and a
  disassembly summary) is what constant-time review needs. Shipped as
  `tests/tools/ct_lint.py`, which counts conditional jumps in the emitted
  assembly (a `ctbin::branchy` fixture must fail it; `ctbin::branchless`
  must pass). This sits alongside the formal assembly constant-time layer
  merged in PR #7 (`rattle/logic/assembly/src/ConstantTime.antt`,
  `tests/ct_crypto`); `ct_lint.py` is the cheap pre-check, that layer is
  the proof.
- **Opaque skip reasons.** The analogous risk here is a silent pass. The
  obligation accounting shipped in PR #8 (`no_obligations` trial lines,
  per-function goal counts) is the same fix in this codebase's terms:
  every green result says what was actually checked.
- **Structured JSON schema for `audit challenge --witness`.** The analogue
  here is the machine-readable diagnostics flag; schemas for structured
  output are documented where the flag is defined.

## Not applicable here (Forge-side)

- Merge-before-audit ordering, the auditor's own challenge lifecycle, the
  Switch/forge-store plug-in registration bugs, push-header relaying, and the
  UI stack listing: all Forge service behaviour with no counterpart in this
  repository.
- `kind = "story"` modules passing while panicking, and `silicon.bench`
  returning `ok: false` with no reason: Forge run concepts. In this
  repository, `#[test]` functions run under `bazel test` and benchmarks are
  ordinary Bazel targets; neither has a "reported but not executed" mode.
- CLI rough edges (`pull` requiring `jj`, merged-stack `409`s,
  `.jj/forge-stack-rev`, one-field-per-`422` `module.toml` validation, the
  empty-stack message): all in `rattle-forge.py` or the Forge service. This
  repository's crates are described by `BUILD.bazel`, not `module.toml`.
- "Earlier, now fixed" plug-in items: already resolved upstream in the Forge.

## AnTT friction spikes (feedback 7b, 7c): investigated, deferred

Both were scoped against the plan's kill criteria and deferred rather than
half-landed; neither is a language promise either way.

- **Numeral defaulting to native ℕ (7b).** An unconstrained numeral's type
  is a metavariable in the elaborator (`antt/crates/antt-elab`), and there
  are two ℕs in play (native unary-free `Prim.Native.Nat.ℕ` and
  `std.Nat.ℕ`). Defaulting in the elaborator's solving order risks silently
  picking the wrong one in existing code and changing which lemmas apply.
  The current refusal already names the fix (`◌≡◌ {A = ℕ} …` or a typed
  `let`), and the scaffold ships the imports that make the common cases
  infer. Revisit only with a corpus-wide ambiguity study.
- **Automatic `unfolding` for closed terms in `refl` (7c).** AnTT's
  shut-definition discipline is a performance invariant, not just a
  preference: a shut call compares by its arguments, which keeps checking
  cheap, and tactics treat shut calls as unknowns by design. Unfolding
  automatically on closed terms would change step counts across the whole
  library and can loop through mutually recursive definitions. The
  `unfolding` line is one line and the refusal names it exactly. Revisit
  only behind a measured step-limit study.

## Follow-up

If the Forge adopts a local working-tree check, the natural implementation is
to run the same `theorem --trial` step this repository's `.dev` target runs,
against an ephemeral upload that does not bump the stack revision.
