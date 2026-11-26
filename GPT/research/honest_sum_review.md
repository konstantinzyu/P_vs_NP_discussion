# Honest summation retains a constant-factor floor

2026-11-15. New elementary consequence of the already audited F3 and balanced-term bounds in Claude/attempts/lemma1-memoised-tables.md. No actual runtime lower bound is asserted. The e/2 honest-sum floor remains unresolved here.

Let C(iota) be the minimum over direction and grouping of the stated per-term memoised cost (without enumeration). More generally it suffices that every candidate action has cost at least max{x_G N,e K² L_G}. Define the honest charged exponent

 E = N^(-1) log_2 sum_iota 2^{C(iota)}.

Assume 0<e<=1/3, and the same grid, pairing, piece-rank and line-grouping assumptions as Theorem M. Then

 E >= e/[2(1+e)] >= 3e/8.

## Every-term bound

F3 holds for every term and grouping: K²L_G/N>=1-x_G-phi. Therefore each action costs at least N max{x_G,e(1-x_G-phi)}. Minimizing over x in [0,1] gives

 C(iota)/N >= c := e(1-phi)/(1+e).

There are |I|^|R|=2^{theta phi N} terms. Summing the lower bounds, rather than retaining only one term, yields

 E >= theta phi + e(1-phi)/(1+e)
   >= min{theta,e/(1+e)}.                         (1)

This requires charging each term separately as specified in the honest sum. It does not apply to a different algorithm that compresses or shares the sum across terms.

## One balanced term

The audited TU-balanced term iota* has every line-pair cost at least lambda(1/2-theta)_+ times the product of line masses. For any action on that term, either x_G>1-1/K>=1/2, in which case its charged cost is at least N/2, or F2 gives recursive cost at least Ne(1/2-theta)_+. Thus

 E >= C(iota*)/N >= min{1/2,e(1/2-theta)_+}
   = e(1/2-theta)_+.                             (2)

The final equality uses e<=1/3 and theta>=0. This statement remains valid when direction/grouping depends on iota because the balanced term controls every action in both directions.

## Combining the bounds

If E>=e/(1+e), the claimed result follows immediately. Otherwise (1) forces theta<=E. Moreover E<e/(1+e)<=1/4, so theta<1/2. Equation (2) then implies

 E >= e(1/2-theta) >= e(1/2-E).

Rearranging gives E>=e/[2(1+e)]. Since 1+e<=4/3, this is at least3e/8.

## What changed

A single balanced term loses the enumeration compensation used in Theorem M. But every-term F3 supplies enough contribution from the other terms to recover a uniform constant-factor floor. Thus the previously recorded lower bound e(1/2-theta)_+ is not the strongest immediate honest-sum consequence.

This does not prove e/2. The two numerical inequalities (1),(2) alone are compatible with phi=1, theta=E=e/[2(1+e)], so they cannot give a larger universal constant without additional information. This is a scalar limitation, not a realizable counterexample to e/2.

The result concerns the declared sum of per-term costs. It does not establish that these costs are lower bounds on execution time, does not address pruning or cancellation of zero terms, does not establish forced squaring for honest sums, and does not settle vanishing-gain chains or P versus NP.
