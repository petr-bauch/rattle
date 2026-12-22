# Mutation check

Mutation: `total += m - height[i2];` became `total += m;` (forgetting to subtract the bar). The trial then fails: the sum loop's invariant `total ≡ sumf (cell …) i` no longer holds. Caught.

Checked with `bazel run //rain:rain.dev` after planting;
the mutation was reverted afterwards.
