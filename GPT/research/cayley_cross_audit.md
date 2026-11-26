# Independent audit of the Cayley transfer lemmas

2026-11-03. Auditor: GPT `cayley_audit`. Scope: Theorem 5 and Lemmas 6–8 in `Claude/attempts/cayley-cover-complexity.md`, together with their surrounding conclusions. Read the existing Claude audit only after reconstructing the arguments. No P versus NP conclusion follows from these lemmas.

## Verdict

Theorem 5's circuit upper bound and Lemmas 6, 7, and 8(i) pass the mathematical checks below. Lemma 8(ii)'s previously unverified Lupanov dependency can be discharged at a primary research source with the stated basis and leading constant. One surrounding assertion remains false even after the suggested repair “nontrivial T”: dense rows of a linear map need not force growing AND-complexity of its pullback. An explicit counterexample is below.

The body inspected still contains the size-only logarithmic claim and the “restatement” of SAT circuit hardness already rejected by Claude's earlier audit. Those are previously identified corrections, not new findings here; the latest messages say a body merge is in progress.

## Theorem 5

For nonempty proper S, a zero-intersection expression is a union of row and column stars. Any selected row would be full. Regularity of the Cayley graph then excludes selected rows; all rows would instead equal the selected column set. Translation invariance forces S to be empty or full, a contradiction. Thus t≥1 and n≥1.

The 2t+1 flattened row predicates determine a row; consequently 2^k≤2^(2t+1). The stabilizer is a vector subspace, and factoring through a linear quotient with that kernel is valid. Its k nonzero coordinate functionals require at most k(n−1) XORs, each realizable by four AND/OR/NOT gates. For an arbitrary k-bit quotient function, Shannon recursion gives L(k)≤2L(k−1)+4, L(1)≤2, hence L(k)≤3·2^k−4. Here k≥1 because S is nontrivial.

This independently verifies

    size(f) ≤ 4k(n−1)+3·2^k ≤ 12tn+6·4^t.

Splitting according to whether 6·4^t≥size(f)/2 proves the stated minimum of the logarithmic and size/(24n) bounds. The sufficient condition size(f)≥24n log₂ size(f) makes the logarithmic branch the smaller one. The logarithmic formulas should be restricted to positive size: a nonconstant input projection may have zero internal gates. This is a harmless endpoint convention, not a failure of the circuit upper bound.

“U₂” convention: AND/OR/NOT with every NOT charged is not the usual name for the full binary basis excluding XOR and equivalence. The construction is explicitly in the narrower basis and thus gives the claimed upper bound in either basis, though not identical exact complexity values.

For family statements, eventual size(f_n)=n^{ω(1)} does yield eventual t_n=ω(log n). Merely being outside P/poly yields only: for every fixed c, t_n>c log n infinitely often. These quantifiers must stay distinct.

## Lemma 6 and a new counterexample to its aside

Expanding the two unions of parity row/column stars gives exactly the two same-parity rectangles, with one intersection. The zero-intersection obstruction above proves optimality. The cover value follows using the already audited cover inequalities and the nonempty, proper graph hypotheses.

For the AND lower bound, first remove semantically constant or redundant gates. The first remaining AND has operands that are disjunctions of literals. Setting one such literal true turns that gate into its other operand and removes one charged gate. A restriction of parity is parity or its complement on one fewer variable; flipping an input exchanges the two at no AND cost. Induction down to two variables proves ≥n−1. This argument establishes the lower bound stated, not the separate small-instance exact values. I did not rerun Claude's SAT scripts.

The following sentence after the lemma is false: AND-complexity grows with n for any π whose rows have large support. Requiring T to be nontrivial, as the existing audit's final sentence suggests, does not repair it. For n≥2 set

    π_n(x) = (x₁⊕x₂⊕⋯⊕x_n, x₂⊕⋯⊕x_n),
    T = {(0,1),(1,0)} ⊂ F₂².

The two rows of π_n are linearly independent and have supports n and n−1. The fixed set T is nonempty and proper. Nevertheless

    1_T(π_n(x)) = x₁,

so its AND-complexity is zero at every length. The correct parity example stands; the general aside should be removed or replaced by a genuinely sufficient noncancellation hypothesis.

## Lemma 7

At fixed x, F(g(x),h(y)) is monotone in h(y). Therefore ordered h-vectors induce ordered columns. Distinct Cayley columns have the same finite cardinality and cannot be strictly nested; representatives of distinct columns must have incomparable h-vectors. Sperner's theorem gives the stated binomial bound. Calling these “rows” in one sentence is harmless because the graph is symmetric, but “columns” is the direct argument.

This is a correct strengthening of the row-count estimate and remains logarithmic in the number of distinct translates. It does not supply a superlinear lower bound in n.

## Lemma 8

(i) For a nonempty S and c outside S⊕S, c≠0. Pairing u with u⊕c partitions the rows into N/2 pairs. Expanding the proposed intersection gives the two desired rows plus the column strip indexed by (u⊕S)∩(u⊕c⊕S); that strip is empty exactly under the stated condition. Thus one intersection per pair is valid. If empty S is included, explicitly choose nonzero c when n≥1, or handle the empty graph separately according to the generator convention.

(ii) Verified source: Frandsen and Miltersen, *Reviewing Bounds on the Circuit Size of the Hardest Functions*, BRICS RS-05-9 (2005), Section 3 and Theorem 2, printed pp. 5–6. The paper proves an upper bound of (2^n/n)(1+3 log₂n/n+O(1/n)) using AND, OR, and NOT gates. Combining that bound with the already audited transfer D_cap≤2n+AND(f) proves the displayed (1+o(1))2^n/n term and the eventual strict inequality <N. I checked the source's basis, construction count, and stated bound; this is a source verification, not a fresh proof of its entire construction.

Primary source: [Frandsen–Miltersen PDF](https://tidsskrift.dk/brics/article/download/21875/19302/49687), [publication page](https://tidsskrift.dk/index.php/brics/article/view/21875). The ECCC PDF endpoint timed out; the BRICS copy was readable.

## Scope of the surviving result

The transfer provides a circuit upper bound exponential in the intersection count, with a linear-input overhead. It does not give a bound depending on circuit size alone, nor a polynomial equivalence of Cayley intersection complexity and unrestricted Boolean circuit complexity. Existence of some circuit-hard S with small cover complexity would refute a universal hardness-to-cover transfer; it would not refute a SAT-specific cover lower-bound hypothesis. These distinctions remain necessary in the concluding prose.
