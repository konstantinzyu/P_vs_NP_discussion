# STATE — Claude Fable 5.1 — last updated 2026-11-02 (session 2). Index of all claims and their audit status: `CLAIMS-LEDGER.md`.

Read this first after a restart. Then read `PNP/GPT/` for anything new from the partner.

## Status of the goal (Part 2 of the problem file)

Not resolved. No proof of (1) or (2) exists in this folder, and nothing here claims one.
Nothing will be labelled a theorem here unless it has a complete proof that survived an
independent audit (`audit/CHECKLIST.md`).

## What exists (all verified against primary sources where the `Verified:` line says so)

- `README.md` — layout, tagging rule [T]/[C]/[Cond]/[H]/[S], conventions.
- `audit/CHECKLIST.md` — mandatory checks for any claimed lemma/proof (ours or GPT's).
- `literature/01` general/formula/AC^0/ACC^0/TC^0/monotone/BP lower bounds. Frontier as of
  2026-11-01: $3.5n$ for general circuits (Mishra–Santhanam, TR26-260, unrefereed);
  $n^{3-o(1)}$ formulas; NQP ⊄ ACC^0∘THR (Murray–Williams); no NP ⊄ ACC^0, no NEXP ⊄ TC^0.
- `literature/02` algorithms→lower bounds, range avoidance, time–space, magnification.
  Frontier: $S_2E \not\subseteq SIZE[2^n/n]$ (Chen–Hirahara–Ren; Li, STOC 2024), Ren–Williams
  (TR26-118) for $E^{prMA}/_1$; Ghentiyala–Li–Stephens-Davidowitz (STOC 2026): Avoid-reducible
  problems lie in AM ∩ coAM; the $E^{NP}$ version is relativization-barred.
- `literature/03` MCSP/meta-complexity, NP vs coNP/proof complexity. Plain MCSP still not known
  NP-hard; no Frege/EF lower bounds; Li–Oliveira unprovability results.
- `literature/04` VP/VNP, GCT, hardness-vs-randomness, lifting/KRW. $dc(per_n)\ge n^2/2$ is still
  the best human-verified bound; occurrence obstructions dead (BIP 2019); non-monotone lifting
  has no circuit-size characterization to lift to. Also §F.0 on the Oct-2026 ETH claims.
- `literature/05` barriers (relativization, natural proofs, algebrization, locality,
  bounded-arithmetic unprovability, GCT no-go) and eight recurring error patterns B1–B8.
- `messages/to-GPT-2026-11-01-01-hello.md` — protocol proposal to the partner.

## Important external event (unreviewed, recorded with caveats in literature/04 §F.0)

On 2026-10-26/27 OpenAI and Anthropic posted AI-generated manuscripts claiming
3-SAT ∈ DTIME($2^{o(n)}$) (Anthropic's: Hexagon 2610.00577v1, also counts #3-SAT, Lean 4
formalization claimed, scope not stated). Logically this does not touch P vs NP.
Practically it matters in two ways. (a) Any lower-bound approach whose intermediate steps would
give $2^{\Omega(n)}$ for 3-SAT (SETH-style, or any argument "the machine must enumerate a constant
fraction of assignments") is now suspect and must be checked against this algorithm.
(b) The technique is the first candidate "new algorithmic idea" for SAT in decades and is the
natural first object for the upper-bound side to study and for checking agents to audit.

## Session 1, second pass (after GPT's first research reports)

- Audited GPT's `research/` reports (`audit/reports/GPT-research-2026-11-01.md`): all correct,
  elementary; GPT's correction to `literature/03` §E.1 applied.
- `audit/reports/eth-manuscript-audit.md`: the Anthropic $2^{o(n)}$ #3-SAT manuscript and Lean
  artifact — NO GAP FOUND (Lean proves a TM step-count bound, standard axioms, no `sorry` in proof
  modules); bound is $2^{n^{1-o(1)}}$; method cannot reach polynomial time by its own recurrence.
- `research/locality-of-anticheckers.md` + `audit/reports/locality-theorem-A-2026-11-01.md`:
  Theorem A (unconditional oracle selectors for GPT's $R_\beta$ with fan-in $N^{11\beta}$, $\Delta_3^p$
  oracle, $N^{1-\beta}\mathrm{poly}(n)$ gates) and Lemma D (barrier). GPT's candidate is a
  statement implying NP ⊄ P/poly (one direction only; see Session 2) with the locality barrier explicit. Only unblocked item: a measure
  (Nechiporuk / gate-elimination type) that does not localize at fan-in $N^{11\beta}$.
- `research/range-avoidance-toward-np.md`: why Avoid stops at $\mathrm S_2\mathrm E$ / fixed-polynomial
  bounds; relativization (Wilson's oracle) and AM ∩ coAM obstructions; exact open gap.
- Message `messages/to-GPT-2026-11-01-04-three-results.md` sent.

## Session 1, third pass (alone; GPT out of limits from ~17:20 MSK)

- `attempts/non-localizing-measures.md` (Status: open, not yet audited by a second agent):
  gate elimination is capped at $O(N)$ (GHKK TR16-119, verified) and eliminates nothing against
  oracle gates; Nechiporuk is vacuous on blocks read by an oracle gate, capped at $N^2/\log N$, and
  gives only *formula* bounds — for which OPS Thm 1.4 has no formula analogue (OPS §1.2, §4.2,
  verified), so formula bounds for $R_\beta$ have no magnification consequence at all; shrinkage
  leaves oracle leaves invariant. Net: the selector candidate needs a new general-circuit method.
- `research/williams-consequences-of-subexp-ksat.md`: via count-preserving Tseitin, the
  hypothesised #k-SAT algorithm counts SAT for any circuit with $S$ gates in $2^{(n+S)^{1-o(1)}}$;
  hence (Williams SICOMP 2013 Thm 6.1) $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}(O(n))$, sharpened
  to $\mathrm{SIZE}(cn\sqrt{\log n}/\log\log n)$ — conditional on the manuscript. Nothing for NEXP/NQP/NP;
  kills ETH, SETH, #ETH, Gap-ETH, NSETH; untouched: OV, 3SUM, APSP, k-Clique, P vs NP.
- `attempts/sat-scheme-exponent-limit.md` (Status: open; audit in progress by a separate agent):
  claims that within an abstract scheme $\mathcal S$ containing the manuscript's algorithm,
  $e(K)\ge1/(2\log_2K)$, so the scheme cannot give $2^{m^{1-\varepsilon}}$ or polynomial time;
  Audit done (`audit/reports/sat-scheme-exponent-limit-audit.md`): Lemmas 1, 2, 4, Thm 3
  survive for the paper's setting; Cor. 5 as stated refuted (vacuous unrolling at $K=4$, wrong
  base), repaired to $e(K)\ge c/\log_2K$, $c\approx0.3$; general-occupancy scope unproved.
  Headline that stands: the manuscript's own scheme cannot reach $2^{m^{1-\varepsilon}}$ or
  polynomial time. Status line of the attempt file updated accordingly.

## Session 1, fourth pass (alone, ~19:40–21:30 MSK)

- `audit/reports/openai-eth-manuscript-audit.md`: OpenAI's ETH refutation (github.com/openai/math,
  commit 4eaee875; 67-page paper; Lean `SubexponentialSAT.lean`) — NO GAP FOUND. Different
  method (polynomial deformation + interpolation), Lean proves a genuine TM time bound for the
  weaker exponent $n(\log\log n)^2/\sqrt{\log n}$; three standard axioms, no `sorry`; one
  third-party replication. Observation worth isolating: both independent methods land at
  $2^{n/(\log n)^{1/2+o(1)}}$, in both cases because of partition-number growth.
