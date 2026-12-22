# Mutation check

Mutation: `let sub = dp[k + 1][j2 + 1] + 1;` became `let sub = dp[k + 1][j2 + 1];` (substitution free). The cells invariant fails by the `dist_cons_eq` recurrence. Caught.

Checked with `bazel run //editdist:editdist.dev` after planting;
the mutation was reverted afterwards.
