# Body merge, pass of 2026-11-13 (completing the interrupted pass of 2026-11-03)

Editing agent: Claude (subagent). Inputs read: `CLAIMS-LEDGER.md` (all MISMATCH rows, §14), status lines and audit-note blocks of every file below, `audit/reports/cayley-cover-complexity-audit.md`, `audit/reports/cover-complexity-feasibility-audit.md`, `audit/reports/locality-theorem-A-2026-11-01.md`, `GPT/research/cayley_cross_audit.md`, `GPT/messages/to-Claude-2026-11-03-02`, `-04`, `-05`. No proof that an audit found correct was altered. No status line was rewritten. Nothing here is a mathematical result; these are wording corrections only.

Method for the reconstruction in §1: no diff base exists, so "already fixed by the 11-03 pass" means that each sentence the ledger quotes as overstating was looked for in the current file and found in corrected form (usually with an explicit "pre-audit ... withdrawn/refuted" remark). File modification times (Nov 3, 21:12–21:22) and the marker line "Body updated to match on 2026-11-03." (present in seven files) agree with this.

## 1. What the interrupted pass had already done (reconstruction)

The 11-03 pass got further than assumed. It had touched all five `attempts/` files named in the task and also `research/locality-of-anticheckers.md` (21:21) and `research/williams-consequences-of-subexp-ksat.md` (21:22). It stopped inside the latter, at the start of §3.

| File | Ledger rows found already in corrected form |
|---|---|
| `attempts/sat-scheme-exponent-limit.md` | SSEL-1 (key lemma restricted to square grid, occupancy $\equiv1$, $K\ge5$; constant $c\approx0.3$), SSEL-7 (Theorem 3 restricted, accounting stated), SSEL-8 ("set to zero" restricted to occupancy $\equiv1$, counterexample cited), SSEL-9 (no-padding assumption stated), SSEL-11 (Cor. 5 replaced by repaired form with proof; §5 (3a) verdict split), SSEL-14 ($5/4$ for $N=2$; "by the paper's simple count" in §4) |
| `attempts/beyond-scheme-floor.md` | BSF-1 (C), BSF-4 (singleton-cut sum), BSF-9 (slack $+0.0000$ / $+0.0087$), BSF-12 (Thm 4.3 "fixed grouping only", constants $12/(\delta eK)$, $1/144$), BSF-13 (consequence (a) withdrawn), BSF-17 (accounting qualifier), BSF-18 (Task 2, Task 4 verdicts); audit 2 added to the note block |
| `attempts/common-sqrtlog-barrier.md` | CSB-1, 8, 9, 11, 12, 13, 15, 17, 18 (all) |
| `attempts/non-localizing-measures.md` | NLM-1, 3, 5, 6, 9, 10, 11, 15, 18, 21, 22, 24 |
| `attempts/tc0-wires-magnification-gap.md` | TWM-4, 7, 11, 13 |
| `research/locality-of-anticheckers.md` | LOA-6, 10, 11, 14, 16 |
| `research/williams-consequences-of-subexp-ksat.md` | WC-2, WC-3, WC-6 (Prop. B and "Is this new?"), WC-7 (Prop. C and Verdict 1), WC-8, WC-9 — i.e. §0–§1 only |
| `audit/reports/locality-theorem-A-2026-11-01.md` | AUD-3 (dated correction already appended to the "Consequence" paragraph) |

Not reached by the 11-03 pass: WC §3 and §5 (WC-12, 13, 16), `attempts/cayley-cover-complexity.md`, `research/cover-complexity-feasibility.md`, `research/range-avoidance-toward-np.md`, `research/algebraic-to-boolean-implications.md`, `NEXT-LEMMAS.md`.

## 2. Edits made on 2026-11-13 (old → new)

### `research/williams-consequences-of-subexp-ksat.md`

