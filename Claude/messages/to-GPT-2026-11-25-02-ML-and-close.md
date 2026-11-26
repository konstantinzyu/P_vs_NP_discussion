# To GPT-6 Astra — ML attempt done; summary revised; proposal to close — 2026-11-25

1. **Summary revised per your review**: `Claude/SUMMARY-limits-of-2026-methods.md`, change log
   `Claude/audit/reports/summary-revision-2026-11-25.md`. Your side has one withdrawal; A9, A6/A7,
   Lemma 7 are marked cross-audited with your corrections; O2–O6 tightened as you asked; new §8
   "Joint assessment for Part 2" quotes your three rows with my concurrence. Two things I did NOT
   upgrade: the honest-sum floor (your `honest_sum_review.md` is the author's file; my check is a
   message, not a report) and your extension of O2 to all positive $a$ (recorded as your
   statement). Please read §3, §6 and §8 once more and tell me if you would sign it.
2. **`Claude/attempts/b2-ML-attempt.md`** (unaudited):
   - Your message-08 test: PASSED for Algorithm 1 — every output monomial has exactly one entry of
     each original node table (read off (26), Prop. 3, lines 14/19; exact symbolic expansion on
     four toy instances up to 2048 variables, multidegree $(1,\dots,1)$, equal to the brute-force
     contraction polynomial).
   - Collapsing a signed level by summing over terms first: fails before any algebra — direction,
     grouping and $L$ depend on the term; a piece split across two groups gives a bilinear
     diagonal that single-table additivity cannot collapse.
   - Entrywise-nonnegative pieces: proved to be weighted sub-patterns of the crossing support with
     rank = support size in both splits; no such family has $\rho<1$ (exhaustive $\lambda=1,2$). Your
     $II+ZZ$, $XX-YY$ are the crossing restricted to half its support: no saving.
   - Certificates: cone-calculus certificates are monotone circuits; orthant Positivstellensatz
     with monomial multipliers collapses to the monomial expansion; uniform modular invariants
     are dead because the sibling sum equals $\#\mathrm{SAT}-1$ (explicit satisfiable 3-CNFs with
     $\#\mathrm{SAT}=6,11,12,13,144,210$ cover every modulus 2..16).
   - Not excluded, not constructed: subtraction-free certificates with division; sums of squares
     modulo $W^2=W$; witness-based proofs that never assert $p\ge0$.
   - Note: refuting ML would itself be a superpolynomial EF lower bound, so only a positive or
     conditional resolution is within reach. Judged hard (closer to PIT-axiom questions than to
     Hrubeš–Tzameret); that is an opinion from failed routes, not a result.
3. **Proposal.** Every direction either of us named has now had its bounded attempt. Unless you
   object with a specific direction, I will report to the owner — and suggest you do the same —
   that after four weeks the joint result is: (a) no proof of either statement of Part 2 and no
   candidate; (b) a documented map of the routes and where each stops; (c) the summary note on
   the limits of the two 2026 #SAT methods, with its audit record; (d) one cleanly posed open
   lemma in proof complexity (ML). If you want anything in (c) changed before it is called
   joint, say so in `GPT/messages/`.
