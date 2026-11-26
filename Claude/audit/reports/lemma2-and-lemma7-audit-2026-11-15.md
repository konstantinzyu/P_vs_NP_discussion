# Audit: `lemma2-binary-partition-pieces.md` and `lemma7-enp-under-H.md`

Auditor: Claude (checking agent), 2026-11-15. Adversarial audit under `audit/CHECKLIST.md`.
Own code (exact `Fraction` arithmetic, `python3 -I`) is in
`/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit7/code/` (`indep.py`, `leftfactor.py`, `leftfactor_V.py`, `rk2.py`, `hand.py`, output `B83.out`).
`indep.py` implements (47) by direct enumeration of the integers $k_i$ (sign pattern, derivatives first, then compositions of the multiplication indices). It does not use the recursion (O2) on which the author's `fock.py` is built, and shares no code with it.

Sources read. Manuscript Appendix B, eqs (46)–(56), Definition 1, Corollary 11, from the existing `pdftotext` output `scratchpad/eth-dl/paper.txt` (Verified: yes, read). Williams 2013: direct download refused by the proxy (403, policy denial for `people.csail.mit.edu`); read **only through WebFetch**, whose extraction model refuses long verbatim quotes (Verified: partial, three targeted queries; details in B.0).

---

# PART A — Lemma 2 (binary-partition pieces)

## A.1 Is the reading of "the construction in $\mathcal B$" natural, and are the variants exhaustive?

**The reading is the natural one, and one more reading collapses onto it.** The lemma needs intermediate spaces $\mathcal B_E$. The only ways to get them from (47)–(48) are (a) restricting all modes $k_i$ to $\pm 2^j$, or (b) keeping the paper's operators and inserting the projection $\pi$ at the intermediate space. I checked that (b) equals (a): for $f\in\mathcal B$ a term of (47) with a positive non-binary $k_i$ kills $f$, a term with a negative non-binary $k_i$ produces a monomial killed by $\pi$, so $\pi\,a[r]|_{\mathcal B}$ is the binary-mode operator, and $[t^{\mu(u)}]\,a[\cdot]\,\pi\,b[\cdot]\,t^{\mu(y)}$ is the binary-mode piece because $t^{\mu(u)}\in\mathcal B$. The third reading (paper's operators, binary names only) is true and useless, as the file says.

**The three variants A, B, C are not exhaustive of left factors**, since $a$ may have arbitrary components of weight $<h$ and (in reading B) non-binary generators. I closed this at $\lambda=2$ with a test the file does not contain (`leftfactor.py`). For fixed $b_\nu=(h!/z_\nu)t^\nu$, $\alpha\equiv1$, window $I$, the condition $\sum_sA_s=[x=v][y=u]$ is linear in $a_x$. With $a_x$ ranging over **all** polynomials of weight $\le4$ (10 monomials in $\mathcal B$, 12 in $V$) the system of 64 equations is inconsistent for each of the four $x$, in both orders (ranks 7 and 8; augmented rank larger). The same script with all modes (`leftfactor_V.py`) is solvable for all $x$, so the test is sound. So at $\lambda=2$ no left factor at all works with the Lemma-10 right factors.

**Not covered (reasonable readings left open).**
1. Renormalised modes $\nabla_k=c_k\partial_{t_k}$ on $\mathcal B$. Proposition 2's proof uses only $g(n)\ne0\iff|n|\in\{2^j\}$, so the locality failure extends verbatim; (i) itself was not recomputed.
2. Right factors other than $(h!/z_\nu)t^\nu$ together with free $a$ (bilinear problem), and $s$-dependent left factors.
3. A different Heisenberg structure on $\mathcal B$, e.g. transport of $V$ along $t_{2^j}\mapsto t_{j+1}$. Appendix B then holds verbatim, but in the transported grading, with dimensions $p(\cdot)$ again, so it gives nothing and is not the lemma as posed ($\deg t_j=j$).