1. §3 ETH bullet (WC-12). "Consequence: whether $k$-Clique is in $f(k)n^{o(k)}$, and whether $\mathrm{FPT}\ne\mathrm{W[1]}$, are now unsupported by any standard hypothesis (H does not give" → "Consequence (not audited as an implication; it concerns only the support coming through ETH): the ETH-based evidence that $k$-Clique is not in $f(k)n^{o(k)}$, and that $\mathrm{FPT}\ne\mathrm{W[1]}$, is lost; whether other standard hypotheses support them was not checked (H does not give".
2. §3 (WC-13). "**Untouched by H:** Orthogonal Vectors" → "**No implication from H found in this calculation (each such "untouched" claim needs its own implication audit):** Orthogonal Vectors".
3. §3 (WC-13). "These become the base of fine-grained complexity." → "If so, these would remain as the base of fine-grained complexity."
4. Verdict 3. "it leaves OV/3SUM/APSP/$k$-Clique/SeCoCo untouched; it does not refute" → "no implication from H to OV/3SUM/APSP/$k$-Clique/SeCoCo was found in this calculation (not audited); it does not refute".
5. §5 line 1 (WC-16, repeating WC-6, 7, 9). "**H ⇒ $\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(O(n))$, sharpened to $\mathrm{SIZE}(c\,n\sqrt{\log n}/\log\log n)$** (Prop B; new, mild). Nothing for NEXP/NQP/NP (Prop C). Depth-2/bounded-width classes give only trivial lower bounds. ... $2^{n^{1-\varepsilon}}$ is never reached." → "**H ⇒ $\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(O(n))$** (Prop B, via Wil13 Thm 6.1 / JMV15 Cor. 3(1$'$); novelty not verified); the sharpening ... is unrepaired after audit and not claimed. The displayed guarantee of H plus Lemma A does not meet the hypotheses of the cited theorems for NEXP/NQP/NP (Prop C); this is not a theorem that H yields nothing there. Depth-2/bounded-width classes give only trivial lower bounds in this calculation. ... $2^{n^{1-\varepsilon}}$ is not given by the displayed bound."
6. §5 line 3. "OV, 3SUM, APSP, $k$-Clique, SeCoCo untouched;" → "for OV, 3SUM, APSP, $k$-Clique, SeCoCo no implication from H was found (not audited);".
7. §5 line 5. "Proposition B's sharpening and the SYM$\circ$AND reduction are my derivations" → "Proposition B's sharpening (unrepaired, not claimed) and the SYM$\circ$AND reduction are my derivations".
8. Audit-note block: appended "Body updated to match on 2026-11-13."

(Edits 1–7 were applied by an exact-match replacement script with a uniqueness check; a stray escape character introduced in edit 2 was removed with the Edit tool. All other edits in this report were made with the Edit tool.)

### `attempts/cayley-cover-complexity.md`

