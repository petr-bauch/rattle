---
name: review
description: Review pull requests and diffs in this repository (Rattle compiler/library crates, AnTT tactics/proofs, tests/, and skills). Use when inspecting PRs or posting inline review comments.
license: Apache-2.0
---

# Reviewing pull requests in Rattle

Keep reviews read-only against the current working tree, check repo-specific invariants that general Rust/proof reviews miss, and use GitHub's REST API rather than `gh pr view`.

## Inspecting a PR

1. Fetch PR metadata with REST (`gh pr view` uses GraphQL and can hang):

   ```sh
   gh api repos/OWNER/REPO/pulls/N --jq '{number, state, title, body, base: .base.ref, base_sha: .base.sha, head: .head.ref, head_sha: .head.sha, user: .user.login}'
   ```

   Check existing reviews and comments when relevant:

   ```sh
   gh api repos/OWNER/REPO/pulls/N/reviews
   gh api repos/OWNER/REPO/pulls/N/comments
   ```

2. Inspect the diff without switching branches or disturbing untracked files:
   - If `<head_sha>` is already present locally (`git cat-file -e <head_sha>`), run everything locally against commits:
     - `git diff -U3 <base_sha>..<head_sha>`
     - `git show <head_sha>:<path>`
     - `git grep -nE '<pattern>' <head_sha> -- <paths>` (works directly on any commit without checking it out; use `rg` for the working tree)
   - Otherwise, fetch the PR head ref first (`git ls-remote origin refs/pull/N/head` or `git fetch origin refs/pull/N/head`) and inspect `FETCH_HEAD`.

3. Do not trigger a full compiler bootstrap (`rattle/build/rattle`) during review unless explicitly asked; it takes hours. Recommend targeted checks instead (e.g. `cargo test -p antt --test ...`, `bazel build //tests/...`, or `theorem_test` targets like `//compiler/proving/goals:goals_test`).

## Repo-specific checklist

### Rattle compiler crates (`rattle/compiler/`)

- **Verified `.rt` crates**: compiler crates carry `specs/Allows.antt`, `proofs/`, and `theorem_test` targets (e.g. `//compiler/proving/goals:goals_test`). Check that changes respect declared allowances (e.g. no panics under `allocations`) and avoid iterator chains where `.len()` or plain loops suffice.
- **`plan.in_specs` prefixes**: public functions from `specs/Lib.antt` are stored with `"specs."` (from `owed::list_functions`) and ghost impl members with `"impls."` (from `owed::list_members`). Unprefixed entries in `in_specs` are only Rust scalar constants/statics, type `*_first_value*`/`*_integers`, and `*-id` statics.
- **Diagnostic interceptors**: when changing generated terms or missing-item paths, check `explain_missing`, `remove_missing`, and `remove_unsettled` in `rattle/compiler/proving/prover/src/theorem/` so helpful messages aren't replaced by raw AnTT `TypeMismatch` errors or references to non-existent user definitions.
- **Models and generics**: `on_models` passes `RefValue T` / `MutValue T` for `&T` / `&mut T` (not bare `T`) and applies explicit generic arguments from `terms.instantiate(...)`. Check that any inferred term handles reference/generic signatures or declines them cleanly.

### AnTT Rust crates (`antt/crates/`)

- **Downstream refusal rendering**: changes to tactic refusal/showing logic (`antt/crates/antt-tactics/src/grind/shown.rs`, `told.rs`) often interact with hardcoded limits and consumers in `antt/crates/antt-elab/src/elab/shows/told/tactics/` (e.g. `grind_cc.rs` clipping/row limits, `search.rs` `@parts` handling). Trace values end-to-end across both crates.
- **Combined caps and thresholds**: verify that prepended/merged lists (like `front` + `all` in `values_shown`) obey the intended total cap, and that lowered node limits (like `long()`) don't conflict with sibling constants (like `CALL`) or silently drop metadata (like `@parts`).
- **Environment-variable toggles**: reject empty strings (`!v.is_empty() && v != "0"` rather than just `v != "0"`), note if `OnceLock` hinders in-process testing, and check `rattle/bazel/proofs.bzl` (`env = MALLOC_TUNING` means prover actions only see new env vars on direct `antt`/`.dev` runs unless forwarded).
- **Tests**: verify targeted tests cover both default and new modes (`cargo test -p antt --test ...`).

### AnTT libraries, specs, rulesets, and `tests/`

- **Shared rulesets**: widening a base ruleset (`native.List.elements`, `Auto.antt`'s `auto`) can regress `grind` search in unrelated crates. Check whether any crate had to fork/pin the old ruleset; prefer separate opt-in rulesets (matching `Auto.antt`'s `with_*` convention).
- **Docs and consistency**: keep ruleset doc comments accurate when membership changes, and check parameter order against sibling lemmas (e.g. `get_or-take`/`get_or-drop` vs `get_elem?` variants).
- **Contracts and soundness**: flag weakened contracts, added `requires`, `proved = False`, `unproved`, or undocumented `axioms`.
- **Skill/doc accuracy**: verify that references in `skills/` use exact module paths and names (hyphens vs underscores).

## Posting inline comments

1. Check the authenticated user against the PR author:

   ```sh
   gh api user --jq .login
   ```

   GitHub rejects `REQUEST_CHANGES` on your own PR. When the authenticated user matches the PR author, use `"event": "COMMENT"` and note that in the review body if changes are recommended.

2. Verify every inline comment's `line` sits inside a `git diff` hunk on `"side": "RIGHT"`.

3. Write the review payload (`commit_id`, `event`, `body`, `comments`) to a scratch JSON file and submit it as a single review:

   ```sh
   gh api repos/OWNER/REPO/pulls/N/reviews --method POST --input /path/to/review.json --jq '{id, state, html_url}'
   ```

4. Confirm the created comments with:

   ```sh
   gh api repos/OWNER/REPO/pulls/N/reviews/<ID>/comments --jq 'map({path, line})'
   ```