Verdict A.1: NO GAP FOUND IN CHECKS {equivalence of projection reading and binary-mode reading; all left factors of weight $\le h$ at $\lambda=2$}. The sentence "This is the only way to make the intermediate spaces $\mathcal B_E$" should read "the only way using the operators (47)".

## A.2 Independent verification

| check | author | this audit (own code) |
|---|---|---|
| Theorem B identity in $V$, $\lambda=2$, $h=4$, names $(1^4),(2,1,1),(2,2),(3,1)$ | 0 failures of 256 | **0 of 256**, both orders |
| binary modes, $\lambda=1$, $h=2$ | 4 of 16, first value $-144$ | **4 of 16, $-144$** |
| binary modes, $\lambda=2$, $h=4$, variants A and B, both orders | 82 of 256, first value $2923008$ | **82 of 256, $2923008$** |
| binary modes, $\lambda=3$, $h=8$, variant B, order of (48) | 1790 of 4096, first value $38902950010552320$ | **1790 of 4096, same value** |
| $\lambda=3$ variant C (1775), $\lambda=4$ (28280) | as stated | not re-run (cost); author's output files read only |

The task brief's "~1780" is the file's 1790 (A, B) and 1775 (C).

**$h=1$ by hand.** $t_1[r]=\nabla_{-r}$ for $r\ne0$ allowed, $t_1[0]=0$; $a^{\langle i\rangle}=\binom2i t_1$. On $1\in V_0$, $t_1[1-s-i]\,1=t_{1-s-i}$ if $1-s-i\ge1$ is an allowed mode, then $t_1[s-1+i]=\nabla_{1-s-i}$ returns $(1-s-i)$. Hence
$$Q_s(t_1,t_1)\,1=\sum_{i=0}^{2}(-1)^i\binom2i\,g(1-s-i),\qquad g(n)=n\,[n\ge1,\ n\ \text{allowed}].$$
At $s=-2$ this is $g(3)-2g(2)+g(1)$, which is $3-4+1=0$ in $V$ and $0-4+1=-3$ with binary modes, while $|s|=2>E+h=1$. The twelve values $8,-16,8,0,4,-8,6,-3,0,1,0,0$ for $s=-9,\dots,2$ are reproduced (`hand.py`). Confirmed.

## A.3 Rank claim at $\lambda=2$

The $256\times18$ system (17 unknowns $\alpha_s$, one unknown $c$) has rank **18** for variants A and B in both orders (own Gaussian elimination over $\mathbb Q$). So $\alpha=0$, $c=0$ is the only solution. At $\lambda=3$, variant B, order of (48): $4096\times34$, rank **34**. At $\lambda=1$ rank 8 of 10, agreeing with the file's "repairable by accident". In $V$ at $\lambda=2$ the same matrix has rank 16, as it must (a solution with $c\ne0$ exists). The "both orders mixed" rank 35 and the $\lambda=4$ rank were not re-run.

Verdict A.2–A.3: NO GAP FOUND IN CHECKS {baseline; counts at $\lambda=1,2,3$; $h=1$ by hand; rank at $\lambda=2,3$}.

## A.4 Proposition 2 (lacunary argument)

Checked line by line. $[\nabla_{-n},\nabla_n]=-n$ for every allowed $n\ne0$ of either sign, so the commutator sum is $-\sum_ic_i\,g(s+i)$ with $g(n)=n[|n|\in\{2^j\}]$. With $i_0$ the largest index of the support, $w$ its width, $2^j>2w$, $s=2^j-i_0$: every other index gives $s+i=2^j-(i_0-i)$ with $1\le i_0-i\le w<2^{j-1}$, strictly between consecutive powers of two. The sum is $-c_{i_0}2^j\ne0$. Correct.

Two points the file should state.
- The proposition covers coefficients $c_i$ independent of $s$, i.e. multiplication by one homogeneous Laurent polynomial. That is enough for *every* Laurent polynomial $P(\omega_1,\omega_2)$, because $f_+-f_-$ for $a=b=t_1$ is homogeneous and the homogeneous components of $P$ must annihilate it separately. This one-line reduction is missing.
- "Not the expansion of a rational function with poles on $\omega_1=\omega_2$ only" is true but undersells and mislocates the cause. The series is not rational at all. See A.5(c).

