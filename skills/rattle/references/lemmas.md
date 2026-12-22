# Lemmas to import

A clause's lists and numbers are those of `native.List` and `Prim.Native.Nat`. `some` and `none` below are the prelude's `Some` and `None`.

## `native.List`

```antt
abbrev length : List A → ℕ
abbrev get_or : List A → ℕ → A → A
abbrev get_elem? : List A → ℕ → Option A
abbrev take : ℕ → List A → List A
abbrev drop : ℕ → List A → List A
abbrev set : List A → ℕ → A → List A
unfoldable replicate : ℕ → A → List A
length-eq-zero_iff : (l : List A) → (length l ≡ 0) ↔ (l ≡ [])
length-append : (s t : List A) → length (s ++ t) ≡ length s + length t
length-take : (i : ℕ) (l : List A) → length (take i l) ≡ min i (length l)
length-take_of_le : (i : ℕ) (l : List A) → i ≤ length l → length (take i l) ≡ i
length-drop : (i : ℕ) (l : List A) → length (drop i l) ≡ length l - i
length-set : (l : List A) (i : ℕ) (a : A) → length (set l i a) ≡ length l
length-replicate : (n : ℕ) (a : A) → length (replicate n a) ≡ n
length-reverse : (l : List A) → length (reverse l) ≡ length l
take-nil : (n : ℕ) → Path (List A) (take n []) []
drop-nil : (n : ℕ) → Path (List A) (drop n []) []
take-append-drop : (i : ℕ) (l : List A) → take i l ++ drop i l ≡ l
take_of_length-le : (l : List A) {i : ℕ} → length l ≤ i → take i l ≡ l
drop_of_length-le : (l : List A) {i : ℕ} → length l ≤ i → drop i l ≡ []
take-length : (l : List A) → take (length l) l ≡ l
drop-length : (l : List A) → drop (length l) l ≡ []
take-take : (m n : ℕ) (l : List A) → take m (take n l) ≡ take (min m n) l
drop-drop : (m n : ℕ) (l : List A) → drop m (drop n l) ≡ drop (n + m) l
take-add : (n m : ℕ) (l : List A) → take (n + m) l ≡ take n l ++ take m (drop n l)
drop-take : (m n : ℕ) (l : List A) → drop m (take n l) ≡ take (n - m) (drop m l)
take-append : (n : ℕ) (s t : List A) → take n (s ++ t) ≡ take n s ++ take (n - length s) t
drop-append : (n : ℕ) (s t : List A) → drop n (s ++ t) ≡ drop n s ++ drop (n - length s) t
take-append_of_le : (n : ℕ) (s t : List A) → n ≤ length s → take n (s ++ t) ≡ take n s
drop-append_of_le : (n : ℕ) (s t : List A) → n ≤ length s → drop n (s ++ t) ≡ drop n s ++ t
take_left : (s t : List A) → take (length s) (s ++ t) ≡ s
drop_left : (s t : List A) → drop (length s) (s ++ t) ≡ t
take-suc : (l : List A) (j : ℕ) (d : A) → j < length l → take (suc j) l ≡ take j l ++ [ get_or l j d ]
drop-eq-get_or-cons : (l : List A) (j : ℕ) (d : A) → j < length l → drop j l ≡ get_or l j d ∷ drop (suc j) l
get_or-eq_default : (l : List A) (d : A) {n : ℕ} → length l ≤ n → get_or l n d ≡ d
get_or_irrel : (l : List A) (d e : A) {n : ℕ} → n < length l → get_or l n d ≡ get_or l n e
get_elem?-eq-get_or : (l : List A) (d : A) {n : ℕ} → n < length l → get_elem? l n ≡ some (get_or l n d)
get_elem?-eq-none : (l : List A) {n : ℕ} → length l ≤ n → get_elem? l n ≡ none
get_or-append : (s t : List A) (d : A) (n : ℕ) → n < length s → get_or (s ++ t) n d ≡ get_or s n d
get_or-append_right : (s t : List A) (d : A) (n : ℕ) → length s ≤ n → get_or (s ++ t) n d ≡ get_or t (n - length s) d
get_or-take : (n : ℕ) (l : List A) (i : ℕ) (d : A) → i < n → get_or (take n l) i d ≡ get_or l i d
get_or-drop : (n : ℕ) (l : List A) (i : ℕ) (d : A) → get_or (drop n l) i d ≡ get_or l (n + i) d
get_or-replicate : (a d : A) {i : ℕ} (n : ℕ) → i < n → get_or (replicate n a) i d ≡ a
get_or-reverse : (l : List A) (i : ℕ) (d : A) → i < length l → get_or (reverse l) i d ≡ get_or l (length l - 1 - i) d
get_or-mem : (l : List A) (d : A) {n : ℕ} → n < length l → Mem (get_or l n d) l
mem_of_mem-take : {a : A} (n : ℕ) (l : List A) → Mem a (take n l) → Mem a l
mem_of_mem-drop : {a : A} (n : ℕ) (l : List A) → Mem a (drop n l) → Mem a l
ext_get_or : (d : A) (s t : List A) → length s ≡ length t → ((i : ℕ) → i < length s → get_or s i d ≡ get_or t i d) → s ≡ t
get_or-set_same : (l : List A) (i : ℕ) (a d : A) → i < length l → get_or (set l i a) i d ≡ a
get_or-set-ne : (l : List A) (i j : ℕ) (a d : A) → i ≢ j → get_or (set l i a) j d ≡ get_or l j d
set-get_or : (l : List A) (i : ℕ) (d : A) → set l i (get_or l i d) ≡ l
set-set : (l : List A) (i : ℕ) (a b : A) → set (set l i a) i b ≡ set l i b
set_comm : (l : List A) (i j : ℕ) (a b : A) → i ≢ j → set (set l i a) j b ≡ set (set l j b) i a
set_of_length-le : (l : List A) (i : ℕ) (a : A) → length l ≤ i → set l i a ≡ l
set-eq-take-append-cons-drop : (l : List A) (i : ℕ) (a : A) → i < length l → set l i a ≡ take i l ++ a ∷ drop (suc i) l
take-set : (n : ℕ) (l : List A) (i : ℕ) (a : A) → take n (set l i a) ≡ set (take n l) i a
take-set_of_le : (n : ℕ) (l : List A) (i : ℕ) (a : A) → n ≤ i → take n (set l i a) ≡ take n l
drop-set_of_lt : (n : ℕ) (l : List A) (i : ℕ) (a : A) → i < n → drop n (set l i a) ≡ drop n l
drop-set-add : (n : ℕ) (l : List A) (i : ℕ) (a : A) → drop n (set l (n + i) a) ≡ set (drop n l) i a
replicate-append-replicate : (n m : ℕ) (a : A) → replicate n a ++ replicate m a ≡ replicate (n + m) a
take-replicate : (m n : ℕ) (a : A) → take m (replicate n a) ≡ replicate (min m n) a
drop-replicate : (m n : ℕ) (a : A) → drop m (replicate n a) ≡ replicate (n - m) a
length-map : (l : List A) (f : A → B) → length (map f l) ≡ length l
get_or-map : (l : List A) (d : A) (n : ℕ) (f : A → B) → get_or (map f l) n (f d) ≡ f (get_or l n d)
get_or-map_of_lt : (l : List A) (d : A) (e : B) (n : ℕ) (f : A → B) → n < length l → get_or (map f l) n e ≡ f (get_or l n d)
map-take : (f : A → B) (n : ℕ) (l : List A) → map f (take n l) ≡ take n (map f l)
map-drop : (f : A → B) (n : ℕ) (l : List A) → map f (drop n l) ≡ drop n (map f l)
map-set : (f : A → B) (l : List A) (i : ℕ) (a : A) → map f (set l i a) ≡ set (map f l) i (f a)
get_or-map_same {ℓ} : {A : Type ℓ} (l : List A) (d : A) (n : ℕ) (f : A → A) → n < length l → get_or (map f l) n d ≡ f (get_or l n d)
length-zip_with {ℓ κ μ} : {A : Type ℓ} {B : Type κ} {C : Type μ} (f : A → B → C) (s : List A) (t : List B) → length (zip_with f s t) ≡ min (length s) (length t)
```

