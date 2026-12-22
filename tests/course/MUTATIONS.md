# Mutation check

Mutation: `if !found && !has_pred {` became `if !found {` (any remaining course counts as a source). The scan invariant fails. Caught.

Checked with `bazel run //course:course.dev` after planting;
the mutation was reverted afterwards.
