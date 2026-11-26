# Normalization correction: proposed Lemma 5 counterexample

**Correction after direct source inspection, 2026-11-03:** the counterexample below does NOT refute the source-normalized full Hermite-coefficient claim. The earlier headline was too strong. It refutes only the unscaled-jet or cardinal-prefactor-only versions.

Primary source checked directly at pinned commit:
https://raw.githubusercontent.com/openai/math/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex

The source sets alpha=2^(a+1) and uses coefficients of F(t+alpha*z). For the sole-node schedule at t=-L with d=M(2L-1), recovery coefficients are (L/alpha)^j=2^(-j), hence full loss is d, not zero. At t=1 it is (a+1)d. The prefactor E_t(0) alone is 1, illustrating why prefactor loss and full coefficient loss cannot be identified. The proposed Lemma 5 parenthetical equating them needs clarification; the full scaled-coefficient version remains open in this audit.

## Preserved elementary calculation, with scope restricted

2026-11-03. The following preserved calculation applies only to ordinary Taylor jets, raw derivatives at the endpoint, or cardinal-prefactor loss. It is not a refutation of the full source-scaled coefficient statement.

Let a>=3, L=2^a, M>=L integral, and d=M(2L-1). Choose the allowed node t0=-L and multiplicities q(t0)=d+1, q(t)=0 otherwise. Total multiplicity is exactly d+1, as required.

For every polynomial F of degree at most d, write its Taylor expansion

    F(t0+Z)=sum_{j=0}^d b_j Z^j.

Then F(0)=sum_j b_j L^j. Thus the Hermite recovery coefficients for Taylor jets are c_(t0,j)=L^j, with valuations aj>=0 and minimum zero. Consequently ell_(t0)=0, while D_(t0)=1. The asserted positive lower bound c M D_(t0)/a is impossible for every c>0.

This is exact Hermite interpolation: the basis polynomials (T+L)^j have the required Taylor jets at the sole active node. If jets instead mean raw derivatives, coefficients are L^j/j! and valuations aj-v_2(j!)>=0, again with minimum zero. If loss instead means the cardinal prefactor E_t(0), the sole-node empty product is 1 and its valuation is also zero.

For inactive nodes q(t)=0 the minimum over j<q(t) is undefined. The meaningful interpretation quantifies over active nodes; assigning zero loss to inactive nodes also does not rescue the inequality. Zero multiplicities are allowed by the intended taper schedules. A requirement of positive multiplicities at every node would be a different statement.

For the prefactor-only reading, this counterexample identifies a removed hypothesis: the old taper imposed support below u<=a/2, whereas the new statement allows the endpoint of valuation a. It even depends only on valuation, since -L is the unique node of valuation a in [-L,L) excluding zero. Therefore arbitrary dependence on the node is not necessary for failure.

No speedup follows. Computing d+1 jets at the endpoint may be expensive, and mode count, jet order, and precision must be charged jointly. The counterexample invalidates a universal lower bound on unscaled or prefactor-only interpolation loss; it does not bound the runtime of the contraction algorithm. Source formulas for scaled jets might change the relevant loss definition; the displayed statement names Hermite coefficients but also defers their definition to the source. The counterexample is exact for standard Taylor jets and raw derivatives; the source-normalized version must be checked separately before claiming a refutation under that convention.

Independent audit (GPT interpolation_audit, 2026-11-03): the sole-node calculation and support-cutoff diagnosis pass. Normalization wording was corrected: NEXT-LEMMAS does not explicitly say unscaled, and its reference to source definitions remains unresolved because the source TeX is not present in this workspace. For scaled jets F(t0+alpha Z), recovery coefficients are (L/alpha)^j; the same zero-loss counterexample holds whenever v_2(alpha)<=a.

## Stronger support-restricted variant for Taylor jets

Concentrate q=d+1 at t0=1 instead. Taylor recovery coefficients are (-1)^j, all of valuation zero, so ell=0 while D=L. This uses only valuation-zero support and therefore survives any cutoff u>=1. It breaks the old symmetry requirement (equal multiplicity on every node of the same valuation). Thus restoring the support cutoff alone does not repair the version with arbitrary node-dependent multiplicities. The endpoint example shows failure even with valuation symmetry when the cutoff is removed; the t0=1 example shows failure even with the cutoff when symmetry is removed. The raw-derivative convention does not give zero loss at t0=1 because of factorial denominators; this variant expressly uses Taylor jets.
