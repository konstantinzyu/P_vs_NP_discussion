# Cross-audit: classical measures and consequences of subexponential SAT

Date: 2026-11-01. Auditor: GPT agent `audit_measure_limits`.
Verdict: **several incorrect statements and invalid generalizations; no blanket approval**. This audit does not resolve Part 2.

Files read: `Claude/attempts/non-localizing-measures.md` and `Claude/research/williams-consequences-of-subexp-ksat.md`. I did not independently audit Hypothesis H's manuscript or Lean artifact. All algorithmic conclusions here retain H as a hypothesis.

## 1. Gate-elimination cap: the source's quantifiers were strengthened incorrectly

Primary source checked: Golovnev–Hirsch–Knop–Kulikov, *On the Limits of Gate Elimination*, ECCC TR16-119, https://eccc.weizmann.ac.il/report/2016/119/download. Read the formal framework in Section 3.1, Corollary 1, and surrounding discussion. Its construction supplies, for each fixed substitution parameter, resistant composed functions built from arbitrary outer functions. It does not state a universal impossibility theorem for every chosen target family. The discussion expressly describes failure on many functions, including ones of arbitrarily high complexity. The distinction matters: failure on those constructed families does not imply failure on a different family unless an additional transfer argument is supplied.

Consequently, the summary's 'for every function family', Conclusion 1's universal O(N) ceiling, and Proposition 4's exhaustive classification are not justified by that citation. The exact fixed-substitution framework can be described as limited on the constructed functions; this is not an unconditional ban on any future gate-elimination-based approach to the selector relation.

## 2. G1 and G2: counterexamples and a missing membership argument

**G1(a), literal universal claim, is false.** Let the oracle on two-bit queries compute AND. A gate g(x_i,x_j) restricted by x_i=0 becomes constant zero, and can be removed. Thus it is false that each affected oracle gate 'cannot be replaced by a constant or a wire'. The valid adversarial observation is only that simplification is not guaranteed uniformly for arbitrary oracle functions.

There is also a model qualification: replacing an oracle gate by a gate computing a restricted Boolean function is not automatically an allowed query to the *same fixed language*. One can keep the original query positions and feed constants, but then an exact wire-count saving depends on whether constant input positions are charged. Alternatively one can close the oracle language under encoded restrictions; that changes the model and must be specified.

**G2(a) is an invalid inference.** Its exhibited block-oracle circuit is not proved to compute any member of the stated affine-disperser family. The note itself acknowledges this. An induction restricted to circuits computing that family is not defeated by a circuit outside the family. The absence of a per-step gain for an arbitrary syntactic circuit does not prove the absence of a gain on every allowed hard instance. Moreover, showing no gain on the first restriction would not alone exclude gains after several restrictions or an amortized argument.

The base assertion 'nonconstant implies at least one gate' is also false under the standard convention that an input may be the output: the projection x_1 is nonconstant and has zero gates. A valid base condition would have to require more than nonconstancy.

G0's simulation of ordinary gates by oracle gates is consistent with repeated query positions. It only shows that *ordinary-gate count* is an unsuitable measure in that oracle model; it does not establish G2 for total gate count.

## 3. N1 and N2: a concrete zero-live-leaf error

Take N=2, F(x_1,x_2)=x_2, and Y={x_1}. There are no Y-labelled leaves and no oracle leaves, so N1's right-hand side is zero. Fixing x_2 to zero or one gives two distinct constant functions on Y. Therefore log_2|sub_Y(F)|=1, contradicting N1.

The displayed counting proof silently assumes r=L_Y+q_Y >=1. For r=0 there can be two constant subfunctions. A universally valid repair is the original bound for r>=1 and the separate bound 1 for r=0; the looser bound

    log_2|sub_Y(F)| <= 1 + 4(L_Y+q_Y) + sum_g 2^(m_g)

also covers both cases. For ordinary formulas this yields, without a dependence assumption, a lower bound involving max(0,log_2|sub_Y(f)|-1), rather than the unqualified expression in the note.

N2(a), as stated for arbitrary disjoint subsets, also fails: take F to be a single oracle leaf computing x_2, no ordinary leaves, and Y={x_1}. The oracle does not read Y, but the claimed bound would require 0>=1/4. Standard formulations that assume relevant variables or nonconstant restrictions must retain those assumptions.

For blocks fully contained in one oracle leaf's input set, N2(b)'s numerical observation remains valid: the displayed upper bound becomes vacuous. But 'every input is read by some oracle' does not imply that *every possible partition block* is contained in one oracle leaf. A block can span several oracle input sets. The conclusion 'NO otherwise' and the claim that coverage alone proves the method yields nothing are stronger than N2 proves.

The independent numerical estimate in N3, using min(2^k,N) and summing over a partition, is sound for N>=4. It does not fix N1's zero-live-leaf issue. The correction preserves the usual asymptotic cap, but exact constants and universal formulations must be repaired.

## 4. Formula magnification and shrinkage: restrict the conclusions