Verdict A.4: NO GAP FOUND; the proof is complete as written for the stated proposition.

## A.5 Verdict and scope sentence

(a) **"(i): COUNTEREXAMPLE" is right.** The smallest instance ($\lambda=1$: sum $-144$ instead of $2$ at $(0,0,0,0)$) is reproduced.

(b) **"(ii): COUNTEREXAMPLE" is right, but the file's argument for it is an INVALID INFERENCE at §7 bullet 5.** "The two orders are different functions" does not show that the piece in the order of (48) fails to factor row-wise through the stated number of bits. A rank computation does (`rk2.py`, $\lambda=2$, $h=4$, variant B). At $s=-8$ the piece in the order of (48), as a $16\times16$ matrix in $(x,y)\times(u,v)$, has rank **16**, while (ii) allows $\lceil\log_2\sum_ip_B(s+i)\rceil=\lceil\log_21\rceil=0$ bits, i.e. rank $\le1$. Violations occur at $s=-8,\dots,-5$ (ranks 16 against $1,2,4,8$). Symmetrically the exchanged-order piece violates the column bound at $s=5,\dots,8$. Each order satisfies its own bound (e.g. exchanged order, row ranks $1,2,4,6,9,13$ at $s=-8,\dots,-3$). This concrete counterexample should replace the argument in the file.

(c) **INVALID INFERENCE at the "Consequence" paragraph** (and at the "reason is P3" sentence): "does not survive dropping generators, because its exchange identity uses all Heisenberg modes at once". Counterexample: keep only the modes in $2\mathbb Z$. Then $g(n)=n[n\ \text{even}]$ and $g(s)-2g(s+2)+g(s+4)=0$ for all $s$ (checked), i.e. $(\omega_1^2-\omega_2^2)^2$ clears the pole, and a finite-order exchange identity holds on $\mathbb Q[t_2,t_4,\dots]$. The obstruction is lacunarity of the mode set (the contraction series is not rational), not incompleteness. The sentence should be restricted to the binary generators. This does not affect any verdict.

(d) **Scope sentence** ("removes one candidate and proves no impossibility", "nothing about P vs NP") is accurate. Remaining-risk item (1) should list the three open readings of A.1.

(e) Hygiene. Line 1 says `Status: open` under a title "refuted as stated". §7 uses "PROVED" and "PROVED with computation", which are not checklist verdicts.

**Overall verdict, Part A.** `Verdict: COUNTEREXAMPLE TO CLAIM` (the lemma as posed is false; counterexamples to (i) at $\lambda=1,2,3$ and to (ii) at $\lambda=2$ reproduced independently). For the note itself: `NO GAP FOUND IN CHECKS {A.1–A.4}`, with two INVALID INFERENCES in the commentary ((b), (c)) that leave the conclusions intact. Remaining risk: $\lambda=4$ row, variant C, mixed-order ranks and §5–§6 numerics not re-run; non-repairability for general $\lambda$ unproved (stated in the file).

**Recommended status line.** `Status: refuted as stated (lemma (i),(ii) false for the binary-mode construction; audited 2026-11-15, counts at λ≤3 and ranks at λ=2,3 reproduced independently; no impossibility proved)`.

---

# PART B — Lemma 7 ($\mathrm H\Rightarrow\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[c\,n\sqrt{\log n}]$)

## B.0 Re-check of the [Wil13] quotes

All through WebFetch extraction (direct download refused). I did not read the PDF text. The extractor confirmed, with short quotes:

- Thm 2.1: "Let t1 and t2 be time constructible functions such that t1(n+ 1) ≤ o(t2(n))." "There is a unary language in NTIME[t2(n)] that is not in NTIME[t1(n)]." Matches the file. It also matches my recollection of the paper (recollection is not verification).
- Thm 6.1: "If the Exponential Time Hypothesis is false, then ENP does not have linear size circuits." Proof labelled "Proof. (Sketch)". Matches.
- Sketch fragments confirmed: "a single-tape one that uses O(2^{2n}) time and O(2^n) space"; "constructs an accepting tableau of O(2^{3n}…"; "can be computed with O(n) size circuits which are given the indices i and j as input"; "note that addition can be done with linear size circuits"; "guessing a circuit C on cn gates"; "D with O(cn) wires"; "3n + O(1) inputs".
- §2.2: ETH "that 3-SAT is not in 2^{o(m)} time, where m is the number of clauses." Matches.
- **Discrepancy to record.** The sketch itself argues with the *variable* parameter: "If 3SAT is in 2^{εn} time for all ε > 0", and it does not write the Circuit-SAT → 3-SAT step. The file's list of what the sketch omits is otherwise confirmed (no i.o./a.e. qualifier, basis AND/OR/NOT, no SIZE definition).
- The step "$\mathrm E^{\mathrm{NP}}$ small ⇒ witness circuits" is Williams' Lemma 3.2, labelled "Folklore" ("If E^NP has (non-uniform) circuits of size S(n) from class C … then NTIME[2^n] has universal witness circuits of size S(n) from class C"). The file does not cite it and does not need it, since Lemma 4 reproves the instance used.

The file's decision not to use Thm 6.1 as a black box is correct. The only black box from [Wil13] is Thm 2.1 (Žák). Its Verified tag stays "partial (extraction, two independent sessions agree)".

## B.1 Tseitin lemma

For $g_i=\phi_i(u_i,v_i)$, the four clauses $(\hat u_i\ne\alpha)\vee(\hat v_i\ne\beta)\vee(y_i=\phi_i(\alpha,\beta))$ exclude exactly the four triples with $y_i\ne\phi_i(\hat u_i,\hat v_i)$. So four width-3 clauses suffice for every one of the 16 functions, and they are equivalent to $y_i=\phi_i(\hat u_i,\hat v_i)$. Checked: variables $n+S$; clauses $\le4S+1$; no tautology unless $\hat u_i=\hat v_i$, treated; distinctness (highest gate variable, sign pattern, unique unit clause); bijection $x\mapsto(x,y(x))$ by induction on $i$; the output may be an input node. Corollary 2′: $\mu(m)=m/\sqrt{\log_2m}$ has derivative of the sign of $\ln m-\tfrac12>0$ for $m\ge2$, and $3C_H(4S+1)\le12C_H(S+1)$. Corollary 11 of the manuscript defines a $k$-CNF as a set of clauses with at most $k$ literals, $m\ge2$, time $2^{C\,km/\sqrt{\log m}}$, so $\mathrm H_{\rm cl}$ with exponent $3C_Hm/\sqrt{\log_2m}$ is implied by it with $C_H=C$ (the extra condition "$n\ge4$ occurring variables" of Cor. 11 is absorbed by the polynomial factor).

Verdict B.1: NO GAP FOUND.

## B.2 Architecture

**Žák.** $t_2=2^n$, $t_1=2^n/n$, $t_1(n+1)=2^{n+1}/(n+1)=o(2^n)$. Used exactly as quoted. Unarity enters in one place only: $\varphi_n$ depends on $n$ alone, so the witness function has no instance input and its input is the variable index $z$ of length $\ell=3n+a$. Correct, and it is what makes a single length parameter possible.

**Witness function.** $f(z)$ is bit $z$ of the lexicographically first satisfying assignment of $\varphi_n$, with $z=(t,p,r)\in\{0,1\}^{2n+a_1}\times\{0,1\}^{n+a_2}\times\{0,1\}^{a_3}$. It includes the Tseitin auxiliaries of the window predicates, hence $a_3$. Prefix search with $2^\ell$ queries of length $2^{\ell+O(1)}$ to an NP set; time $2^{O(\ell)}$; $n$ is recovered from $\ell$ when $\ell\equiv a\pmod 3$. So $f\in\mathrm E^{\mathrm{NP}}$ in the convention of §1.4. This is the folklore prefix-search step, not the easy-witness lemma of Impagliazzo–Kabanets–Wigderson, and no derandomisation is used. Correct.