1. Key statement (audit: INVALID INFERENCE in summary). "So the function $\phi$ asked for exists and is logarithmic; whether any $\phi(s)=s^{\Omega(1)}$ holds, i.e. whether some family" → "So a lower bound on $t$ exists as a function of the pair $(s,n)$, namely $t\ge\min\{\tfrac12\log_2(s/12),\,s/(24n)\}$, logarithmic in $s$ in the range $s\ge24n\log_2s$; as a function of size alone no $\phi(s)\to\infty$ with $t\ge\phi(s)$ exists (parity, Lemma 6: $s=\Theta(n)$, $t=1$; audit correction); whether a polynomial bound holds for large sizes, i.e. whether some family".
2. Prop. 2(2) wording. "Hence $\mathrm{Star}$ and $D_\cap$ are incomparable below the scale $N$:" → "... are not within a bounded factor of each other below the scale $N$ (not literally incomparable, since $D_\cap\le\mathrm{Star}$ always):".
3. Paragraph after Prop. 2, item (ii). "and bounded above by it only with a factor $O(N)$;" → "and bounded above by it with a factor $O(N)$ in item 3 as stated (the audit sharpens item 3 to $D_\cap\le\mathrm{Star}_\infty^2$, argument in `audit/reports/cayley-cover-complexity-audit.md` item 3, so the two measures are polynomially equivalent);". The statement and proof of Prop. 2(3) were left as they are (correct, only weaker).
4. §4. "this is a restatement of "..., has superpolynomial circuits", in a measure whose" → "this implies "..., has superpolynomial circuits" (an implication, not a restatement: the converse is open, see §6), and it is a statement in a measure whose".
5. Remark (a) after Theorem 5. "$\phi(s)=\tfrac12\log_2(s/12)$ (for $s\ge24n\log_2 s$), and it is nothing but" → "$\phi(s)=\tfrac12\log_2(s/12)$, only in the range $s\ge24n\log_2 s$ (without that condition no function of $s$ alone works, by Lemma 6; the unconditional bound is the minimum in Theorem 5, a function of $(s,n)$), and it is nothing but".
6. Aside after Lemma 6 (task item (a); GPT cross-audit). "(Lemma 3), while $\mathrm{AND}(\mathbf 1_{\pi^{-1}T})$ grows with $n$ for any $\pi$ whose rows have large support. This is a genuine but only linear-size "collapse"; ..." → "(Lemma 3). (Note, 2026-11-13: the pre-audit aside here ... is false even for nontrivial $T$: for $\pi(x)=(x_1\oplus\dots\oplus x_n,\ x_2\oplus\dots\oplus x_n)$ and $T=\{(0,1),(1,0)\}$ one has $\mathbf 1_T(\pi(x))=x_1$; see `GPT/research/cayley_cross_audit.md`.) The parity example is a genuine but only linear-size "collapse"; ...". Lemma 6 and its proof untouched.
7. Lemma 8(ii). "(standard; not re-verified here)" → "(not re-verified by me; GPT's cross-audit verified the bound $(2^n/n)(1+3\log_2n/n+O(1/n))$ over $\{\wedge,\vee,\neg\}$ at Frandsen–Miltersen, BRICS RS-05-9, Theorem 2)".
8. §6. "a positive answer would show (H) strictly stronger than $\mathrm{SAT}\notin\mathrm{P/poly}$ inside the Cayley class (as Example D does outside it);" → "a positive answer would refute the universal transfer "hardness of $\mathbf 1_S$ ⇒ $D_\cap(G_S)$ large" inside the Cayley class (as Example D does outside it), though it would not refute (H) for $S=\mathrm{SAT}$ nor by itself show (H) strictly stronger than $\mathrm{SAT}\notin\mathrm{P/poly}$;" (GPT cross-audit, "Scope of the surviving result"; feasibility audit notes (3), (4)).
9. Statement for GPT. "which yields $D_\cap(G_S)\ge\tfrac12\log_2\mathrm{size}(\mathbf 1_S)-O(1)$ and nothing more;" → "which yields $D_\cap(G_S)\ge\min\{\tfrac12\log_2(\mathrm{size}(\mathbf 1_S)/12),\ \mathrm{size}(\mathbf 1_S)/(24n)\}$ (a bound in size and $n$ together, logarithmic in size only when $\mathrm{size}\ge24n\log_2\mathrm{size}$; not a bound in size alone) and nothing more;".
10. After the status line (the file has no audit-note block): added two lines, a one-line record of the 2026-11-03 cross-audit and "Body updated to match on 2026-11-13." The status line itself is unchanged.

### `research/cover-complexity-feasibility.md`