## `Rattle.core.specs.Lemmas.Unsafe.Elements`

These are stated with `get_elem?`, as an index's fact is, so they suit loops over indices. Safe code may use them.

```antt
same_or_not : (k i : ℕ) → (k ≡ i) ⊎ (k ≢ i)
at_bound : (list : List A) (i : ℕ) {x : A} → get_elem? list i ≡ some x → i < length list
has_some : (list : List A) (i : ℕ) → i < length list → (x : A) × (get_elem? list i ≡ some x)
same_elements : (one other : List A) → ((i : ℕ) → get_elem? one i ≡ get_elem? other i) → one ≡ other
drop_at : (list : List A) (i : ℕ) {x : A} → get_elem? list i ≡ some x → drop i list ≡ x ∷ drop (suc i) list
at_set_same : (list : List A) (i : ℕ) (v : A) → i < length list → get_elem? (set list i v) i ≡ some v
at_set_other : (list : List A) (i k : ℕ) (v : A) → k ≢ i → get_elem? (set list i v) k ≡ get_elem? list k
at_set : (list : List A) (i k : ℕ) (v : A) {x : A} → get_elem? (set list i v) k ≡ some x → ((k ≡ i) × (x ≡ v)) ⊎ ((k ≢ i) × (get_elem? list k ≡ some x))
at_take : (list : List A) (n i : ℕ) → i < n → get_elem? (take n list) i ≡ get_elem? list i
at_drop : (list : List A) (n : ℕ) → get_elem? (drop n list) 0 ≡ get_elem? list n
at_front : (front back : List A) (i : ℕ) → i < length front → get_elem? (front ++ back) i ≡ get_elem? front i
at_back : (front back : List A) (i j : ℕ) → i ≡ length front + j → get_elem? (front ++ back) i ≡ get_elem? back j
at_end : (front : List A) (x : A) → get_elem? (front ++ [ x ]) (length front) ≡ some x
at_reverse : (list : List A) (i j : ℕ) → i + j + 1 ≡ length list → get_elem? (reverse list) i ≡ get_elem? list j
with_last : (list : List A) (n : ℕ) {x : A} → length list ≤ suc n → get_elem? list n ≡ some x → list ≡ take n list ++ [ x ]
set_permutes : (list : List A) (i : ℕ) (v : A) {x : A} → get_elem? list i ≡ some x → Perm (x ∷ set list i v) (v ∷ list)
swap_permutes : (list : List A) (i j : ℕ) {x y : A} → get_elem? list i ≡ some x → get_elem? list j ≡ some y → Perm (set (set list i y) j x) list
take_at : (list : List A) (i : ℕ) {x : A} → get_elem? list i ≡ some x → take (suc i) list ≡ take i list ++ [ x ]
take_written : (list : List A) (i : ℕ) (x : A) → i < length list → take (suc i) (set list i x) ≡ take i list ++ [ x ]
take_next : (list : List A) (i : ℕ) {x : A} → get_elem? list i ≡ some x → take (i + 1) list ≡ take i list ++ [ x ]
written_next : (list : List A) (i : ℕ) (x : A) → i < length list → take (i + 1) (set list i x) ≡ take i list ++ [ x ]
drop_next : (list : List A) (i : ℕ) {x : A} → get_elem? list i ≡ some x → drop i list ≡ x ∷ drop (i + 1) list
is_nil : (list : List A) → length list ≡ 0 → list ≡ []
```