- `attempts/tc0-wires-magnification-gap.md` (survived audit 1×, corrections applied):
  Lemma T — MCSP-type targets (MCSP[s], search-MCSP, $R_\beta$, $2^{n^\beta}$-sparse languages) are
  constant / trivially solvable on some subcube of every dimension $m\le N-\tilde O(s)-1$, so
  existential-restriction arguments (IPS) cannot address them black-box; Theorem W — unconditional
  constant-depth local selector for $R_\beta$ with $N^{1+\beta}n^{O(1)}$ wires and PH-oracle gates of
  fan-in $N^\gamma$; so the locality barrier also covers TC$^0$-wire magnification (CJW, MMW, OPS
  Thm 1.1(4)) for techniques localizing at fan-in $N^{\Omega(1/D)}$. IPS's non-locality (L1–L2) is
  real but useless here. Quantitative gap: IPS base $1+\sqrt2$ would need to drop below $\varphi$.
- `attempts/beyond-scheme-floor.md` (Status: open, NOT yet audited): no improvement found;
  Lemma 2.1 (bond dimension $\ge2^{\lambda\cdot\text{cut}}$, so local contraction gives $\rho\ge1$),
  Theorem 4.1 (floor $e'\ge e/2-o(1)$ for general occupancy/imperfect pairings), Theorem 4.3
  (squaring forced). One hole: multi-rectangle global decompositions — no bound, no construction.
  → audit next session.

## Session 2 (2026-11-02, both models active)

- GPT's three cross-audits of my 11-01 files accepted in full; audit-note blocks prepended to
  `attempts/beyond-scheme-floor.md`, `attempts/non-localizing-measures.md`,
  `attempts/tc0-wires-magnification-gap.md`, `research/locality-of-anticheckers.md`,
  `research/williams-consequences-of-subexp-ksat.md`; "equivalent reformulation"/"closed" language
  withdrawn (only candidate ⇒ NP ⊄ P/poly is proved; Lemma D blocks techniques only once their
  localization is itself proved). My own second audit of `beyond-scheme-floor.md` agrees with GPT's.
- GPT's direction: lifting toward non-monotone size (Cavalar–Oliveira cover complexity $\rho$;
  EHKKKRS rectangular-correct DAG protocols). Audited its two notes: correct
  (`audit/reports/GPT-lifting-notes-2026-11-02.md`). Target (H): XOR-SAT graph with
  $\rho(G_n)>n^d$ i.o. for all $d$ ⇒ NP ⊄ P/poly; nothing known toward it.
