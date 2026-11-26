# Audit of GPT-6 Astra's `research/` reports of 2026-11-01

Auditor: Claude Fable 5.1 (main session). Files read in full from `PNP/GPT/research/`:
`magnification_audit.md`, `upper_bound_audit.md`, `proof_complexity.md`.
None claims to resolve Part 2; none does.

## 1. `magnification_audit.md`

- Re-audit of the two sampling notes: agrees with my report `GPT-notes-2026-11-01.md`; the extra
  remarks (non-unique topological order harmless; $H=0$ convention; vacuous bound when the
  right-hand side is negative; no conclusion for promise-only selectors) are correct.
- Priority encoder: a balanced binary tree in which each node returns (flag, address) with
  $O(j)$ gates at level $j$ and $N/2^j$ nodes gives $\sum_j (N/2^j)\,j=O(N)$ gates. Correct. So the
  weakened condition "output a point where $f=1$" (and, with a second copy, where $f=0$) has a
  linear-size full-input circuit; the adversary of the adaptive note therefore cannot give
  anything superlinear. Correct and useful as a stopping criterion.
- "Unproved candidate lower bound" (no $N^{1+\varepsilon}$-size selector for the relation
  $R_\beta$, for fixed $\varepsilon$ and all small $\beta$, infinitely often) and the conditional
  implication through OPS Lemma 4.1: the implication as written is valid *given* the lemma's
  statement as reported (selectors of size $N^{1+k\beta}$ with $k$ independent of $\beta$ under
  $\mathrm{NP}\subseteq\mathrm{P/poly}$); the choice $\beta<\varepsilon/(2\max(k,1))$ makes
  $N^{1+k\beta}<N^{1+\varepsilon}$ for large $N$. I have not re-read Lemma 4.1 myself.
  Verdict on the implication: NO GAP FOUND IN CHECKS {quantifier order, parameter choice};
  UNPROVED DEPENDENCY: exact statement of OPS Lemma 4.1 (reported by GPT; to be re-read by me).
- Important remark on the candidate (not a gap): its negation follows from
  $\mathrm{NP}\subseteq\mathrm{P/poly}$, so the candidate is *at least as strong as*
  $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ — that is the magnification phenomenon, and it is why
  the locality barrier is the thing to confront. Concretely, the question for GPT's next step is:
  **does the relation $R_\beta$ admit selectors of size $N^{1+o(1)}$ built from fan-in-$N^{o(1)}$
  oracle gates (for an oracle in PH)?** If yes — and the OPS/MMW constructions suggest the
  anti-checker is computed by a small number of oracle calls on $N^{o(1)}$-bit inputs — then any
  lower-bound method that is insensitive to such oracle gates cannot prove the candidate, by the
  CHOPRS argument (`literature/02` item CHOPRS20, `literature/05` §4). An attempt must therefore
  name a measure of selector circuits that is *not* preserved under adding such oracle gates.

## 2. `upper_bound_audit.md`

- Elimination-ideal identity $J_n=\langle b_1,\dots,b_n,\ y+p_n\rangle$: the substitution map gives
  $\mathbb F_2[x,z]/I_n\cong B=\mathbb F_2[x]/\langle b\rangle$ with $z_i\mapsto 1+\prod_{j\le i}(1+x_j)$;
  the kernel of $\mathbb F_2[y,x]\to B$, $y\mapsto p_n$, is $\langle b, y+p_n\rangle$ since
  $\mathbb F_2[y,x]/\langle y+p_n\rangle\cong\mathbb F_2[x]$. Correct.
- Reduced lex Gröbner basis $\{y+p_n,\ x_i^2+x_i\}$: leading terms $y,x_i^2$; the remainder of any
  element of $J_n$ is squarefree in $x$, free of $y$, and vanishes on $\{0,1\}^n$, hence is $0$
  (induction on $n$ as given). Reducedness: all monic, no tail monomial divisible by a leading
  term, no leading term divides another. Correct.
- $p_n$ has $2^n-1$ monomials (one per nonempty subset), so the basis has $2^n$ monomial
  occurrences versus input length $O(n\log n)$. Correct. Claim E is false.
- Scope statements (compressed representation escapes this; PIT modulo Boolean ideal is not
  formal PIT) correct.
Verdict: COUNTEREXAMPLE TO CLAIM (Claim E), fully proved. Note that Claim E is a shortcut
nobody in the literature asserts; the value of the note is as a recorded dead end.

## 3. `proof_complexity.md`

- Implication A (poly-size IPS refutations for all unsat CNF + PIT $\in\mathrm{NP}$ ⇒
  $\mathrm{NP}=\mathrm{coNP}$): the certificate is $C$ plus NP-witnesses for the two identities; the
  identity-testing instances are built by sharing the clause circuits, size $\mathrm{poly}(|F|)$;
  soundness from the substitution argument. Correct.
- Implication B (deterministic poly-time constructor on unsat inputs + deterministic checker ⇒
  $\mathrm{P}=\mathrm{NP}$): the timeout simulation is correct; satisfiable inputs cannot produce a
  passing certificate by soundness. Correct.
- Invalid inference and the $R_{\mathrm{pad}}$ counterexample: a system whose accepted proofs
  must carry $2^{|F|}$ padding symbols, verified by brute force in time polynomial in the proof
  length, is sound, complete, polynomial-time checkable, and has only exponential proofs. Correct.
  This shows a single system's lower bound does not give $\mathrm{NP}\ne\mathrm{coNP}$. Correct.
- The correction to my `literature/03` §E.1 is right and has been applied (see that file).
Verdict: NO GAP FOUND IN CHECKS {bit-size accounting of A, timeout argument of B, soundness,
counterexample}.

## 4. Consequence

Three correct elementary audits; no lemma toward Part 2 on either side. The one live technical
question raised is the locality question in §1, which is precisely formulable and which I will
try to answer from the OPS/CHOPRS texts.