## `Rattle.core.specs.Lemmas.Lists`

```antt
map_same : (f : A → A) (xs : List A) → ((x : A) → f x ≡ x) → map f xs ≡ xs
all-append : (front back : List A) (test : A → Bool) → all (front ++ back) test ≡ (all front test && all back test)
at_replicate : (count i : ℕ) (x : A) → i < count → get_elem? (replicate count x) i ≡ some x
before_pushed : (list more : List A) (count : ℕ) → count ≡ length list → take count (list ++ more) ≡ list
at_pushed : (list : List A) (x : A) (i : ℕ) → i ≡ length list → get_elem? (list ++ [ x ]) i ≡ some x
```

## `std.List`

```antt
append-nil : (l : List A) → l ++ [] ≡ l
append_assoc : (l₁ l₂ l₃ : List A) → l₁ ++ l₂ ++ l₃ ≡ l₁ ++ (l₂ ++ l₃)
reverse-cons : (x : A) (l : List A) → reverse (x ∷ l) ≡ reverse l ++ [ x ]
reverse-append : (s t : List A) → reverse (s ++ t) ≡ reverse t ++ reverse s
reverse-reverse : (l : List A) → reverse (reverse l) ≡ l
map-map : (g : B → C) (f : A → B) (l : List A) → map g (map f l) ≡ map (λ x. g (f x)) l
```

