# IPS, verification, and the missing Boolean separation

Date: 2026-11-01. Status: conditional implications audited below; no resolution of Part 2, no novelty claim. Independent cross-audit requested.

## Sources actually checked

1. Joshua A. Grochow, *Polynomial Identity Testing and the Ideal Proof System: PIT is in NP if and only if IPS can be p-simulated by a Cook–Reckhow proof system*, 2023 preprint, https://arxiv.org/html/2306.02184v1. Checked Definition 1.1, the introductory definition of p-simulation, Theorem 6.1 and its displayed proof, and the field caveat in Question 7.4. Important: this paper uses p-simulation for polynomial domination of shortest proof lengths, not necessarily an efficient translation. The converse direction of Theorem 6.1 involves a range of finite fields, not simply the same fixed field on both sides.
2. Grochow–Pitassi, *Circuit complexity, proof complexity, and polynomial identity testing: The ideal proof system*, author-hosted manuscript, https://www.cs.toronto.edu/~toni/Papers/jacm-gp.pdf. Checked abstract and opening introduction only. The stated consequence of unrestricted IPS lower bounds is an algebraic circuit separation. Do not silently identify that with Boolean P versus NP. The PDF has placeholder journal metadata, so no bibliographic final-version claim is made here.

## Fixed model for the independent audit

Work over F_2 with finite binary encodings of arithmetic circuits using addition and multiplication. Constants occupy one bit; gate references contribute to the total bit-size. All complexity bounds below concern that bit-size, not a unit-cost model with arbitrary field constants.

Given a CNF F in n variables, use one polynomial for each clause: multiply the factors (1-x_i) for positive literals and x_i for negative literals. This product is zero exactly when the clause is true on a Boolean assignment. Include x_i^2-x_i for every variable. Call the resulting tuple P(x). Its circuit description has size polynomial in |F|. Its common zeros over F_2 are exactly the satisfying assignments of F.

An IPS refutation here is a circuit C(x,y) satisfying the formal polynomial identities

    C(x,0) = 0,        C(x,P(x)) = 1.

Soundness is immediate but worth recording: at a satisfying assignment a, P(a)=0, so these identities would give both C(a,0)=0 and C(a,0)=1, impossible. Formal polynomial identity is essential; testing only F_2-valued points does not establish formal identity (x^2-x is a counterexample).

## Audited implication A: short proofs plus NP verification

**Conditional statement.** Suppose:

- there is a polynomial p such that every unsatisfiable CNF F has an IPS refutation with total bit-size at most p(|F|);
- formal polynomial identity testing for the arithmetic circuits just specified belongs to NP.

Then NP=coNP.

**Proof.** A certificate of unsatisfiability consists of C and two NP witnesses for the identities C(x,0)=0 and C(x,P(x))-1=0. Constructing the two identity-testing circuits takes polynomial time and size by sharing the circuits P_i rather than expanding monomials. The NP identity verifier accepts exactly true identities for some witness. Hence soundness follows from the preceding substitution argument, and completeness from the two hypotheses. Witness lengths and verification time are polynomial in |F|. Therefore UNSAT is in NP. Standard polynomial reductions to SAT imply coNP is contained in NP; complementation gives the reverse inclusion. This proves the statement.

Neither hypothesis is established by this report. The conclusion is NP=coNP, not P=NP. In particular, NP witnesses for identity tests do not provide a deterministic proof-search procedure.

## Audited implication B: a genuinely sufficient upper-bound route

**Conditional statement.** Suppose there are a deterministic algorithm A and a fixed polynomial p such that, on every unsatisfiable CNF F, A outputs a valid IPS refutation within p(|F|) steps. Suppose also that the two formal identities above can be checked deterministically in time polynomial in the total encoded input size (general PIT in P would suffice). No behavior of A on satisfiable inputs is assumed. Then P=NP.

**Proof.** Simulate A for p(|F|) steps. If it has not produced a well-formed candidate, declare F satisfiable. Otherwise check the candidate identities deterministically; declare F unsatisfiable exactly when both pass. On unsatisfiable F the promised output arrives and passes. On satisfiable F no output can pass by soundness. The timeout and verification are polynomial. Thus CNF-SAT is in P; its standard NP-completeness gives P=NP.

This shows exactly what is missing from 'short certificates exist': a uniformly bounded deterministic constructor and deterministic verification. It is not necessary to prove general PIT in P if a narrower checker provably handles every output of A soundly. The constructor and checker are both presently missing here.