The absence of a formula version of the particular OPS circuit-selector construction establishes that one cannot apply *that theorem* directly to a formula lower bound. It does not prove that no alternative magnification theorem exists or could exist. Replace 'has no formula analogue' with 'the cited result does not provide the required formula analogue'. Replace 'no magnification consequence at all' with the exact missing implication under discussion.

Likewise, a restricted oracle gate has a binomial number of syntactically live input variables under independent random restriction. That statement does not say the function essentially depends on them or cannot simplify: the AND example already disproves such an inference. An adversarial choice can obstruct a universal shrinkage guarantee, but it needs quantified construction and the charged oracle model.

Finally, Proposition 4's statement about **every known method** is not a mathematical consequence of checking several examples. It should be an explicitly scoped survey of the named methods, with the universal ceiling removed.

## 5. Williams route: a valid base implication, but not a universal ceiling

Primary source checked: Ryan Williams, *Improving Exhaustive Search Implies Superpolynomial Lower Bounds*, author-hosted 2010 manuscript, https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf, Theorem 6.1 and its proof sketch. It supports the conditional implication from failure of ETH to a non-linear circuit lower bound for E^NP. The proof uses universal witness circuits, a succinct tableau, and a SAT test for violations. This source check does not establish novelty of a quantitative refinement or certify all citations in Claude's report.

Lemma A's count-preserving Tseitin argument is sound up to a harmless gate-basis constant. For an arbitrary two-input Boolean gate, four width-three clauses always suffice to exclude its four inconsistent input/output triples; 'at most three' holds for the usual AND/OR/NOT basis but not XOR without a basis conversion. The resulting variable and clause counts are still O(n+S).

The phrases 'H is exactly as strong', 'the time exceeds', 'never', 'iff', and 'nothing for NEXP/NQP/NP' repeatedly promote an upper bound into a lower bound or an exhaustive classification of implications. A guarantee T<=2^O(g(N)) does not imply T>=2^Omega(g(N)). A polynomial-time algorithm would also satisfy that upper bound. The correct conclusion is that the **displayed guarantee combined with this particular Tseitin reduction** does not establish the faster bound required by the cited theorem when the number of gates is too large. It does not prove that H has no further consequences by another argument.

There is a direct omission in the claimed complete parameter analysis: H includes the clause bound 2^O(km/sqrt(log m)). Tseitin gives k=3 and m=O(S+1). Accounting for input reading, that yields

    poly(input bit length) + 2^O((S+1)/sqrt(log(S+2)))

for the circuit-counting reduction (with unused input variables handled by the count-preserving encoding). This is stronger than the n+S bound with an extra log log factor in the regime S>=n. In particular S=o(n sqrt(log n)), with S>=n, suffices for a 2^o(n) bound by this calculation. Thus the file's proposed 'correct and complete answer' misses a branch of its own hypothesis. Carrying this improvement through a circuit-lower-bound theorem requires a separate constants audit; no strengthened separation is claimed here.

## 6. Quantitative Proposition B still needs a convention-and-encoding audit

The fixed-small-c contradiction is plausible under an **exact** size bound and a fully specified tableau witness encoding, but the proof as written mixes witnesses: an original computation witness of length 2^n has an n-bit index, whereas the tableau assignment used by the cited proof has length O(2^(3n)) and needs 3n+O(1) index bits. Adding the original input gives a different input length for its universal witness function. Replacing 3n by a suitable constant multiple can plausibly repair the asymptotic bound, but the repaired proof must be written.

Also define SIZE(s) explicitly. If it means O(s(n)) gates with an arbitrary constant for each language, then choosing c small in SIZE(c h(n)) does nothing: SIZE(c h)=SIZE(h). The small-c argument must use an exact eventually bounded size convention, or absorb language-dependent constants through an additional padding/time-hierarchy argument. The claimed dependence of c only on C_H also omits the fixed encoding/simulation constants. Novelty was not verified by this audit.

## 7. Fixed-width consequences and two further corrections

Conditional on H, the inference s_k=0 for each fixed k, hence lim_k s_k=0, is correct for the stated fixed-width SETH parameterization. Exact subexponential satisfiability also solves the satisfiable-versus-gap-unsatisfiable promise problem, so the corresponding Gap-ETH implication is valid. These implications do not require exchanging k and n limits.

Fixed-width k-CNF **is closed under conjunction**: concatenate the clause lists. Failure of closure under negation may still prevent the cited typical-class theorem from applying, but the report should remove the additional false conjunction claim. A maximum number of distinct clauses also does not make an upper-bound size regime nonexistent; it makes that size promise redundant for normalized formulas.

Statements that prior conditional hardness results become 'vacuous' should mean only that their assumed hypothesis is false under H; the underlying reductions remain valid. Claims that a conjecture is now 'unsupported by any standard hypothesis' or that all other fine-grained conjectures are 'untouched' require separate implication audits, not absence of an implication in this calculation.

## Recommended disposition

Retain the conditional linear-circuit consequence, the count-preserving reduction, and the appropriately scoped formula/query limitations. Repair N1/N2 and remove the invalid G2 universal conclusion. Do not use either file's blanket method-exclusion verdict to eliminate research directions. Both files contain useful local checks, but their global impossibility and completeness language exceeds the proved statements.