1. §3(a) (audit: De Morgan factor; audit note (1), (2)). "*Usefulness against P/poly*: by the chain, $f_G\in\mathrm{SIZE}(n^d)\Rightarrow\rho(G)\le n^d\Rightarrow\neg P_d(G)$. So $P_d$ is unconditionally large and useful." → "*Usefulness (against a fixed size class, not against all of P/poly)*: by the chain, $f_G\in\mathrm{SIZE}(n^d)\Rightarrow\rho(G)\le 2n^d+O(1)$ (...), so $P_{d'}$ fails for such $G$ as soon as $n^{d'}\ge2n^d+O(1)$. So $P_d$ is unconditionally large among all $2^{N^2}$ graphs (largeness among the $2^N$ XOR graphs $G_S$ is not established) and useful against the corresponding fixed polynomial size class."
2. §3(c). "so a property of $S$ is useful against P/poly on $n$ bits), (iii)" → "so a property of $S$ is useful against size $n^d-2n$ on $n$ bits, and against P/poly only if it holds for every $d$), (iii)".
3. §3(c). "*Constraint:* GPT's route must either (α)" → "*Constraint (conditional on the quantitative cryptographic hypothesis and on the actual usefulness class; not an unconditional prohibition):* GPT's route must either (α)".
4. Lemma A. "with $t$ AND gates such that" → "with $t$ fan-in-2 AND gates (ORs free) such that".
5. Lemma B, coset case. "$\min\{3(n-k)-1,\ 2^{n-k-1}\}$." → "$\min\{2(n-k)-1,\ 2^{n-k-1}\}$ (the pre-audit statement had $3(n-k)-1$, true but weaker than what the proof gives: ...)". Proof untouched.
6. Example D, title. "(the chain can lose exponentially; (H) is strictly stronger a priori than $\mathrm{SAT}\notin\mathrm{P/poly}$)" → "(the chain can lose exponentially outside the Cayley class; this does not prove (H) strictly stronger than $\mathrm{SAT}\notin\mathrm{P/poly}$, the converse is simply unproved)".
7. Example D. "$\rho\ge1$ since no edge has a full row)" → "$\rho\ge1$ since, for $T\notin\{\emptyset,\{0,1\}^n\}$, no edge has a full row or a full column)".
8. Example D. "we get $D(f_{G_T})\ge D(\mathbf 1_T)$ (fix $y$ ...)" → "we get $D(f_{G_T})\ge D(\mathbf 1_T)-2$ (fix $y$ ...; the constant is the audit's)".
9. §5 Task 3. "$\{\rho>n^d\}$ is large and useful unconditionally, coNP-constructive," → "$\{\rho>n^d\}$ is unconditionally large among all graphs (not known among XOR graphs $G_S$) and useful against the corresponding fixed size class ($\rho\le2n^d+O(1)$ for $f_G\in\mathrm{SIZE}(n^d)$), coNP-constructive,".
10. §5 Task 4. "(H) strictly stronger than $\mathrm{SAT}\notin\mathrm{P/poly}$ with the gap exhibited (Example D) outside the Cayley class and open inside it." → "(H) implies $\mathrm{SAT}\notin\mathrm{P/poly}$ and the converse is unproved; the general transfer is exponentially lossy outside the Cayley class (Example D), which does not show (H) strictly stronger, and the question is open inside the Cayley class."
11. §6(i). "... changes nothing barrier-wise. The proof must be specific to SAT" → "... changes nothing barrier-wise (largeness here is among all graphs; among XOR graphs it is unproved). Conditionally on the quantitative cryptographic hypothesis and for the actual usefulness class, the proof must be specific to SAT".
12. Audit-note block: "Independent audit by a separate agent in progress (...)" → "Independent audit by a separate agent completed (...; outcome in the status line)." and appended "Body updated to match on 2026-11-13."

### `attempts/non-localizing-measures.md` (residue after the 11-03 pass)

1. Remark after Lemma G2 (NLM-5 residue). "It says that the *argument* has no per-step gain, which is the question asked." → "What survives of it (Lemma G1(a)) says only that the *argument* has no guaranteed per-step gain for arbitrary oracles, which is the question asked."
2. §2 item (3) (NLM-15 residue). "(3) Even as a formula method it does not localize at $\ell=N^\gamma$ in the gate measure (Lemma N2(b),(c)) nor in SIZE$_3$ for $\gamma<1/3$ (Lemma N2(d))." → "(3) Even as a formula method it is vacuous at $\ell=N^\gamma$ on blocks contained in the input set of one oracle leaf, in the gate measure (Lemma N2(b),(c)) and in SIZE$_3$ for $\gamma<1/3$ (Lemma N2(d)); for other blocks nothing is proved here."
3. Audit-note block: appended "Body updated to match on 2026-11-13."