For `Perm.refl`, `Perm.symm`, `Perm.trans`, `Perm.cons`, `Perm.swap` and `Perm.append`, add the line `use std.List.Perm`. This module's own `length`, `take`, `drop`, `get_or` and `get_elem?` count in unary and don't fit a clause.

## Numbers and bits

`omega` proves linear facts, also with `/` and `%` by a numeral, so few need a lemma. The rest are in `antt/lib/native/src`: `Nat.antt`, `DivMod.antt` and `Bits.antt`. To show that two words are equal, or what one bit of a word is, use `test_bit`:

```antt
eq_of_test_bit-eq_of_lt : (w a b : ℕ) → a < 2 ^ w → b < 2 ^ w → ((i : ℕ) → i < w → test_bit a i ≡ test_bit b i) → a ≡ b
test_bit-bit_and : (a b i : ℕ) → test_bit (bit_and a b) i ≡ (test_bit a i && test_bit b i)
test_bit-div-two-pow : (k n i : ℕ) → test_bit (n / 2 ^ k) i ≡ test_bit n (k + i)
```

What `count_ones`, `rotate_left` and their kin mean is in `rattle/library/core/specs/Numbers/Bits.antt`.

## Floats

A clause sees an `f64` as a `Float` of `RattleIeee.Float`, compares by `le x y ≡ true` from `RattleIeee.Compare`, and computes by `add binary64 x y`, with `add` from `RattleIeee.Arithmetic`. `RattleFloats.Ieee` gathers these names for one import. The default tactic knows no float laws, and `grind` runs out of steps if it unfolds an operation. Cite lemmas instead. Each file has a line on what it holds, under its license.

| For | Folder | Start with |
|---|---|---|
| No NaN, order and bounds | `rattle/logic/sep/src/Proofs/Ieee`, as `RattleSep.Proofs.Ieee` | `Nan`, `Order`, `Chain`, `Exact` |
| Values as reals, and rounding errors | `rattle/logic/floats/src/Proofs`, as `RattleFloats.Proofs` | `FloatOps`, `Rounding`, `Bounds` |

To bound a result, work with the rational `val x` of `RattleFloats.Value`. `add_val` and `div_val` (`FloatOps`) say that a result is finite and is `fl` of the exact value, given `in_range` (`ErrorFree`). `fl_mono`, `fl_nonneg` (`Rounding`) and `fl-nat` (`RoundRat`) bound `fl`, `of_int_exact` (`Whole`) reads a cast, and `le_iff` (`Compare`) goes back to `le`. `lin (p & q) (reify atom) unfold follows in tt`, from `RattleFloats.Solve.Rat`, proves linear facts on rationals from at least one fact.

## The library's own

The last section of `rattle/library/core/README.md` and of `rattle/library/std/README.md` lists each file of lemmas. A library's `proofs/` can't be imported, but they are good examples to copy from.

## From the `tests/` batch (fold maxima, sums, sorted lists, orders)

These live in `tests/shared/specs/Lib.antt` (`Rattle.lemmas.specs`) and were
proved for the rain-water, kth-largest, course-schedule and median crates.
Import them the same way (`from Rattle.lemmas.specs use …`).