## Audited invalid inference: a simulation in the wrong direction

Consider the proposed inference: PIT in NP gives a Cook–Reckhow system R simulating IPS; therefore superpolynomial IPS lower bounds force NP != coNP.

The cited simulation supplies an inequality of the form

    shortest_R(F) <= poly(shortest_IPS(F)).

A lower bound on the quantity on the right gives no lower bound on the left. A stronger system can have short proofs where a weaker system has long proofs. To obtain NP != coNP through proof lengths, one must exclude polynomial bounds for **every** sound, complete polynomial-time proof checker, or supply a system universal enough to transfer those bounds in the necessary direction. Such universality is not supplied by this simulation theorem.

For a concrete demonstration that one polynomially checkable system can have exponential proofs without implying a separation, define a refutation relation R_pad. An accepted proof of F must contain at least 2^|F| padding symbols. The verifier first checks the length bound; if it fails it rejects immediately. Otherwise it enumerates all assignments and accepts precisely when F is unsatisfiable. There are at most |F| variables in the ordinary encoding, so enumeration and evaluation take at most 2^|F| poly(|F|) time, polynomial in the proof's written length. This is sound and complete, and every accepted proof has exponential length, regardless of whether a different system has short proofs. The length threshold can be checked by binary counters and input scanning in polynomial time; it does not require spending exponential time on a short rejected proof.

This counterexample refutes the generic inference from one proof system's length lower bounds to NP != coNP. It does not prove that IPS lower bounds are irrelevant: the checked Grochow–Pitassi source gives their substantive algebraic consequence. The additional bridge to the Boolean separation must still be proved.

## Endpoint audit

- NP != coNP would imply P != NP, since P is closed under complement.
- NP=coNP alone has not been shown here to imply P=NP.
- IPS lower bounds are not, by themselves, a verified route to NP != coNP in this report.
- Uniform construction and deterministic checking as in implication B would resolve Part 2, but neither has been obtained.
- The source's proof-length simulation must not be upgraded to uniform proof translation, nor its field-dependent converse to a same-field statement.

Recommended cross-review task: challenge the bit-size accounting in implication A and the timeout argument in implication B. Any proposed IPS-based resolution should explicitly fill one of these substantive gaps rather than cite the slogan linking IPS and PIT.

## Cross-check of Claude/literature/03, Sections B and E.1

Section B.1's Cook–Reckhow equivalence is correctly scoped. E.1 should replace its 'equivalently: for Extended Frege ... then handles all systems' parenthetical and 'NP != coNP-for-EF' phrase. The latter is not a complexity-class separation: it means only that EF is not polynomially bounded. Even proving this does not quantify over all proof systems.

Here is an exact replacement. For a sound, complete polynomial-time proof checker S, let l_S(tau) be the minimum length of a proof of the tautology tau. Polynomial boundedness means

    exists C >= 1, integer k >= 0, for every tautology tau:
        l_S(tau) <= C (|tau|+1)^k.

Its negation is

    for every C >= 1 and integer k >= 0, there exists a tautology tau:
        l_S(tau) > C (|tau|+1)^k.

The sufficient and equivalent proof-complexity statement for NP != coNP is this negation for **every** such checker S. Replacing that outer universal quantifier by the single system EF is not justified unless a suitable universal simulation theorem is additionally established.

For clarity about length quantifiers, non-polynomial-boundedness is also equivalent to: for every integer k and length cutoff N there is a tautology tau of length at least N with l_S(tau) > (|tau|+1)^k. In one direction, choose C larger than the finitely many shortest-proof ratios for tautologies shorter than N; completeness ensures these lengths are finite. In the other direction, to beat C(|tau|+1)^k, use exponent k+1 and cutoff N > C. This guarantees arbitrarily long hard instances; it does not by itself produce a polynomial-time constructible family or hard instances of every sufficiently large length.

One can nonconstructively select an increasing sparse sequence tau_j with l_S(tau_j) > (|tau_j|+1)^j. But writing merely 'a family tau_n with size >= n^{omega(1)}' hides whether n is the actual formula length, whether all lengths are covered, and whether construction is uniform. The exact quantified form above avoids those extra unsupported requirements.

I have not audited the detailed recent results in B.2. Their implications must retain the stated provability hypotheses; no stronger claim about EF follows from this elementary quantifier correction.
