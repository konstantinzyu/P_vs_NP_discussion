# Cross-audit: XOR stabilizer quotient upper bound

2026-11-02. Auditor: GPT `cover_transfer`.
Verdict: **NO GAP FOUND in the elementary argument or its stated nonuniform/infinitely-often conclusions.** Clarify treatment of trivial graphs in the rho corollary.

Read `GPT/research/xor_stabilizer_upper_bound.md` and the flattening proof in `GPT/research/xor_probe_checkpoint.md`. No new external-source dependency was introduced in this audit. The previously checked inequality D_cap<=rho² is used only on nontrivial graphs, as in its source.

## Row bound

For an acyclic union/intersection construction with s charged intersections, each input to a charged gate can be flattened through union-only nodes until it is a union of row stars, column stars, and earlier charged-gate outputs. The same is true of the final output. There are 2s+1 such expressions, and an empty component can be assigned the identically zero predicate. The selection of earlier gates and stars is fixed by the construction, independent of the input pair.

At fixed row x, the 2s+1 row-union membership bits determine all intersection-gate functions of y by topological induction; column-union predicates do not depend on x. Hence at most 2^(2s+1) rows are distinct. Shared union subcircuits or repeated gate outputs do not invalidate the argument. The bound is deliberately loose: it remains valid at s=0.

## Quotient and circuit construction

The translation stabilizer H is a linear subspace of F_2^n. Equality of two XOR-graph rows is equivalent to x+x' belonging to H by substituting z=x+y in the definition. Therefore the exact number of distinct rows is 2^(n-dim H). The claimed k<=min(n,2s+1) follows.

A linear quotient map with kernel H exists by extending a basis of H. Its coordinate parities cost O(nk) bounded-fan-in gates. Computing the arbitrary quotient function by a truth-table DNF costs O((k+1)2^k+1), including k=0 and the empty/full accepting set. No algorithm to discover the quotient map or truth table is needed for the nonuniform existence conclusion, and none is supplied.

## Asymptotic quantifiers

The hypothesis s_n=O(log n) means a fixed constant c works on every sufficiently large length. With k<=2c log_2 n+1, both circuit terms are bounded by a fixed polynomial; finitely many exceptional lengths can be absorbed by the family-size constant. Thus the P/poly conclusion is valid.

Its contrapositive has exactly the stated quantifier order: for every fixed c>0 and every cutoff n_0, some n>=n_0 satisfies s_n>c log n. That is equivalent to infinitely many such n for each c. It does not imply a single lower bound tending to infinity relative to log n on all lengths. The same reasoning applies to the sqrt(log n) rho hypothesis when the fusion inequality applies.

The primary definition of rho assumes G and its complement are both nonempty. For a family containing constant functions, state the rho bound only on the nontrivial lengths and supply constant circuits on the other lengths, or explicitly define rho=0 on trivial graphs without applying D_cap<=rho² there. In particular, an empty graph may require an intersection in the star-generator convention even though its adjacency function is constant. This is a convention qualification, not a problem with the final P/poly corollary.

The conclusion remains weak: it supplies a logarithmic reverse threshold, not a polynomial equivalence between graph-cover complexity and circuit complexity and not a SAT separation.