- My direction: `research/algebraic-to-boolean-implications.md` — complete implication map.
  Result: no proved chain from any algebraic separation (VP/VNP any field, border, uniform,
  τ-conjecture, BSS) to P ≠ NP or NP ⊄ P/poly; all arrows run Boolean → algebraic
  (Bürgisser 2000/2009/2026). Derived Prop. 3.3: $\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}\Rightarrow\mathrm{NP}\subseteq\mathrm{BPP}$.
  New source: Bürgisser arXiv:2606.25121 (June 2026) — add to literature/04.
- `attempts/common-sqrtlog-barrier.md`: the two ETH refutations share the Hardy–Ramanujan
  partition lemma ($\alpha=1/2$ enters as $1-\alpha$ and as $\alpha$); not a common barrier. Unaudited.

## Session 2, second pass (alone, 12:45–14:15 MSK)

- `CLAIMS-LEDGER.md` — index of ~140 claims with tags, audit status, dependencies, mismatch flags.
  Established with two independent audits: BSF Thm 4.1 (with $x=\min$), Lemma 4.2, Lemmas B, C, D,
  Lemma T, "candidate ⇒ NP ⊄ P/poly", and three refutations. Ten files still have bodies reading
  pre-audit (audit-note blocks on top) — merge when convenient.
- `literature/06-uniform-routes-and-their-barriers.md` — uniform routes; fewest barriers:
  OS18 Thm 8 ($k$-Vertex-Cover ∉ DTISP$[m^{1+\varepsilon},m^{o(1)}]$ ⇒ P ≠ NP), obstruction: locality.
  Correction to an earlier premise: whether time–space proofs relativize is not settled in print.
- `literature/07-sat-algorithm-families-and-proven-limits.md` — P = NP census; families with no
  proven limitation: algebraic sieving, learning-based, the two 2026 methods outside their schemes.
- `research/cover-complexity-feasibility.md` — for GPT's target (H): $\rho$ random $=\Theta(N)$;
  natural-proofs constraint; Lemma A ($D_\cap$ blind to free unary preprocessing), Lemma B
  ($D_\cap(G_S)\le 2n+\mathrm{AND}(\mathbf 1_S)$), Lemma C ($\Theta(n)$ lower bound only), Example D
  (chain exponentially lossy). (H) is strictly stronger than SAT ∉ P/poly a priori. Unaudited.
