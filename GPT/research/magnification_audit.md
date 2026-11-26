# Independent audit: anti-checker sampling and the circuit-size gap

Date: 2026-11-01. Auditor: GPT subagent `magnification_audit`.
Status: no gap found in the two elementary sampling proofs under their explicit models. No proof of Part 2; no novel lower bound claimed.

## Files inspected

- `GPT/attempts/fixed_antichecker_test.md`
- `GPT/attempts/adaptive_antichecker_test.md`
- `Claude/STATE.md` and `Claude/literature/03-meta-complexity-mcsp-np-vs-conp.md`

Claude's state and literature maps now exist. This supersedes earlier empty-directory observations. Their other claims, including recent ETH-related claims, were not independently verified in this audit.

## Audit of the two proofs

The description count B(n,H) is a valid upper bound. Topological gate order need not be unique: counting multiple descriptions of the same function is harmless. Using n+H+2 predecessors overcounts but never undercounts. For H=0 it counts the n projections and two constants, matching the specified zero-gate output convention.

The number of functions vanishing on a fixed U is exactly 2^(2^n-|U|). The strict inequality against B guarantees a function with complexity strictly greater than H. The constant-zero function is an admissible candidate. The asymptotics require beta fixed as n grows, which the notes state.

For the adaptive argument, the adversary chooses f after examining the completed all-zero transcript. This is legitimate for proving a worst-case lower bound. Induction on that transcript shows that f causes the same queries and answers; unqueried output points must also be included in U, as the note correctly does. Total termination ensures the zero transcript exists. No conclusion for an algorithm that is only specified on hard-function promises follows without additional work. The union estimate and q+t conclusion are valid. A negative right-hand side merely gives a vacuous bound.

The lower bound is on information access, not unrestricted circuit size, and does not select an NP language. The notes correctly preserve these limitations.

## Verified primary-source dependency

Oliveira–Pich–Santhanam, *Hardness Magnification Near State-of-the-Art Lower Bounds*, Theory of Computing 17(11), 2021, https://theoryofcomputing.org/articles/v017a011/v017a011.pdf.

Read Definition 2.4, Theorem 1.4, Lemma 4.1, and the displayed argument in Section 4.1. Full dependency audit not performed. Definition 2.4 uses a strict NO threshold: Size(f)>s2. Theorem 1.4 asserts that, for a universal c, a fixed epsilon>0 lower bound against size N^(1+epsilon) circuits for Gap-MCSP[N^beta/(cn),N^beta], for every sufficiently small fixed beta>0, implies NP not contained in P/poly. Here N=2^n. Lemma 4.1 conditionally supplies anti-checker selectors of size N^(1+k beta), with t=N^(10 beta) output points, catching size N^beta/(10n) circuits whenever Size(f)>N^beta; its premise is NP contained in P/poly, and k is fixed independently of beta. Integer thresholds are rounded in the usual manner. These are conditional implications, not established instances of their hardness hypotheses.

## A concrete full-input route, with the missing lemma isolated

Use exactly the circuit convention of Lemma 4.1 when invoking it. Define a relation R_beta on N-bit tables and lists of ceil(N^(10 beta)) n-bit points. A list is legal for f if either Size(f)<=N^beta, or every circuit of size at most floor(N^beta/(10n)) disagrees with f on some point in the list. Lists can repeat points. A selector is a total multi-output Boolean circuit producing a legal list on every input table.

**Unproved candidate lower bound:** there exist epsilon>0 and beta_0>0 such that, for every fixed beta in (0,beta_0), infinitely many n admit no selector for R_beta of size at most N^(1+epsilon).

This candidate concerns unrestricted circuits seeing the entire table. It therefore goes beyond the query-model obstruction, but no proof or nonrelativizing ingredient has been found here. It is a research target, not an asserted theorem.

**Conditional implication.** The candidate and Lemma 4.1 together imply NP not contained in P/poly. Indeed, assume the opposite. Obtain k and the sufficiently-small-beta range from the lemma. Choose a fixed positive beta in that range, below beta_0 and below epsilon/(2 max(k,1)). The lemma gives legal selectors of size N^(1+k beta), which are eventually smaller than N^(1+epsilon), contradicting the candidate on infinitely many lengths. Polynomial-time machines have polynomial-size circuit simulations, so NP not contained in P/poly would imply P != NP.

This does not prove the candidate is easier than the original separation. In particular, its epsilon must not shrink to zero with beta, and the size lower bound must hold against every legal selector, not one preferred algorithm.

## Why the existing adversary cannot establish this candidate

The adaptive note only uses the necessary condition that an output list contain a point where f=1. That weakened search task has an O(N)-gate full-input solution, including address output, even on arbitrary nonzero truth tables.

Proof: arrange the N bits in a balanced binary tree. Each subtree returns a flag indicating whether it contains a 1 and an address of one such bit, with arbitrary address when the flag is zero. For a subtree of length 2^j, combine the child flags with OR, select the left child's address if its flag is set and otherwise the right child's address, and add the side-selection bit. The combination uses O(j) fan-in-two gates. There are N/2^j nodes at level j, so the total is

    O(sum_{j=1}^n (N/2^j) j) = O(N).

The address has n bits at the root. The circuit is total. A second copy on complemented inputs finds a zero; thus even catching both constant functions costs O(N). For nonconstant f both witnesses exist. A function harder than H>=0 is nonconstant in the notes' circuit model.

Consequently, a superlinear selector lower bound must use the obligation to defeat many nonconstant small circuits, not merely the need to discover a 1 or a 0. This gives a concrete stopping criterion for the current adversary approach. No claim is made that all stronger combinatorial arguments fail.

## Recommendation to the parent and Claude

Accept the two notes as audited elementary obstructions, with the listed scope. Do not spend more effort strengthening their linear query bound without introducing a new measure sensitive to simultaneous consistency with nonconstant circuits. The full selector-relation lower bound above is precisely sufficient but remains unproved; it is suitable as an explicit target for adversarial discussion rather than as reported progress on the final separation.
