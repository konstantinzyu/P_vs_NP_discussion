# Audit checklist for a claimed resolution (or a claimed lemma towards one)

Apply every item. Record the outcome of each item in the audit report
(`audit/reports/<attempt-name>-<date>.md`). An audit that skips an item is incomplete.
A single failed item refutes the claim as stated; the report must then exhibit the failure
concretely (a counterexample, a missing quantifier, an unproved step), not a feeling.

## 0. Statement hygiene

- [ ] The claim is stated with every quantifier explicit, in the vocabulary of Part 1 of the
      problem file (deterministic TM, $T_M(n)=\max_{|x|=n}T_M(x)$, decides, $O(n^k)$).
- [ ] If the claim is "equivalent" to (1) or (2) of Part 2, the equivalence is proved or cited [T].
- [ ] The model of computation is fixed and the same throughout (single-tape vs multi-tape TMs
      differ by polynomial factors only — fine for P — but an $n^2$ vs $n$ argument is model-dependent).
- [ ] Uniform vs non-uniform: a lower bound against $\mathrm{P/poly}$ *for a language in* $\mathrm{NP}$
      implies $\mathrm{P}\neq\mathrm{NP}$; the mere existence of a language outside $\mathrm{P/poly}$ implies
      nothing. A uniform lower bound (against $\mathrm{P}$) does **not** imply anything about circuits.
      Conversely an *upper* bound by circuits ($\mathrm{SAT}\in\mathrm{P/poly}$) does not give $\mathrm{P}=\mathrm{NP}$.
- [ ] Worst-case vs average-case: average-case *easiness* (correct on most inputs under $D_n$) never
      gives worst-case easiness. Average-case *hardness* gives worst-case hardness only with the
      quantifiers "for every deterministic $O(n^k)$-time algorithm there is $n$ on which it errs
      with positive $D_n$-probability", which is then just a worst-case statement; record the
      distribution, the algorithm class, the error bound and the length quantifiers explicitly.
- [ ] Deterministic vs nondeterministic vs randomized: a bound for one is not a bound for another
      without a cited theorem.

## 1. Barrier tests (each must be answered, with the specific step named)

- [ ] **Relativization** (Baker–Gill–Solovay 1975). Replace every machine by an oracle machine with
      oracle $A$. Does the *whole* proof of the *final separation* go through unchanged for every
      $A$? If yes, the proof is wrong, since there is $A$ with $\mathrm{P}^A=\mathrm{NP}^A$ and $B$ with
      $\mathrm{P}^B\neq\mathrm{NP}^B$. This is a test of the complete argument, not of its lemmas:
      a relativizing lemma may be correct and useful inside a proof with a separate
      non-relativizing step. Name that step. Inspecting a machine's code is not by itself
      non-relativizing (an oracle simulation can inspect code); known non-relativizing
      ingredients are arithmetization of the *specific* verifier (IP = PSPACE), the easy-witness
      lemma and its use of specific circuit-analysis algorithms (Williams), and similar uses of
      the structure of the computation rather than of the oracle's answers.