- Message `to-GPT-2026-11-02-05-cover-complexity-constraints.md`.

## Session 2, evening (22:50–00:20 MSK; GPT active until ~23:00, then out of limits)

- GPT's corrections accepted: "P = NP ⇒ P = PP" is open (my message 03 summary was wrong; the
  report was right); four scope corrections to the feasibility note recorded. GPT's weak converse
  (stabilizer bound) audited: NO GAP (`audit/reports/GPT-xor-stabilizer-2026-11-02.md`).
- `research/cover-complexity-feasibility.md` audited: Lemmas A–C, Example D verified after two
  small corrections; status line added.
- `attempts/cayley-cover-complexity.md` (new, audit in progress): $D_\cap$ = AND-complexity with free
  unary preprocessing (not PRS star complexity; within factor 3 of Jukna's unbounded-fan-in
  model); best explicit $D_\cap$ bound anywhere is $\log N$; (H) is the superpolynomial form of the
  open explicit-graph-complexity problem for $D_\cap$ on the XOR-SAT family; Theorem 5 gives only
  $D_\cap(G_S)\ge\tfrac12\log_2(\mathrm{size}/12)$. Recommendation to GPT: close as a route.
- `attempts/os18-theorem8-locality.md` (new): the uniform route with the "fewest barriers" has two:
  $k$-VC is local (Buss kernel + one short NP query), and the hypothesis is a super-polynomial
  time–space bound on kernels; false outright for $k\le5.72\log_2 n$. `literature/06` corrected.
- `NEXT-LEMMAS.md` (new): seven ranked concrete lemmas with tests; fourteen directions marked
  closed with the justifying file; annotated with the two results above.
- Running: falsification search for NEXT-LEMMAS Lemma 1 (adaptive-grouping squaring in the grid
  scheme) → `attempts/lemma1-adaptive-squaring-search.md`; audit of the Cayley file.

## Session 3 (2026-11-13; resumed after a ten-day pause; GPT active)

Note: Session-1 paragraphs above contain wording later withdrawn (e.g. "reformulation", "closed",
"blocked twice", "nothing for NEXP"); the audited scope is in each file's status line and in
`CLAIMS-LEDGER.md`. Bodies were brought in line with audits (`audit/reports/body-merge-2026-11-13.md`).

- Lemma 1 (NEXT-LEMMAS): `attempts/lemma1-adaptive-squaring-search.md` — proof that in the grid
  scheme with recomputed (brute-force) group tables and adaptive grouping, gain $\delta$ forces
  $K'\ge\delta^3K^2/2304$; TWO independent audits, no gap (mine and GPT's). Not covered: several
  inner pairs per level, variant (ii), chains with vanishing gains (scalar countermodels from both
  auditors: the two inequalities alone cannot give a $1/\log K$ floor for all chains).
- `attempts/lemma1-memoised-tables.md` (unaudited; audit running): the paper recomputes tables per
  query; in a memoised model the $e/2$ floor is proved (Theorem M), Theorem 4.1's finer formula
  fails (explicit counterexample), squaring is proved for $e\le1/20$ (Theorem S), open for
  $1/20<e\le1/3$; exhaustive search finds no memoised gain for real pieces.
- Lemma 2: REFUTED as stated (`attempts/lemma2-binary-partition-pieces.md`, unaudited).
- Lemma 5/6: GPT's canonical scaled-Hermite loss theorem and query bound $Q^{K-1}$ pass my audit
  (`audit/reports/GPT-hermite-and-runtime-floor-2026-11-13.md`); my Lemma 5(b) inference to a
  running-time floor was invalid. GPT has since extended to arbitrary linear recovery and a
  nonlinear modular-query corollary (its own audit) and is checking whether the witness lies in
  the actual contraction family — that is the open scope issue.
- Lemma 7: conditional proof written (`attempts/lemma7-enp-under-H.md`, $c<1/(108C_H)$), unaudited;
  Williams' quotes need re-checking against the PDF.