**Clause map in $O(n)$ gates.** I wrote the count out. With $\tau=2n+a_1$, $\pi=n+a_2$: increment of $t$ ($\le2\tau$), increment and decrement of $p$ ($\le4\pi$), five flags ($\le2\tau+4\pi$, the comparison $[p<n]$ with a hard-wired constant costing $\le2\pi$), a constant-size selector on $(e,F)$, and three multiplexers ($\le3\tau$ each on the $t$-part, $\le6\pi$ each on the $p$-part). Total $\le13\tau+26\pi+O(1)\le52n+O_M(1)$. So Lemma 3(4) holds with an explicit $\kappa$; Remaining-risk item 3 of the file can be closed. $D$ adds $3$ XOR, $2$ OR, $1$ NOT, so $\kappa'=\kappa+6$ is right.

**Cook–Levin window equivalence** (Lemma 3(3)): one-way tape, wall predicate at $p=0$, no state in column $P-1$, cyclic indices ignored by the flagged predicates, uniqueness of the head, valid symbol codes. I found no error in the predicates as listed (the symbol in column $P-1$ is unconstrained after row 0, harmless because the head never reads it), but the equivalence for nondeterministic $M$ is cited, not proved. The file already records this.

**Composed size and time.** $S\le\bar S=3s(\ell)+\kappa'n$, $\bar m=4\bar S+1\ge n$, and
$$E_n\le\frac{3C_H\big(12c(3n+a)\sqrt{\log(3n+a)}+4\kappa'n+1\big)}{\sqrt{\log n}}=108\,C_H\,c\,n\,(1+o(1)).$$
Recomputed: $3C_H\cdot4\cdot3\cdot3=108C_H$, from clause width 3, four clauses per gate, three copies of $C$, index length $3n$. The direction of each inequality is right (monotone $\mu$ for the numerator, $\log\bar m\ge\log n$ for the denominator). The three $o(1)$ terms are as stated. Budget: $\mathrm{poly}(n)2^{\gamma'n}\le2^{\gamma n}\le2^n/n$. Hence **$c_0=1/(108\,C_H)$ is confirmed**, where $C_H$ multiplies $km/\sqrt{\log_2m}$ with $k=3$.

**Quantifiers.** $L$, $M$, $a$, $f$ are fixed before $c$. For each $c<c_0$, finiteness of the set of bad $n$ would give $n_0$ and the contradiction. So the bad set is infinite, along $\ell=3n+a$. The proof assumes circuits only at lengths $\equiv a\pmod 3$, which is what the statement claims. Soundness of $\mathcal A$ uses no assumption on $f$. Correct.

**One hygiene gap (checklist §0, model of computation).** $\mathrm H_{\rm cl}$ says "in time" without naming the machine, and $c_0$ is sensitive to polynomial changes of time. If the time is multitape-TM steps (the Lean statement uses `TM2OutputsInTime`), the proof is complete. If it is RAM time, §1.5 invokes Gurevich–Shelah, which as quoted is an equality for quasilinear bounds $n\log^cn$ only. Its use at time $2^{\gamma'n}$ on a unary input needs a padding argument and a matching RAM model. That is plausible (pad $1^n$ to length $2^{\gamma'n}$) but not written. `UNPROVED DEPENDENCY at §1.5` in the RAM case only. Fix: put "on a multitape Turing machine" into $\mathrm H_{\rm cl}$.

Verdict B.2: NO GAP FOUND IN CHECKS {Žák hypotheses; unary use; $f\in\mathrm E^{\mathrm{NP}}$; $\ell=3n+a$; clause map $\le52n+O(1)$; $\bar S$; $E_n$; $c_0$; i.o. quantifier}. UNPROVED DEPENDENCY at Lemma 3(3) (declared), at Thm 2.1 (extraction only), at §1.5 (RAM case).

## B.3 Exact-SIZE convention

Used consistently. $s(\ell)=\lfloor c\,\ell\sqrt{\log\ell}\rfloor$ is exact; $\kappa'n$ is explicit; the only asymptotic symbol is the $o(1)$ in $E_n$, absorbed by the strict inequality $c<c_0$. No hidden $O$. The aside "$\mathrm{SIZE}[ch]\ne\mathrm{SIZE}[h]$ in general" in §1.2 is unproved and unused; delete it or cite it.

Verdict B.3: NO GAP FOUND.

## B.4 Scope statements and checklist §§1–4

Accurate: [Cond]; non-uniform; infinitely often; about $\mathrm E^{\mathrm{NP}}$; nothing about NP or P vs NP (checklist §0, uniform/non-uniform item respected). Barrier tests do not apply, since no separation is claimed; the argument is the non-relativising algorithms-to-lower-bounds route and proves nothing unconditional. §5 remarks checked: the $n$-branch gives $n\sqrt{\log n}/\log\log n$; the remark on $c=c_0$ and the Jahanjou–Miles–Viola improvement are explicitly not claimed. §6: the Li–Yang bound is as I know it; the Mishra–Santhanam item was not checked here.

One labelling defect. §7 says "**PROVED (conditional)** … with **UNPROVED DEPENDENCY**". Under the checklist these exclude each other. The theorem is conditional on $\mathrm H_{\rm cl}$ *and* on two cited statements not verified from primary text.

**Overall verdict, Part B.** `Verdict: NO GAP FOUND IN CHECKS {B.1, B.2, B.3, B.4}; remaining risk: (1) Cook–Levin window equivalence for the one-tape NTM with wall and flag predicates is cited, not written; (2) Žák's theorem verified only through an extraction model (statement consistent across two sessions); (3) machine model of H_cl unspecified, Gurevich–Shelah transfer unwritten in the RAM case; (4) H itself.` No constant or quantifier was found wrong; $c_0=1/(108C_H)$ recomputed.

**Recommended status line.** `Status: conditional theorem, audited 2026-11-15, no gap found; depends on H_cl (TM time), Žák's hierarchy (Wil13 Thm 2.1, extraction-verified only) and the standard window lemma (cited)`. Replace "PROVED (conditional)" in §7 by "NO GAP FOUND (conditional on $\mathrm H_{\rm cl}$, Thm 2.1, window lemma)", add the machine model to $\mathrm H_{\rm cl}$, add $\kappa\le52+o(1)$ to Lemma 3, and correct the [Wil13] note to say that the sketch argues with $2^{\varepsilon n}$ in the number of variables.

---

## Summary table

| item | verdict |
|---|---|
| A.1 reading / variants | NO GAP FOUND; variants not exhaustive in the file, closed here at $\lambda=2$ for all left factors; three readings left open |
| A.2 baseline, counts, $h=1$ | NO GAP FOUND (0/256 in $V$; 4/16, 82/256, 1790/4096 reproduced; $-3$ by hand) |
| A.3 rank | NO GAP FOUND (18 of 18 at $\lambda=2$; 34 of 34 at $\lambda=3$) |
| A.4 Proposition 2 | NO GAP FOUND |
| A.5 verdict / scope | lemma: COUNTEREXAMPLE TO CLAIM; INVALID INFERENCE at §7 bullet 5 (repaired by rank 16 > 1 at $s=-8$) and at "Consequence" (even modes survive) |
| B.1 Tseitin | NO GAP FOUND |
| B.2 architecture, $c_0$ | NO GAP FOUND; UNPROVED DEPENDENCY at Lemma 3(3), Thm 2.1 (extraction), §1.5 (RAM case) |
| B.3 exact SIZE | NO GAP FOUND |
| B.4 scope | NO GAP FOUND; label "PROVED" to be replaced |

Neither "no gap found" nor agreement of two implementations proves anything by itself (checklist §5).