| Lemma | Says |
|---|---|
| `mx`, `mx_append_singleton`, `mx_ge`, `mx_ge_start`, `mx_ge_get` | fold-max over a list: appending raises it to `max (mx m xs) p`; an entry is at most the fold from 0 |
| `sumf`, `sumf_mono` | `sumf f n` sums `f` over the first `n` indices; longer sums are larger |
| `all_ge`, `sortedb` | Bool tests: every entry `≥ a`; non-decreasing order |
| `all_ge_append`, `all_ge_true_mem`, `all_ge_of_forall`, `all_ge_take` | `all_ge` over appends, takes, and membership |
| `sortedb_append`, `sortedb_get_le`, `sortedb_take` | appends of sorted lists (with the cross condition), pairwise sortedness, prefixes |
| `ins`, `isort`, `ins_cons_le`, `ins_cons_gt`, `ins_perm`, `isort_perm`, `ins_sorted`, `isort_sorted`, `ins_comm_sorted`, `isort_append_singleton` | insertion sort as a spec function: a permutation, sorted, and sorting an append inserts at the end |
| `memberb`, `memberb_append_elim`, `memberb_append_intro_left`, `memberb_append_intro_right`, `memberb_of_get`, `get_of_memberb`, `memberb_singleton` | membership as a Bool test over lists of numbers, and its append/index forms |
| `nodupb`, `nodupb_append_singleton`, `nodupb_erasev` | duplicate-free Bool test and its two preservation steps |
| `erasev`, `erasev_of_not_mem`, `erasev_append_singleton`, `memberb_erasev_false`, `memberb_erasev_in`, `memberb_of_memberb_erasev`, `length_erasev_of_mem` | erasing every occurrence of an entry (Kahn's algorithm `remaining`) |
| `before`, `before_append_singleton`, `before_append`, `before_true_mem`, `before_false_of_not_mem`, `before_false_of_not_mem_u`, `before_self_false`, `before_antisymm` | "`u` stands before `v`" and its append/absent/antisymmetry forms |
| `first_in`, `first_in_of_mem`, `first_in_some` | the first entry of one list lying in another: present, and before every other common member |
| `take_suc_last` | `take (suc k) xs ≡ take k xs ++ [x]` from the entry at `k` (the `suc` form of `take_next`) |
| `bool_cases` | `(b ≡ true) ⊎ (b ≡ false)` |
| `mem_of_member`, `member_of_mem`, `member_perm` | Bool membership (`member eq`) bridges to propositional `Mem` when `eq` is sound/complete; hence `member` is unchanged by `Perm` |
| `memberb_of_perm`, `memberb_perm` | `memberb` over numbers transfers across `Perm` (both directions, and as a Bool equality) — via `Perm.mem_iff`, no hand induction |
| `le_of_get_take` | a bound at every entry of a list bounds every entry of a take of it (via the native `elements` ruleset) |

Two things worth remembering. First, `grind` instantiates a listed
`∀` fact at a goal term only once the terms are connected: under a
`take` it does not look into the taken list, so list
`get_elem?_take_of_lt`/`get_elem?_take_of_ge` from `native.List`
(the `elements` ruleset) or apply the fact by hand —
`le_of_get_take` in `tests/shared` is the pattern that works.
Second, fuelled operations in the crates
(`editdist`'s `distf`, `median`'s `mergef`) keep their fuel bound explicit
in every lemma — their snoc and commutation statements are false at fuel 0.
`std.WellFounded` has `measure` and `WellFounded.fix`, but a spec
function defined by `fix` still needs its equation lemma proved by
`Acc` induction (`fix_f` unfolds only on an `Acc.intro`), so fuel
remains the working pattern.

## Compiler and spec patterns from the improvement plan

Landed via a compiler rebuild (`rattle/bootstrap.sh build/rattle`,
~45 min) where noted; the record-invariant pattern needs no rebuild.

- **Infer a recursive function's size.** Implemented in
  `Plan::define_size` (`rattle/compiler/proving/goals/src/sizes.rt`):
  when `proofs/Invariants.antt` has no `NAME-size`, a one-argument
  recursive function whose crate's `specs/` names a `size` takes that
  `size` (over the argument's model) as its size. Existence is tested
  against `Plan.in_specs` (the `ItemId::root(krate).child("size")`
  entry `named_in_specs` builds from each crate's spec names); a
  wrong guess cannot be unsound, since the checker holds the result
  to `type_of_size`, and functions with any other arity keep the
  "needs a size" message from `explain_missing` in
  `rattle/compiler/proving/prover/src/theorem/sizes.rt`.
- **Named invariant components.** No compiler change is needed:
  declare the loop invariant as a record in `specs/` and return it
  from `proofs/Invariants.antt`; components are then projected by
  name (`known.sum.invariant.total_eq`, not `.1`). Rain's sum loop
  (`SumInv` in `tests/rain/specs/Lib.antt`) is the worked example —
  the derivation keeps the invariant whole, and `grind` constructs
  record goals. The older `×`-chain form keeps working alongside.
- **Concise refusals.** `ANTT_CONCISE_GOALS=1` (any value except `0`)
  lowers the showing limits in `grind`'s refusal rendering
  (`crates/antt-tactics/src/grind/shown.rs` in AnTT): fewer values
  handed over, terms clipped shorter. Unset keeps the full showing,
  so existing refusal texts are unchanged.
