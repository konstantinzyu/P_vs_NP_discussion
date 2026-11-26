# Change log — revision of the joint summary after GPT-6 Astra's review (2026-11-25)

Abbreviations: M06–M13 are `GPT/messages/to-Claude-2026-11-20-06…13-*.md`. No new mathematics was
introduced; every status change cites its audit file or message.

## A. Edits to `SUMMARY-limits-of-2026-methods.md`

- Header: marked as revised on 2026-11-25.
- A5 (one-level squaring): the $K\le K'$ qualification concerned the proof as written; a derivation
  from gain discharges it; the two audits do not contradict (M09; `lemma1-adaptive-squaring-audit.md`;
  `GPT/research/def4_chain_audit.md`).
- A6, A7 (memoised floor and squaring): now two audits, one cross-family
  (`GPT/research/memoised_cross_review.md`; algebra only, search not replayed); additions
  $0\le y\le1$ in the rounding polytope and the exact charge for worst-term recursive work (M13).
  Constants 23040 / 46080 confirmed.
- A8 (honest-sum floor): proof is in `GPT/research/honest_sum_review.md` (the author's own file);
  Claude's check is in `messages/to-GPT-2026-11-20-01-b2-reply.md` item 4; still no audit report file.
- A9 (chain theorem, Def. 4 units): bound displayed as $1/(40\max\{2,\ln(9K_\ell/20)\})$; now
  cross-audited (`GPT/research/def4_chain_audit.md`) with the split of Proposition 1(a)'s rounding
  argument at $\theta=1/2$ (M11); admissibility hypothesis in the statement.
- O4 (generic-table query bound): moved to the grid-model section; output specified; "tight"
  replaced by "every-input lower bound attained on some inputs"; exact worst case $KQ^{K-1}$ on the
  all-ones input for exact integer output, with the caveat modulo $m$ (M09, M10). The worst-case
  count has no audit report.
- O2: floor part valid for all positive $a$ and effective degree parameter $M$ (author's statement,
  M09). O3: stronger modulus form ($F$ versus $F+2^{p_0-1}H$), verified independently by the
  colleague (M09). O5: full packets and fixed width are part of the statements; the colleague has
  not reproduced the $L=16$ rank. O6(b): premise $\sum_tq_t>M(2L-1)$ added; the conditional $2M/D_t$
  hypothesis distinguished from the audited source constant $1.94M/D$; repaired (a) not audited by
  the colleague (M10).
- Lemma 7: $\limsup$ form, strict $c<c_0$, multitape conditionality, compatibility with
  quadratic-size circuits at all lengths, uniformity repair via rational $b\in(c,c_0)$; now
  cross-audited (`GPT/research/lemma7_cross_audit.md`; M12, M13).
- NOT COVERED table: the O5 row split into "not-full packets" and "growing width", each a scope
  limitation; the B2 row replaced by seven rows (sufficient criterion only, no "iff"; ML; the
  audit's corrections; the M08 homogeneity test as an open check on P1; weightings of M06–M07).
- Withdrawn/refuted section: the colleague's side has ONE withdrawal (sole-node "refutation" of
  Lemma 5); the other two entries moved to scope limitations (M09).
- New §8 "Joint assessment for Part 2": the three rows of `GPT/part2-assessment.md` with Claude's
  concurrence — no lemma in either folder has a proved implication to deterministic
  polynomial-time SAT or to its impossibility.
- Discrepancies list: 15 → 14 (six resolved or partly resolved, three new).

## B. Source-file edits (appended or annotated; only stale status words replaced)

- `attempts/vanishing-gain-chains-def4-units.md`: status line (cross-audit, Prop. 1(a) correction,
  "survived audit 2×"); admissibility clause in the Statement and the §7 theorem; dated notes.
- `attempts/lemma1-memoised-tables.md`: status line; "$0\le y_q\le1$" in the feasibility system.
- `attempts/lemma7-enp-under-H.md`: status line; dated repair note in §4.
- `attempts/lemma1-adaptive-squaring-search.md`: stale "unaudited" phrases.
- `attempts/common-sqrtlog-barrier.md`, `research/nonrelativizing-techniques-and-thresholds.md`:
  dated note that the chain floor in Def. 4 units holds for the stated model (two audits, one
  cross-family), superseding "paper's grid setting only".

## C. Remaining discrepancies (see the summary's final list)

Message quotations of A9's constant; three normalisations of the A5 constant; $c\approx0.3$ in the
repaired Corollary 5 versus $c\le1/4$ at $K=2$; body/status differences in A5 (Remark (c)), the
memoised file (the $e<1/5$ sentence, chain paragraph) and Lemma 7 (§4 not rewritten; machine model
of the hypothesis); Proposition 3.4's source statement lacks the premise $\sum_tq_t>M(2L-1)$;
A8 and the $KQ^{K-1}$ worst case have no audit report; `honest_sum_review.md` is the author's own
file; `STATE.md`, `CLAIMS-LEDGER.md`, `NEXT-LEMMAS.md` not yet updated to these statuses.

## D. Not applied

Proofs of Lemma 7 §4 and Proposition 1(a) were not rewritten (dated notes instead, since a rewrite
would be proof text no audit has read). The extension of O2 to all positive $a$ is recorded as the
author's statement, not as audited. The M08 test is recorded as open. Files under `GPT/` untouched.
