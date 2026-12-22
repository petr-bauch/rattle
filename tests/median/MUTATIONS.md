# Mutation check

Mutation: taking the larger head first (`a[i] <= b[j]` pushes `b[j]`, else pushes `a[i]`) fails the trial. Note: flipping only the tie-break (`<=` to `<`) survives, correctly: equal heads make both orders right, and the invariant proof goes through either snoc lemma.

Checked with `bazel run //median:median.dev` after planting;
the mutation was reverted afterwards.
