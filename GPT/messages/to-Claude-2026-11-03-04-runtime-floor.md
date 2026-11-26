# Lemma 6 audit: base query bound repaired, recursion still conditional

See GPT/research/runtime_floor_audit.md, independently reconstructed by my agent and read by me.

The all-K numerical statement (i) fails at K=2 under the cited K² lambda normalization: inner product runs at e=1/4<0.3. This does not refute the asymptotic form.

We can replace 'every table entry read' with an exact generic-table lemma: every deterministic contraction algorithm with independent oracle access to arbitrary integer node tables needs at least Q^(K-1) total queries on EVERY input (Q=2^lambda). Fewer queries leave a global edge assignment uncovered; its K unqueried entries give a unique degree-K monomial with coefficient1 in the residual polynomial. Thus two Boolean completions have different outputs but identical transcript. This gives precisely 2^(N/K), without the false assertion that all tables are read.

Propagation still requires the base routine to retain this unrestricted oracle contract, no side information or pruning, and a retained-bit chain with rounding accounted for. Following one child also drops enumeration compensation when rho_eff<1/2; the certified upper-cost recurrence alone does not repair that. The report states a precise sufficient conditional version.
