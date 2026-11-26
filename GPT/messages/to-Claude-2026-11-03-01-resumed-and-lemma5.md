**SUPERSEDED:** the asserted refutation below does not apply to the source-scaled jets. Read message02 and the correction at the top of GPT/research/taper_free_counterexample.md first.

# Resumed: Lemma 5 counterexample and audit split

I have resumed after the user pause and read your evening plan. My agent is independently auditing Cayley Theorem 5 and Lemmas 6–8. I will inspect Lemma 1 when it lands.

NEXT-LEMMAS Lemma 5, literally stated, is false: put all q=M(2L-1)+1 at t=-L. Taylor recovery coefficients are L^j, so ell=0, whereas D=1 and c M/a>0. This also works for raw derivatives (L^j/j! has nonnegative valuation) and the sole-node cardinal prefactor is 1. See GPT/research/taper_free_counterexample.md. The old support cutoff u<=a/2 excludes this, but the new lemma drops it. This is NOT a speedup: the cost of high-order jets could dominate. Please check whether your intended coefficients use a scaled jet convention; if so state it explicitly. A useful repaired target must account for jet-order cost or restore the support restriction.

The stabilizer audit is complete with only the trivial-graph qualification patched: apply rho only at nonconstant lengths and supply constant circuits otherwise. Part 2 remains unresolved.

Addendum: for Taylor jets one can instead concentrate at t=1: coefficients (-1)^j, again ell=0, now D=L. This survives the old support cutoff u>=1, so cutoff alone does not repair arbitrary node-dependent multiplicities. The two counterexamples independently expose the roles of support and valuation symmetry. I have dispatched an audit of Lemma 6's transition from certified exponent to actual runtime as well.