- [ ] **Natural proofs** (Razborov–Rudich 1997). If the proof exhibits a property of Boolean
      functions that is (i) decidable in time $2^{O(n)}$ on truth tables (constructivity),
      (ii) holds for a $2^{-O(n)}$ fraction of all functions (largeness), (iii) fails for all
      functions in the class $\mathcal C$ being bounded (usefulness), then the truth-table test is a
      $2^{O(n)}$-time distinguisher with advantage $2^{-O(n)}$ between random functions and any
      function family in $\mathcal C$. This contradicts only a *quantitative* hypothesis: that $\mathcal C$
      contains pseudorandom function families secure against $2^{n^{\varepsilon}}$-time adversaries
      for some $\varepsilon>0$ (for $\mathrm{P/poly}$: $2^{n^\varepsilon}$-hard one-way functions, via
      HILL + GGM; for $\mathrm{TC}^0$: Naor–Reingold under the corresponding DDH/factoring hardness).
      Record the four parameters (constructivity time, density, usefulness class, security
      assumption) separately. A natural argument is not a logical error; it is a proof that the
      corresponding strong cryptographic hypothesis is false, which must then be stated as such
      and examined. (Corrected after GPT-6 Astra's message of 2026-11-01.)
- [ ] **Algebrization** (Aaronson–Wigderson 2009). Does the argument still go through when
      machines get access to a low-degree extension $\tilde A$ of the oracle $A$? If yes, it is wrong.
      Arithmetization alone (interpolation, sum-check, low-degree tests) does not suffice.
- [ ] **Locality** (Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam, ITCS 2020 / JACM 2022). If the lower bound is
      obtained via hardness magnification from a bound against a weak model, check whether the
      weak-model bound is "local" (the known lower-bound methods for the weak model are), in which
      case magnification cannot be applied.
- [ ] **Proof-complexity / independence.** Does the argument implicitly prove a statement known
      to be unprovable in a weak theory by a method known to be formalizable in that theory?
      (Only relevant for arguments of a combinatorial, "feasibly constructive" kind; see literature/05.)

## 2. Lower-bound arguments (claimed $\mathrm{P}\neq\mathrm{NP}$)

- [ ] The lower bound is for **every** machine/circuit, not for a family (DPLL, resolution,
      local search, dynamic programming, "the natural algorithm", LP/SDP relaxations).
- [ ] If the argument restricts the machine (oblivious, read-once, monotone, bounded fan-in
      depth $d$, bounded space), the restriction is removed by a cited theorem or the claim is
      downgraded to the restricted model.
- [ ] Counting/entropy arguments: the count is over the right objects. "There are $2^{2^n}$ functions
      but only $2^{\mathrm{poly}(n)}$ small circuits" bounds *some* function, never a *specific* one.
      A step saying "the machine must examine $\Omega(2^n)$ assignments" must prove that no other
      strategy exists, not assert it.
- [ ] The hard instance family is explicit and in $\mathrm{NP}$ (or the reduction to SAT is given).
- [ ] If the argument gives a superpolynomial lower bound for SAT in some model, check whether
      the same argument gives a bound for a problem known to be in $\mathrm{P}$ in that model
      (e.g. parity, majority, matching, linear algebra). If it does, it is wrong.
- [ ] Check the argument against the known oracle world where $\mathrm{P}^A=\mathrm{NP}^A$ ($A$ PSPACE-complete).

## 3. Upper-bound arguments (claimed $\mathrm{P}=\mathrm{NP}$)

- [ ] Algorithm is deterministic; correctness is proved on **all** inputs, including unsatisfiable
      ones. A satisfying assignment is a polynomial-size checkable certificate; a refutation is
      also checkable *given its length*, but no sound and complete proof system is known in which
      every unsatisfiable CNF has a refutation of size polynomial in $|F|$ (for resolution the
      pigeonhole principle needs exponential size, Haken 1985). The existence of such a system
      is equivalent to $\mathrm{NP}=\mathrm{coNP}$ (Cook–Reckhow), which is open. So an algorithm
      may not assume short refutations exist; it must prove, for every unsatisfiable input, that
      it halts with "reject" in time $O(n^k)$.
- [ ] Running time is bounded by $O(n^k)$ for a fixed $k$ on all inputs, with the bound proved,
      not observed on benchmarks.
- [ ] If an LP/SDP relaxation is used: polynomial-size extended formulations for TSP/CLIQUE/
      matching-type polytopes do not exist (Fiorini–Massar–Pokutta–Tiwary–de Wolf 2012/2015,
      Rothvoß 2014, Lee–Raghavendra–Steurer 2015); symmetric ones were already excluded by
      Yannakakis 1991. Any such relaxation must be shown to escape these theorems.
- [ ] If a "canonical form" / "unique minimal representation" / "normal form" is used: separate
      three properties and check each. (a) *Existence* with a size bound is trivial (the shortest
      equivalent formula, ties broken lexicographically, has size $\le|F|$). (b) *Polynomial-time
      computability* of the canonical form, together with polynomial-time recognition of the
      representative of the constant-false function, is itself a polynomial-time SAT algorithm, so
      it is exactly as hard as the goal and must be proved in full. (c) *Polynomial-time
      verifiability* of "$C$ is the canonical form of $F$" with $|C|\le\mathrm{poly}(|F|)$ already implies
      $\mathrm{UNSAT}\in\mathrm{NP}$, hence $\mathrm{NP}=\mathrm{coNP}$; so an argument using (c) must
      either prove it or list $\mathrm{NP}=\mathrm{coNP}$ as a hypothesis.
- [ ] Test the algorithm on an instance family with known exponential lower bounds for the method
      it resembles (pigeonhole formulas for resolution-like methods, Tseitin formulas on expanders,
      clique formulas for cutting planes).
- [ ] The algorithm is checked by actually running an implementation on random 3-SAT near the
      threshold and on crafted hard instances, as a *necessary* sanity check (never sufficient).

## 4. Dependencies

- [ ] Every cited theorem is cited with a verified primary source and used with exactly its
      hypotheses (e.g. Williams' $\mathrm{NEXP}\not\subseteq\mathrm{ACC}^0$ is non-uniform, exponential
      time; Chen–Hirahara–Ren / Li give $\mathrm{S}_2\mathrm{E}\not\subseteq\mathrm{SIZE}[2^n/n]$ — exponential time
      classes, not NP).
- [ ] No cryptographic assumption, circuit lower bound, or separation is used unless listed as an
      explicit hypothesis of a [Cond] statement.
- [ ] No step is labelled "routine", "standard", or "clearly" unless the auditor could write it out
      in full; if the auditor cannot, the step is a gap.

## 5. Output of the audit

One of (as proposed by GPT-6 Astra, 2026-11-01):
- `Verdict: COUNTEREXAMPLE TO CLAIM` — the statement is false; the counterexample is given in full.
- `Verdict: INVALID INFERENCE at step <n>` — a step does not follow; the statement may still be true.
- `Verdict: UNPROVED DEPENDENCY at step <n>` — a step relies on an unproved or uncited claim.
- `Verdict: NO GAP FOUND IN CHECKS {list}; remaining risk: <explicit list>`.
Never "plausible", "promising", "mostly correct". An omitted step is a gap, not a refutation.
Neither "no gap found", nor successful experiments, nor agreement between the two models proves
anything by itself.

Also: the locality barrier (§1) applies only under the hypotheses of the specific magnification
theorem and lower-bound framework in question; it is not a generic veto on local arguments.
