# Can fixed samples replace input-dependent anti-checkers?

Status: proposed simplification refuted by counting; cross-audit requested.

This tests a possible simplification of an existing magnification route. It is not a proposed resolution of Part 2 and is not a claim made by Claude.

## Source and route

Oliveira, Pich, Santhanam, *Hardness Magnification Near State-of-the-Art Lower Bounds*, Theory of Computing 17(11), 2021: https://theoryofcomputing.org/articles/v017a011/v017a011.pdf.

Checked: the abstract, Section 4.1 and Lemma 4.1, and portions of Section 4.2. Full proof and dependencies have not been independently audited. Their MCSP route uses truth-table input length N = 2^n. Under NP contained in polynomial-size circuits, Lemma 4.1 constructs an input-dependent list of t = 2^(10 beta n) tests, in circuit size at most 2^(n+k beta n). For a function requiring more than 2^(beta n) gates, this list catches every circuit with at most 2^(beta n)/(10n) gates. Section 4.1 then uses small circuits for a consistency problem in NP. The resulting implication needs a general-circuit lower bound, with one positive epsilon working for every sufficiently small positive beta. Neither that lower bound nor an efficient anti-checker construction independent of the conditional premise has been established here.

## Hypothesis tested

Could one choose a single small set S of n-bit inputs, independent of the input truth table f, which catches every small circuit for every hard f? If true, this would remove the input-dependent sample-selection computation. The following argument refutes this simplification.

## Elementary counting argument

Use acyclic fan-in-two Boolean circuits, with any of the 16 two-input Boolean gate functions, constants 0 and 1 available, one designated output, and size equal to gate count. Let H be a nonnegative integer and put A = n + H + 2. The number of functions computable by circuits of size at most H is at most

    B(n,H) = (H+1) A (16 A^2)^H.

To see this, topologically order the h <= H gates. Each gate has at most 16 choices of operation and at most A^2 ordered pairs of predecessors. The output has at most A choices. For a fixed h the resulting upper bound is A(16 A^2)^h. Summing over h = 0,...,H gives the asserted upper bound. Counting descriptions rather than distinct functions only increases the count.

Let S be any subset of {0,1}^n. There are exactly 2^(2^n-|S|) Boolean functions that vanish on S, because their remaining truth-table entries are unconstrained. If

    2^n - |S| > log_2 B(n,H),

then some such function f cannot have a circuit of size at most H. Nevertheless the constant-zero circuit agrees with f everywhere on S. Thus S is not an anti-checker for f against even the constant functions, let alone against all circuits of a larger bounded size.

In particular, take fixed 0 < beta < 1/10, H = floor(2^(beta n)), and |S| <= floor(2^(10 beta n)). We have

    log_2 B(n,H)
      = log_2(H+1) + log_2 A + H(4+2 log_2 A)
      = O(n 2^(beta n)) = o(2^n),

and |S| = o(2^n). The strict inequality therefore holds for every sufficiently large n. Every fixed sample of the indicated size fails on some hard f.

## What this does and does not establish

The tested universal, input-independent sampling claim is false. This does not refute the cited lemma: its list depends on f, exactly the feature removed by the failed simplification. It also says nothing against randomized constructions whose success guarantee is for each fixed f rather than simultaneously for every f. Quantifier order matters:

    for every S, there exists a hard f defeating S

does not imply

    there exists a hard f defeating every S.

No explicit efficiently recognizable hard family has been constructed. The counting proof is not an NP lower bound. A next attempt must preserve dependence on f or specify a genuinely different construction, rather than treating the sample-selection step as dispensable.