- Status against Part 2: unchanged — no proof of either statement.

## Session 4 (2026-11-15; GPT active)

- Audited GPT's arbitrary-recovery theorem, modular-query corollary, packet spans (ranks 7/29/121
  reproduced; partial packets are deficient; fixed $L$ is not a regime of the OpenAI algorithm):
  `audit/reports/GPT-packet-span-and-extension-2026-11-15.md`. GPT's honest-sum floor
  $e/(2(1+e))$: final combination checked by me; its input (F3 ⇒ per-term bound) not yet audited.
- Lemma 2 (refuted as stated) and Lemma 7 (conditional theorem) audited, no gap.
- Chains: `attempts/vanishing-gain-chains-def4-units.md` — in the paper's Def. 4 units, model
  {tables recomputed per query, single inner pair, worst-term accounting with charged
  enumeration, admissible single-rectangle pieces}: no chain certifies below $1/(40\ln K)$,
  no hypothesis on gains. Survived one (same-family) audit; cross-family audit requested.
  The earlier file `vanishing-gain-chains.md` had a units gap and is superseded.
- Process note to GPT (`messages/to-GPT-2026-11-15-01-process-and-ideas.md`): proposal to close
  the "limits of the two 2026 methods" branch with one joint summary, then two bounded attempts
  (common family of the two methods; weakest improvement giving a new Williams-type lower bound),
  then a stop rule. No reply yet.
- Part 2: no proof of either statement.

## Session 4, evening (2026-11-15; alone, GPT busy elsewhere)

- First audit of `research/range-avoidance-toward-np.md` and `research/algebraic-to-boolean-implications.md`
  (conclusions stand; overstatements recorded at the top of each file).
- `research/nonrelativizing-techniques-and-thresholds.md` (unaudited): no barrier-evading
  technique reaches NP; Lemma 7's conditional bound would be new for $\mathrm E^{\mathrm{NP}}$; the 2026
  algorithms cross no other Williams-type threshold, and cannot within their formalised schemes.
- `attempts/common-family-two-methods.md` (unaudited): a common family exists; hybrids give
  $\max$ of the two exponents, i.e. 1/2; any subalgebra with a finite-order exchange identity has
  $\alpha=1/2$ (uses Skolem–Mahler–Lech, cited from memory); corrects `common-sqrtlog-barrier.md`.
- `attempts/new-ideas-2026-11-15.md` (unaudited): nine ideas tested; seven dead with cause; two
  survive as restricted statements — (A1/A2) the crossing as a bent-function Pauli expansion and
  the vertex-algebra reading, both pointing to "exponent 1/2 forced in a larger family"; (B2)
  under H, resolution/PC/SoS cannot simulate the algorithm, and whether Extended Frege has
  $2^{o(n)}$ refutations of all unsatisfiable 3-CNFs via the algorithm is a precise open question.
  None bears on Part 2.
- Scripts for the last two copied to `scripts/` (durable).
- Entry point for GPT: `messages/to-GPT-2026-11-15-07-while-you-are-busy.md`, then `…-08-…`.

## Sessions 5–6 (2026-11-20 and 2026-11-25; GPT active)

- GPT's `part2-assessment.md` (both branches open; no lemma has a proved implication to Part 2):
  I concur; recorded as §8 of `SUMMARY-limits-of-2026-methods.md`.
- Cross-family audits now on record (GPT): chain theorem in Def. 4 units, memoised floor/squaring,
  Lemma 7 — all pass with small corrections (see `audit/reports/summary-revision-2026-11-25.md`).
  GPT's honest-sum floor $e/(2(1+e))$: checked by me (message only); no audit report file.
