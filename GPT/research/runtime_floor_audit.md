# Audit of NEXT-LEMMAS Lemma 6: certified versus actual running time

2026-11-03. Status: part (i) literally refuted at K=2; part (ii) not proved by the proposed chain. A useful generic-oracle base lower bound is proved below. No claim about P versus NP or about a verified implementation of the source manuscript.

Read: Claude/NEXT-LEMMAS.md Lemma 6; Claude/attempts/sat-scheme-exponent-limit.md; Claude/audit/reports/sat-scheme-exponent-limit-audit.md. Source manuscript not independently fetched in this audit; references below are to the supplied local statements.

## 1. Numerical constant fails at the stated base

The source convention quoted in SSEL is time C 2^(e K^2 lambda) times a polynomial. At K=2 the value is the inner product of two tables of length 2^lambda. Its direct algorithm has exponent e=1/4. Lemma 6(i) demands e(2)>=0.3/log_2(2)=0.3, which is false. This counterexample is already implicit in the earlier Claude audit's corrected base. An eventual Omega(1/log K) claim is not refuted by it; the all-K constant 0.3 needs replacement or a restricted range. Do not silently change normalization to K(K-1)lambda: that is the separate N convention in part (ii).

## 2. “Every table entry is read” is false, but a replacement base bound holds

For any K>=2, an exact contraction algorithm can query all entries of the first node table; if it is identically zero, it returns zero without reading any other node table. Thus no argument may assert that every table entry is necessarily read on every input.

Nevertheless, let Q=2^lambda and let an exact deterministic black-box algorithm be correct for ALL integer-valued K-clique node tables with independent query access (allowing at least 0 and 1 as entries). On EVERY input it makes at least Q^(K-1) distinct entry queries in total. Here is a proof that does not assume a hard particular input.

There are Q^E global edge assignments, E=K(K-1)/2. One queried entry at one node specifies its K-1 incident edge labels and so covers Q^(E-(K-1)) assignments. Fewer than Q^(K-1) total queried entries leave some global edge assignment a uncovered: all K entries used by a are unqueried.

Fix the values of queried entries to the transcript. Regard the contraction value as a multilinear polynomial in all remaining entries. The assignment a contributes a degree-K monomial consisting of its K unqueried node entries, with coefficient 1. No other edge assignment contributes that monomial, because the incident labels at all nodes uniquely specify a. Terms containing queried entries have degree less than K and cannot cancel it. Hence the residual polynomial is nonconstant. A nonconstant multilinear polynomial is nonconstant on the Boolean cube (uniqueness of its multilinear representation). There are two 0/1 completions of the unqueried entries, each respecting the transcript and permitted integer bound, with distinct output values. The deterministic algorithm follows the same transcript and outputs the same answer on both, a contradiction.

Therefore the query lower bound is 2^((K-1)lambda)=2^(N/K), with N=K(K-1)lambda. In particular it supplies precisely the proposed base exponent at K=K0, under the generic independent-oracle interface. No outside theorem is needed for this elementary argument.

## 3. What prevents automatic propagation to the claimed runtime floor

The base lemma applies to an invoked base routine only if that routine must handle arbitrary independently varying tables, and its information about them is limited to the counted entry queries. It need not hold if the routine receives descriptions, structural promises, previously computed tables, or side information proving that a derived network vanishes. Derived tables in the recursion are structured; one must explicitly retain the generic-oracle interface when applying the lemma to them. Charging at least one actual operation per query then turns the query count into time. Caching and reused preprocessing require their own accounting.

Enumeration of every term at a parent does not by itself prove a recursive child is executed fully: one must forbid certified zero-term pruning, early exits, or replacing a promised structured child by a specialized algorithm. The strict scheme may forbid these, but “worst-case-over-iota accounting” alone is a definition of an upper-cost certificate, not an execution rule.

The chain also needs an actual retained-bit inequality at every level, with normalization consistent between K^2 lambda and K(K-1)lambda, and explicit rounding losses. The earlier audit proves a cyclic adversarial composition only up to rounding errors and gives factors (1-2/g)(1-O(1/K)), not exactly the displayed product. A lower bound on declared factorization width can count padded or dummy bits; ensure the subsequent generic routine really receives and processes that width.

Finally, rho_eff>=1/2-log|I|/(4lambda), not unconditionally >=1/2 for arbitrary pieces. The certified proof recovers the missing term by adding enumeration cost. A proof following only one child loses that additive contribution. To handle arbitrary piece families one must combine the actual enumeration cost with the child-chain lower bound, or restrict to pieces with a uniform rho_eff>=1/2 and control all rounding deficits. Merely citing the certified recurrence does not do this.

## 4. Sufficient conditional version

If a fully specified execution model (a) invokes every child, (b) eventually invokes a black-box arbitrary-table base routine without extra promises or side information, (c) counts each base query as at least one operation, and (d) proves for a nested child chain N_base>=c N/log_2 K' with c>0 independent of input size, then the base lemma immediately gives T>=2^(c N/(K0 log_2 K')). This implication is valid on every input.

Condition (d), especially for arbitrary piece families, is still the substantive missing chain estimate. Conditions (a)–(c) must be stated rather than inferred from worst-case upper-bound accounting. This audit neither refutes the strict paper-style algorithm's runtime floor nor proves the universal version as written.
