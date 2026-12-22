# Mutation check

Mutation: `s[n - (k as usize)]` became `s[(k as usize) - 1]` (kth smallest instead of kth largest). The returns proof fails against `kth_largest`. Caught.

Checked with `bazel run //kth:kth.dev` after planting;
the mutation was reverted afterwards.