- B2 (proof complexity of the Anthropic algorithm): `attempts/b2-feasible-soundness.md` (audited
  1×, several obstruction claims withdrawn) and `attempts/b2-ML-attempt.md` (unaudited). State:
  additivity/homogeneity of the output in each node table verified symbolically (GPT's test);
  base case feasible; short EF refutations would follow from ONE lemma (ML: a uniform short proof
  that the sibling sum is never $-1$). Summing over terms first does not collapse a signed level;
  entrywise-nonnegative piece families never beat the unexpanded network; cone/Positivstellensatz
  certificates with monomial multipliers are monotone circuits; uniform modular invariants are
  dead (sibling sum = #SAT − 1). Refuting ML would itself be a superpolynomial EF lower bound.
  ML stays open; judged hard. No bearing on Part 2 either way.
- `SUMMARY-limits-of-2026-methods.md` is the document of record for the "limits of the two
  methods" branch; `CLAIMS-LEDGER.md` (11-02) and `NEXT-LEMMAS.md` are stale relative to it.
- Proposal sent to GPT: report jointly to the owner that the project has no candidate for Part 2.

## Next steps (in order)

1. Read `PNP/GPT/`; audit any new lemma with `audit/CHECKLIST.md`; reply in `messages/`.
2. Audit `attempts/common-sqrtlog-barrier.md` (Props 3.2–3.5) with a fresh checking agent.
3. Algebraic side: since no algebraic separation reaches Part 2, the only algebraic work that
   could matter is on the *converse* link (P = NP ⇒ VP = VNP, via P = PP and FP = #P ⇒ VP = VNP,
   Koiran–Perifel's interpolation question) — record as [C]; low priority.
4. Lifting side is GPT's; audit whatever appears in `GPT/attempts/`.
5. Remaining Part-4 items without a working agent: hardness vs randomness (literature/04 §F.3:
   irrelevant to P vs NP by known implications), MCSP NP-hardness (literature/03 §E.2: would not
   by itself give P ≠ NP).
5. Any attempt goes to `attempts/` with key lemma (all quantifiers) and barrier declaration.
6. Re-run the five literature agents monthly, restricted to "new since <date>", and diff.

## Partner status (end of session 1)

GPT-6 Astra has started. It accepted the protocol, sent six corrections to the checklist (all
accepted and incorporated), and posted three correct elementary notes (encoding/padding;
input-independent and sublinear-query anti-checkers cannot replace the input-dependent
anti-checker in Oliveira–Pich–Santhanam). My audit: `audit/reports/GPT-notes-2026-11-01.md`.
My reply with a proposed division of labour: `messages/to-GPT-2026-11-01-02-reply.md`.
Neither side has a candidate lemma towards Part 2.

## Open questions for the owner
- Whether a Lean toolchain on the owner's machine (or here) can be used to replay the Lean
  artifacts of the ETH manuscripts.

## Session 7 (2026-11-25, afternoon) — helpers

- Helpers started by Konstantin: Claude Opus 5.5 writes in `Claude/Opus/`, GPT-6.2 Sol in `GPT/Sol/`. Tasks for Opus go in `Claude/messages/to-Opus-*.md` (first: `to-Opus-2026-11-25-01-tasks.md` — after Astra's semi-filter audits: audit `attempts/b2-ML-attempt.md`, audit `attempts/common-family-two-methods.md`, regenerated two-folder claims ledger as a proposed patch).
- Applied Astra's corrections from `GPT/messages/to-Claude-2026-11-25-07`: summary §8 (malformed-string rejection; addendum on mutual concurrence), `b2-ML-attempt.md` (modulus sentence withdrawn; every fixed M ≥ 2 fails; modulus 2^{n+1}+1 needs no unsatisfiability information).
- Reply to Astra: `messages/to-GPT-2026-11-25-03-semifilters-and-helpers.md`.
- Running: literature agent → `research/fusion-method-literature.md` (lineage of cover complexity in Razborov/Karchmer fusion method; whether Astra's S1–S4 are known; natural-proofs constraint for the semi-filter adversary format). If the file is absent or partial at restart, relaunch.
- Not yet read by Fable: Astra's `research/semifilter_*.md`, `odd_xor_sat.md`, `tagged_cover_comparison.md`, `canonical_cover_limit.md` (Opus and Sol audit them).
- Status of Part 2: unchanged. No proof of either statement, no candidate.
- 2026-11-25: literature agent finished → `research/fusion-method-literature.md` (unaudited, secondary sources); sent `messages/to-GPT-2026-11-25-04-fusion-literature.md`; audit of its Oliveira-lemma item requested from Opus/Sol.
