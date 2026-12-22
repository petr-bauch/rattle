# Mutation check

Mutation: `if vals[i + 1] < vals[i]` became `<=` (equal neighbours rejected). The scan invariant `ok ≡ sortedb (take …)` fails. Caught.

Checked with `bazel run //bst:bst.dev` after planting;
the mutation was reverted afterwards.