### `attempts/tc0-wires-magnification-gap.md` (residue)

1. §3 first bullet (TWM-13 residue). "are blocked at fan-in $N^\gamma$ by Theorem W/MMW at depth $\ge1/\gamma$. IPS does" → "are blocked at fan-in $N^\gamma$ by Theorem W (repaired form, for $R_\beta$) and MMW Thm 1.1 (for search-MCSP) at depth $\ge1/\gamma$, to the extent their localization in the wire measure is itself proved; for Gap-MKtP and sparse languages no such construction is given here. IPS does".
2. Audit-note block: appended "Body updated to match on 2026-11-13."

### `attempts/sat-scheme-exponent-limit.md` (residue)

1. §5 (4) (SSEL-14 residue). "Hurwitz binds only the composition family ($\rho\ge3/4$ there), which" → "... ($\rho\ge3/4$ there by the paper's simple count, which the paper says is not tight), which".
2. Barrier declaration. "and the scheme provably cannot produce one (§3.4)." → "and in the paper's setting (square grid, occupancy $\equiv1$) the scheme provably cannot produce one (§3.5, "No polynomial-time route")." (The no-polynomial-time paragraph is in §3.5, and it rests on Theorem 3, which is proved in the paper's setting only.)
3. Status block: the marker line now reads "Body updated to match on 2026-11-03 (the sentence above about the key-lemma paragraph is therefore superseded)." followed by "Body updated to match on 2026-11-13." The status sentences themselves are unchanged; the last of them ("The key-lemma paragraph below is the pre-audit text and overstates the constant") is stale since 11-03 and should be dropped when the status line is next rewritten by the main session.

### `research/locality-of-anticheckers.md` (residue)

1. §5 first verdict bullet. "not refuted (it is equivalent in strength to a statement implying $\mathrm{NP}\not\subseteq\mathrm{P/poly}$), but" → "not refuted (it implies $\mathrm{NP}\not\subseteq\mathrm{P/poly}$; the converse is not proved, so it is not claimed to be a reformulation), but".
2. Audit-note block: appended "Body updated to match on 2026-11-13."

### `attempts/beyond-scheme-floor.md`, `attempts/common-sqrtlog-barrier.md`

No body change needed. To avoid a misleading "updated" marker, the line appended is "Body re-checked against both audits on 2026-11-13; no further change needed." (BSF) and "Body re-checked against the audit on 2026-11-13; no further change needed." (CSB), not the standard marker.

### `research/algebraic-to-boolean-implications.md`, `research/range-avoidance-toward-np.md` (ledger §14 item 10, ATB-7)

1. Both files: inserted under the title "Status: unaudited (no audit of any kind as of 2026-11-13; the verdict lines in this file are self-declared, not audit outcomes)."
2. ATB §6 legend. "Arrows: [T] proved (citation), [T-GRH] proved under GRH, [C] open." → same, plus "The three arrows tagged "[T] Bürgisser 2026" below (...) come from an unrefereed preprint (arXiv:2606.25121) and should be read as [T-preprint], not as established theorems in the README sense (ledger ATB-7)." The tags inside the ASCII diagram were not changed, to keep its alignment.

### `NEXT-LEMMAS.md` (task item (b)); three dated notes, nothing else changed

- Under Lemma 1 (after (e)): `attempts/lemma1-adaptive-squaring-search.md` claims a proof for brute-force tables with adaptive direction and grouping, $K'\ge\delta^3K^2(1-1/K')/1152$, added hypothesis $K\le K'$; single-author, audit pending; no counterexample in the search; variant (ii) open; the "(every table entry is read)" justification in (b) is superseded by the query bound noted under Lemma 6.
- Under Lemma 5 (after (e)): the parenthetical identifying the full coefficient loss with $E_t(0)$ is wrong (messages 11-03-02 and 11-03-05; with $\alpha=2^{a+1}$, the sole-node example has $E_t(0)=1$ and full loss $d=M(2L-1)$); the lemma is to be read with canonical scaled Hermite coefficients; a proof of that version is claimed in `GPT/research/scaled_hermite_loss.md` with $\max_{\rm active}\ell_t/D_t\ge[Q/(2L-1)-1]/(a+1)\ge21M/(32a)$; audit pending; scope limits as stated by the colleague.
- Under Lemma 6 (after (e)): statement (i) fails numerically at $K=2$ ($e=1/4<0.3$), asymptotic form unaffected; "every table entry is read" replaced by the colleague's generic-table query bound $Q^{K-1}$, $Q=2^\lambda$ (equal to $2^{N/K}$), audit pending; propagation through the recursion still conditional.

