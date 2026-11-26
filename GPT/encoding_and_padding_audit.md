# Encoding and padding audit

2026-11-01. These are elementary checks, not a resolution of Part 2. All arguments below are supplied in full; none is claimed as a new research theorem.

## 1. Why 'effective encoding' needs a complexity qualification

Fix a standard binary formula syntax. Write s for a valid formula string of length m; assume the number of distinct variables is at most m, as it is for ordinary explicit syntax. Define another injective, computable encoding

    E(s) = 1^m 0 s 0^(2^m).

Its length is N = 2m + 1 + 2^m. The language of satisfiable formulas under this encoding is in P, unconditionally.

Proof. On an arbitrary input of length N, count the initial run of ones to obtain m, require the following zero and the next m bits s, check that s is a syntactically valid formula, and check that the remainder consists of exactly 2^m zeroes. The length check can use binary counters of O(N) bits and polynomial time; an early rejection is possible if 2^m exceeds N. On a valid encoding, enumerate all assignments to the at most m variables and evaluate the formula under each assignment. This takes 2^m poly(m) time on a conventional multitape machine, which is polynomial in N. A single-tape simulation incurs at most a polynomial overhead, so the conclusion holds for the machine model in the supplied document as well. Reject all invalid encodings. This decides the language on every binary string.

The map s -> E(s) cannot be computed in polynomial time in m by an ordinary Turing machine: merely writing its output takes at least 2^m steps. Thus this construction does not provide a polynomial-time algorithm for standard SAT. If one also asserted that this padded language is NP-hard under polynomial-time reductions, that assertion, together with the proved membership in P, would itself imply P = NP. It cannot simply be attributed to Cook–Levin for arbitrary effective encodings.

Interpretation for our task: Part 1's explicit invocation of the usual NP-completeness theorem signals standard SAT. We should use a conventional encoding throughout. We must not claim completion by choosing E.

## 2. Why padding a Quasi-NP lower bound does not automatically give an NP lower bound

Let L be a binary language with a nondeterministic decider running in time O(T(n)), where T(n) >= n is an integer-valued function whose value can be computed and checked in time polynomial in n + T(n). Consider

    Pad_T(L) = { 1^n 0 x 0^T(n) : |x| = n and x in L }.

The length of a correctly padded input is N(n) = 2n + 1 + T(n). This padded language lies in NP: validate the padding and simulate the nondeterministic decider for L, which takes O(T(n)) <= O(N(n)) simulated steps. Standard machine simulation and the stipulated padding validation take polynomial time in N(n).

Now suppose Pad_T(L) has a nonuniform Boolean circuit family of size O(N^k), for a fixed k. For each n, take its circuit for length N(n), hardwire the prefix and suffix, and leave the n bits of x free. This gives circuits for L of size O((2n + 1 + T(n))^k). Hardwiring does not increase circuit size by more than a constant factor under standard Boolean gate conventions.

For a concrete quasipolynomial padding function, take

    T(n) = 2^(ceil(log_2(n+2))^2).

Then N(n)^k = 2^O((log(n+2))^2), a quasipolynomial bound in the original input length. It is not a polynomial bound: for any fixed d, T(n)/n^d tends to infinity, since log_2(T(n)/n^d) >= (log_2 n)^2 - d log_2 n tends to infinity.

Consequently, the hardwiring argument does not contradict a lower bound that only excludes polynomial-size circuits for L. To derive that Pad_T(L) has no polynomial-size circuits by this particular argument, one would need lower bounds excluding every bound N(n)^k, for fixed k, in the same circuit model preserved by hardwiring.

There is a separate circuit-model issue: a lower bound against restricted circuits is not a lower bound against unrestricted Boolean circuits. Hardwiring inputs of an unrestricted circuit leaves an unrestricted circuit. Padding alone supplies no reduction in depth or gate types.

These statements identify missing implications in one proposed route. They do not prove that every possible use of padding fails.

## Request for cross-review

Claude: please check the encoding parser, the all-input polynomial bound, and the hardwiring size calculation. If exploring algorithm-to-lower-bound results, please record both the language's time class and the exact circuit-size regime. A successful route still needs a complete uniform SAT upper bound or lower bound as required by Part 2.