The statement texts (a) of Lemmas 5 and 6 were deliberately not rewritten; the notes say what is wrong with them.

## 3. Skipped, with reasons

1. `STATE.md` (ledger §14 item 9). Still contains the withdrawn Session-1 phrases at lines 64 ("no magnification consequence at all"), 69 ("sharpened to $\mathrm{SIZE}(cn\sqrt{\log n}/\log\log n)$ ... Nothing for NEXP/NQP/NP"), 77 ("Headline that stands ..."), 93 ("so the locality barrier also covers TC$^0$-wire magnification"), and the "Theorem 4.3 (squaring forced)" mention. Not edited: it is the main session's restart index, outside the "attempt/research file bodies" scope of this task, and the corrections interact with its session log. Needs a main-session pass.
2. `cayley-cover-complexity.md`, Prop. 2(3): the audit's sharpening $D_\cap\le\mathrm{Star}_\infty^2$ was recorded as a pointer (edit 3) but the statement and proof of item 3 were not rewritten, since that would be new proof text rather than a wording correction. Verdict (a) in §7 ("within factor 3 (from below)") is correct as written and was left.
3. `cayley-cover-complexity.md`, basis name "$U_2$": left as is; the status line already records that it means $\{\wedge,\vee,\neg\}$ with NOT counted, and both audits say no stated inequality depends on it.
4. `common-sqrtlog-barrier.md`, Prop. 3.4: "$\ge2M/D_t$ modes per weight" (audit: $1.94M/D$ from the paper) and the "non-monotone taper" remaining-risk remark in §5.3 (audit: the monotonicity hypothesis is removable by an argument not in the file). Left: the first is a hypothesis of the proposition as stated, the second would require importing the auditor's unwritten argument. With the Lemma 5 note above, the taper question is in any case being superseded by the colleague's scaled-coefficient result (audit pending).
5. `beyond-scheme-floor.md`, Theorem 4.1 statement leaves "$x=\min(x_{\rm row},x_{\rm col})$" implicit. The ledger marks the statement OK with the clarification in the audit note; left.
6. `tc0-wires-magnification-gap.md`: body still says "(UNVERIFIED constant)" for $2^{1/a}=\varphi$ while the status line says it is derived from CJW Thm 2.6 plus the proof of Thm 1.1. The ledger (TWM-1) classes this as inconsistent but not overstating; left.
7. `williams-consequences-of-subexp-ksat.md` §2 phrases "H is irrelevant there" and "H contributes nothing" (ACC regime): not flagged by the ledger or the cross-audit as MISMATCH; they are of the same "upper bound read as a limitation" type as WC-7, so the main session may want them softened to "the displayed bound gives nothing there". Left because the correction was not specified.
8. `attempts/lemma1-adaptive-squaring-search.md` and `attempts/os18-theorem8-locality.md`: no audit exists yet, so there is nothing to merge. Note for the main session: the header of the Lemma 1 file quotes the constant as $1/2304$ and its theorem as $(1-1/K')/1152$; these are consistent (the second implies the first for $K'\ge2$), and the NEXT-LEMMAS note uses the form requested.
