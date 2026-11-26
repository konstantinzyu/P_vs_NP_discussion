# Audit of `attempts/vanishing-gain-chains-def4-units.md`

Auditor: checking agent (Claude Fable 5.2 subagent), 2026-11-15. Adversarial audit, same model family as the author. No code shared with the author's scripts.

**Read.** `audit/CHECKLIST.md`; the file under audit (all); `vanishing-gain-chains.md` and its audit (A-VGC); `lemma1-adaptive-squaring-search.md` §1, §3 (L1); `beyond-scheme-floor.md` §4 (Lemma 4.2). The paper `eth/paper.pdf` was opened this time: existing clone `scratchpad/eth-dl/repo`, HEAD `16a5ce41304fcdaea4e0be7c132e1c361dc26da5`, md5 `0b3a8ba5b097b003cf1ccacf134f2e36`, `pdftotext -layout` only. Read there: Def. 3, Def. 4, Lemma 1 with (26) and its Cost paragraph, Lemma 8, Theorem A with (40)–(44).

**Auditor's scripts** (`python3 -I`) in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit_def4/`: `small.py`, `small_hi.py` (exact rationals, every grouping of both directions, all terms when $|\mathcal R|\le9$), `cstress.py` (Lemma (C)), `scalar.py` (countermodels, exact), `search.py` (search for a new scalar chain), `extremal.py`; logs alongside. The author's scripts and logs were looked at, not relied on.

**Checklist.** §0: restricted-model statement, correctly declared; one hygiene defect (a hypothesis missing from the sentence, §5 below). §1–§3: not applicable (no separation, no algorithm; the file says so). §4: every inequality was re-derived here; the only cited external facts are the paper's definitions, which were opened. §5: verdicts in §6.

---

## 1. Units (Task 1)

What the paper says, verbatim from the extracted text.

- Def. 4. "$(K,e)$ is achievable if … outputs the value of the $(K,\lambda)$-clique within $C\,2^{eK^2\lambda}(B+\lambda)^C$ operations." Brute force is $2^{\lambda K(K-1)/2}$, "so $(K,\tfrac12)$ is achievable". The exponent is per $K^2\cdot$(edge length).
- Lemma 1, proof. "Let $L=\max\{1,\lfloor(U+gP/K)/K^2\rfloor\}$, so that $Y_{\gamma,\gamma'}\le L$. We define a $(K,L)$-clique whose nodes are the groups." $Y_{\gamma,\gamma'}$ is the sum of $c_{a,b}$ over $a\in G_\gamma$, $b\in G_{\gamma'}$, i.e. a number of bits of the outer network, each pair counted once.
- Lemma 1, Cost. "Run the algorithm for $(K,e)$ with $L,B'$ in the roles of $\lambda,B$ … Answer each of its at most $C\,2^{eK^2L}(B'+L)^C$ queries by computing the entry", one entry costing $2^{2gP/K}\mathrm{poly}$.
- (43). $T=2^{eK^2L}\big(K(L+B')\big)^{C_0K^2}$, "the number $L$ depends on $\iota$; the bound holds for every $\iota$". Theorem A(b) is stated for the $(K_\ell,\lambda)$-clique with bound $2^{e_\ell K_\ell^2\lambda}(\dots)$, and the step takes a $(g^2,\lambda)$-clique with $N=g^4\lambda=K'^2\lambda$.

So the paper normalises input and output by Def. 4, and the inner edge length is an outer bit count $\ge\max Y^G$. The file's $N_D=K'^2\lambda$, $L=\max Y^G$ and level cost $\mu x_G+dK^2\max Y^G/(K'^2\lambda)$ agree with this. The table term $V_\gamma(K'-1)\lambda=x_GK'(K'-1)\lambda=\mu x_GN_D$ is exact for brute force over the settings of the group (the paper bounds it by $2N_D/K$).

Conversions. $2^{\tilde eK(K-1)\lambda}=2^{dK^2\lambda}$ iff $d=\tilde e(1-1/K)$. $E\cdot K'(K'-1)\lambda=d'K'^2\lambda$ iff $d'=E(1-1/K')$. $\psi=4\lambda|\mathcal R|/N_D=\mu\phi$. The enumeration charge is $|\mathcal R|\log_2|I|/N_D=\theta\psi$. All correct.

Same normalisation for output and next input: **yes**. $d'$ is per $K'^2\lambda$ and is fed as the coefficient of $K'^2L$ at the next level. The mixed-units defect of A-VGC §5 item 1 is removed.

## 2. Re-derivations (Task 2)

**(A$_D$).** $\sum_{\alpha\ne\alpha'}c_{\alpha\alpha'}=\lambda(K'^2-\sum A_\alpha^2)-4\lambda|\mathcal R|+2\sum_qc^{\rm row}_{\iota(q)}$ (each crossing lies in one unordered fibre, two diagonals each). Since $c_i\le2\lambda$, $c_{\alpha\alpha'}\le\lambda A_\alpha A_{\alpha'}$, so the inside-group part is $\le\lambda(\sum V_\gamma^2-\sum A_\alpha^2)\le\lambda x_GK'^2-\lambda\sum A_\alpha^2$. With at most $K$ groups, $K^2\max Y\ge K(K-1)\max Y\ge X^G$. Dividing by $\lambda K'^2$ gives the statement with coefficient exactly $1$ on $d(1-x_G)$. Correct, and the remark about the discarded factor $1+\eta$ in VGC is accurate.

**(Y$_D$).** The term $dK^2/K'^2$ is $dK^2L/(K'^2\lambda)$ with the floor $L\ge\lambda$, nothing stronger. Two nonempty lines $\alpha,\alpha'$ have $c_{\alpha\alpha'}\ge\lambda$: with no crossing between them $c=\lambda A_\alpha A_{\alpha'}$, and a crossing between them forces two nodes in a common column, a straight pair, never paired. A grouping with at least two nonempty groups has some pair $\gamma\ne\gamma'$ of nonempty groups, hence $\max_{\gamma\ne\gamma'}Y\ge\lambda$. The maximum is over all pairs, so a very unbalanced grouping does not help: the pair (heavy group, any other nonempty group) already has $Y\ge\lambda$, and its table term is larger. Fewer than $K$ nonempty groups: the bound $x_G\ge1/K$ still holds. One nonempty group: cost exactly $\mu$. The piece costs may be $0$; the rank floor is not used. So (Y$_D$) holds for every term and grouping. The floor on $L$ is weak ($\lambda$, not $\lambda K'^2/K^2$), but it is all the file claims and all Theorem 3 uses. Test: per-grouping version on $1.03\cdot10^6$ (term, direction, grouping) triples including zero-cost pieces and $K>$ number of lines, minimum slack $0$ (one-block groupings); `pairfloor` $\max Y\ge\lambda$ on $9.2\cdot10^5$ groupings with $\ge2$ nonempty groups, minimum slack $0$. (2.1) follows by one line.

**Lemma (C).** A crossing has nodes $a=(\alpha,\beta)$, $b=(\alpha,\beta')$, $c=(\alpha',\beta)$, $e=(\alpha',\beta')$ and diagonals $\{a,e\}$, $\{b,c\}$. For the node $a$, "the node in its row" and "the node in its column" are $b,c$, a diagonal; likewise for the other three nodes. A diagonal determines its crossing, so $(q,a)\mapsto(a,b,c)$ is injective. The image lies in $\{(a,b,c): b\in\text{row}(a),c\in\text{col}(a)\}$, of size $\sum_aA_{\text{row}(a)}B_{\text{col}(a)}\le K'A_{\max}B_{\max}$. Correct. In fact $4|\mathcal R|\le\sum_a(A_a-n_a)(B_a-n_a)$ with $n_a$ the occupancy of the cell of $a$. I could not break it: `cstress.py`, 2,599 levels up to $K'=70$, seven occupancy palettes, greedy maximal pairings, maximum of $4|\mathcal R|/(K'A_{\max}B_{\max})$ is $0.735$; 5,425 small levels, slack $\ge2$. The fallback constants with Lemma 4.2 ($\frac{361}{800}$, $\frac1{\sqrt2}$, $9K/40$) were recomputed and are right.

**(3.1).** Balanced term: both directions have $\sum_qc\ge2\lambda(1-2\theta)\lfloor|\mathcal R|/2\rfloor\ge\lambda(1-2\theta)|\mathcal R|-\lambda$. Substituting in (A$_D$) and adding $\theta\psi$ gives $d(1-\psi/2)+x_G(\mu-d)+\theta\psi(1-d)-2d/K'^2$. Needs $d\le\mu$ for $x_G\ge1/K$. Correct.

**(3.2), (3.3).** Pure $i_1$: every row grouping costs $\ge d+x_G(\mu-d)+\theta\psi(1-2d)>d$ for $d\le\frac12$, $d<\mu$. So a column grouping is certified and $d(1-\delta)\ge\theta\psi+x_{G'}(\mu-d)+d(1-\psi)$. This gives $\psi\ge p_0$, $\theta<d$, $x^*_{\rm col}\le d(\psi-\delta)/(\mu-d)$. With (C), $(\mu-d)^2\le K'd^2(\psi-\delta)^2/\psi\le K'd^2(1-\delta)^2$. Correct.

**$d'\ge d/2$.** $(\mu-d)/K-2d/K'^2$ is decreasing in $d$ and increasing in $K'$, and at $d=\frac13$, $K'=K+1$ equals $(2K^2-K-1)/(3K(K+1)^2)\ge0$. Correct. The case $d\ge\frac13$ by monotonicity in $d$ is correct.

**Theorem 2.** Checked line by line: fibre count $2|\mathcal R_1|\le A_{\max}(K'-A_{\max})$; column exclusion (exceeds $d'$ iff $2px^*<p_0$); Case B ($p=0.9q_0/(2x^*)$, fibre bound $c_{\alpha_1\alpha'}\ge\lambda p(1-2\theta)A_{\max}A_{\alpha'}-2\lambda$ by $m\le A_{\max}A_{\alpha'}/2$, proviso $0.45\cdot\frac{19}{20}\cdot\frac{77}3\cdot K'/K>10$, $h^*\ge0.137>d$); Case A ($h<d(1-\delta)$). Empty rows of $\gamma_2$ contribute $c=0\ge0$, so "at most $V_{\gamma_2}$ rows" is harmless. The term $\iota_p$ depends on the level, $K$, $d$ only. (ii): $p_0\le\psi\le A_{\max}B_{\max}/K'<\frac{400}{361}(1-\delta)^2K'/K^2$; $0.9025\cdot\frac{77}{120}\cdot40=23.2$; then $\mu\ge\frac{46}{47}$ and $0.9025\cdot38.1=34.4$. Correct.

## 3. Chain theorem (Task 3)

**Own unrolling.** $f=\kappa/m$ nonincreasing, $K^2/m(K)$ increasing (derivative positive iff $2\ln(aK)>1$).
- $K'<K$ (any sign of the gain): (Y$_D$) gives $d'\ge\min\{\frac12,f(K)K^2/K'^2\}\ge f(K')$.
- $d'\ge d$, $K'\ge K$: trivial.
- $d'<d$, $d>\frac1{40}$: $d'\ge\min\{d/2,\frac16\}>\frac1{80}\ge f(K')$. No upper restriction on $d$ is needed (monotonicity), which repairs the $e>1$ defect of A-VGC.
- $d'<d\le\frac1{40}$: (a) $K'\le121.3$, $d'\ge\frac{77}{120}/\sqrt{121.4}=0.058$. (b) $K\le16.4$: $d'\ge\kappa/4=f(K_2)\ge f(K')$. (c) $aK'>2\delta(aK)^2$ and $aK'>34\,aK$; the two sub-cases were recomputed ($\le1.04$ on $[\frac14,\frac12]$; $\delta y<\frac3{4e}$, $0.75\cdot3.5-0.28>0$). Correct.
- Base case is the hypothesis. $K'\ge2$ gives $\mu\ge\frac12$ wherever used.

No gap. Two remarks.
(1) The hypothesis $d_0\ge f(K_0)$ is stronger than needed. The same proof with any $\kappa'\le\frac1{40}$ shows $d_\ell\,m(K_\ell)\ge\min\{\frac1{40},d_0m(K_0)\}$ for every chain and every $d_0>0$.
(2) "The induction still has zero slack at $\delta=\frac12$, as it must" is not right for the system. The proof drops $(1-\delta)^{-2}$ from Theorem 2(ii); keeping it gives $aK'>4(aK)^2$ at $\delta=\frac12$. The author's own scan shows $1.008$ on gaining levels. Harmless.

**Countermodels, exact rationals (`scalar.py`, own code).** "Violated" means the hypotheses of the inequality hold and its conclusion fails.

| chain ($K'=K+1$) | levels | (Y$_D$) | (3.1), $\psi=\mu,\theta=0$ | (3.3) | Thm 2(ii) |
|---|---|---|---|---|---|
| auditor, $\varepsilon_\ell=(\ell+2)^{-2}$, $K_0=10$, $d_0=\frac1{10}$ | 6000 | all | all | all $K\ge12$ | all $K\ge73$ |
| same, $d_0=\frac3{10}$ | 6000 | all $K\ge11$ | none | all $K\ge40$ | all $K\ge220$ |
| auditor, $\varepsilon=0$, $K_0=400$, $d_0=\frac14$ | $2\cdot10^5$ | all | none | all $K\ge10201$ | all $K\ge4000$ |
| auditor, $\varepsilon_\ell$, $K_0=4000$, $d_0=\frac14$ | 6000 | all $K\ge4056$ | none | none (to $K=10^4$) | not reached |
| $d=1/K$, $K_0=10$ | $2\cdot10^4$ | all | all | all | all $K\ge40$ |
| $d=100/(K+300)$, $K_0=6$ | $2\cdot10^5$ | all | none | all $K\ge9597$ | all $K\ge3700$ |
| $d=3/(4\lfloor\sqrt K\rfloor)$, $K_0=400$ | $2\cdot10^5$ | all | none | all | all $K\ge900$ |

These agree with the file's table wherever my range overlaps (the threshold $73521$ in its fourth row was not reached). The general fact is one line: at $K'=K+1$, $\mu/K+dK^2/K'^2>d$ iff $K+1>d(2K+1)$, true for $d\le\frac12$. So no chain with $K'=K+1$ can have a non-losing level at $d\le\frac12$, and the A-VGC counter-chain is excluded at every such level, as claimed.

**Search for a new scalar chain with $d\ln K\to0$ (`search.py`).** The scalar system used: (Y$_D$); (3.1) at its weakest ($\psi=\mu$, $\theta=0$); Prop. 1(c); and, for non-losing levels, $K<K'$, $p_0\le\mu$, (3.3), Theorem 2(ii). For each $(K,d,K')$ the least admissible $d'$ was computed. 600 chains of up to 60 levels from $K_0\in[2,e^{1000}]$, greedy and random choices of $K'$ among about 95 candidates per step ($K+1$, $2K$, $34.5K$, $K^{1.5}$, $K^2e^{[-3,6]}$, $K^{[1,3]}$, $K^{10}$, $\sqrt K$, $K/e$); 400 chains from $d_0\in[10^{-9},10^{-3}]$; a one-level grid of $199\times8\times500$ triples. Minimum of $d_\ell m(K_\ell)/\min\{\frac1{40},d_0m(K_0)\}$ is $1.000$, attained only at the start or at trivial levels $K'=K$. **No such chain was found, and by the unrolling above none exists in this system.** The extremal chain was reproduced with exact rationals: $d_\ell\ln K_\ell\to0.2281$ ($\log_2K$ up to $2901$).

## 4. Independent per-level tests (Task 4)

`small.py`, seeds 1–4, and `small_hi.py`, seeds 11–12. 9,000 random levels generated: $r,s\le5$, $K'\le16$, six occupancy palettes, maximal and thinned pairings, $\lambda\in\{1,2,3,7,30\}$, four piece families satisfying the rank floor ($\log_2|I|\in[0,2\lambda]$; $\theta=0$ synthetic; $(2\lambda-\ell,0),(0,2\lambda-\ell)$) and one family violating it (negative control), $K\in\{2,\dots,8,r,s,K'-1,K',K'+1,2K'\}$, $d\in\{\frac1{60},\frac1{40},\frac1{20},\frac1{10},\frac15,\frac13,\frac25,\frac12,\frac{11}{20},\dots,\frac9{10},1,3\}$, $p\in\{1,\frac9{10},\frac12,\frac13,\frac17\}$. Every grouping of both directions; 7,686 levels with all $2^{|\mathcal R|}$ terms (exact $d'$). Results for seeds 1–4 (minimum slack, exact):

- (A$_D$): $1.03\cdot10^6$ checks, min $0$. (T): min $0$. (C): min $2$. $\psi\le\mu$: min $\frac38$.
- (Y$_D$) per grouping: min $0$. (Y$_D$) on exact $d'$, 5,127 levels: min $0$.
- (3.1) per grouping on the balanced term: 93,503 checks, min $\frac{247}{90000}$. (3.1) on exact $d'$, 3,226 levels: min $\frac1{240}$.
- Pure-term inequalities, both directions and both pieces: $2.3\cdot10^5$ checks, min $0$.
- Fibre count: min $0$. Fibre bound at general $p$: $8.6\cdot10^5$ checks, min $\frac25$. Column exclusion for $d\le\min\{\frac12,\mu\}$: $2.1\cdot10^5$ checks, min $\frac3{560}$. Case A row bound: min $0$. Case B row bound under its proviso: min $0$.
- $d\ge\frac13\Rightarrow d'\ge\frac16$: 2,252 exact levels, min $\frac{49}{150}$.

No violation of any stated inequality. Outside the stated ranges the checks do fail, as they should: column exclusion fails for $d>\frac12$ or $d>\mu$ (1,782 cases; not claimed).

**Limitation.** Among the 7,686 exact levels, none with the rank floor has $d'\le d<\mu$ (all 1,371 gaining levels have $d\ge\mu$, the one-block grouping). So (2.1), (3.2), (3.3), $d'\ge d/2$ and Theorem 2 are verified only through their per-grouping ingredients and by proof, not on a certified non-losing level. This is structural, as the file says.

## 5. Final statement (Task 5)

**Missing hypothesis.** The Statement and the final Theorem quantify over piece families with "declared costs in $[0,2\lambda]$" and $\sum_iA_i=d_0[x=v][y=u]$. They do not say that $A_i$ factors row-wise through $c^{\rm row}_i$ bits and column-wise through $c^{\rm col}_i$ bits. L1's statement has this clause, and the proofs use it (existence of $i_1,i_2$). As literally written, (3.1) is false. Exact counterexample from the negative control: $3\times3$ unit grid, $K'=9$, $|\mathcal R|=9$, $\lambda=30$, $|I|=1$, declared costs $(0,0)$, $K=3$, $d=\frac1{60}$. Then $d'=\frac{163}{540}$ and the right side of (3.1) is $\frac{163}{540}+\frac7{4860}$. Eight such violations were found. Repair: add the factoring clause (or state the rank floor $\max_ic^{\rm row}_i,\max_ic^{\rm col}_i\ge2\lambda-\log_2|I|$ as the hypothesis). (Y$_D$) and (C) do not need it.

Otherwise the sentence carries its hypotheses: brute-force tables recomputed per query, one inner pair, worst-term accounting with charged enumeration, whole-line groups, one direction per term, ranges $d\le\mu$, $d\le\frac12$, $d\le\frac13$, $d\le\frac1{40}$ on the respective items.

**Uncovered** (the file lists these; confirmed): memoised tables; several inner pairs per level or per term; recursion inside a group; multi-rectangle pieces; sum-over-terms accounting; uncharged enumeration; groups that split lines; depth-dependent prefactors; $L>\max Y^G$ and the paper's additive terms (these only raise costs); translation from $K$ to a SAT parameter; realisability of $1/\ln K$; the growth law for $\frac1{40}<d\le\frac12$. Add: the factoring hypothesis above; conclusions untested on any certified non-losing level; the fourth row's threshold $73521$ not reproduced. The file's §8 uses "PROVED" and "COUNTEREXAMPLES REFUTED", which are not verdicts of CHECKLIST §5.

## 6. Verdicts

1. Units, conversions, one normalisation on both sides: **NO GAP FOUND IN CHECKS** {paper Def. 4, Lemma 1 proof and Cost, (43), Theorem A(b) opened and quoted; four conversions recomputed}.
2. (A$_D$), (T), (3.1), pure-term floor (3.2)–(3.3), $d'\ge d/2$, $d\ge\frac13$ case: **NO GAP FOUND IN CHECKS** {re-derivation; $1.03\cdot10^6$ exact grouping checks; 5,127 exact levels} under the rank floor.
3. (Y$_D$): **NO GAP FOUND IN CHECKS** {straight-pair floor $c_{\alpha\alpha'}\ge\lambda$; fewer than $K$ nonempty groups; unbalanced groupings; zero-cost pieces; $K>$ lines; all groupings}.
4. Lemma (C): **NO GAP FOUND IN CHECKS** {injection re-derived, sharper form; 8,024 levels, ratio $\le0.735$}.
5. Theorem 2 and growth law: **NO GAP FOUND IN CHECKS** {line-by-line; constants; per-grouping ingredients}. Conclusions not testable exhaustively.
6. Theorem 3: **NO GAP FOUND IN CHECKS** {own unrolling incl. losing levels, $K'<K$, base case, all $d>0$; exact countermodel table; scalar search}. No new scalar chain with $d\ln K\to0$; none can exist in the system.
7. Refutation of the A-VGC counter-chain: **confirmed**, exact, by (Y$_D$) at every level with $d'\le d\le\frac12$.
8. Final sentence as written: **COUNTEREXAMPLE** to (3.1) as literally quantified (declared costs not tied to the pieces; $3\times3$ grid above). Hygiene, repaired by one clause.
9. Everything in "Uncovered": **UNPROVED DEPENDENCY** for any reading beyond the stated model.

**Overall: NO GAP FOUND IN CHECKS** {items 1–7} for the per-level inequalities and Theorem 3 in Def. 4 units, in the stated model, once the factoring clause is added. **Remaining risk:** (a) no certified non-losing level exists in exhaustive range, so Theorem 2 and (3.3) rest on proof plus ingredient checks; (b) the model's restrictions (brute-force recomputed tables, one inner pair, single-rectangle pieces, charged enumeration); (c) author and auditor are of the same model family, and "no gap found" proves nothing by itself. Nothing here bears on P vs NP.

**Recommended status line:**
`Status: open — audit (2026-11-15, audit/reports/vanishing-gain-chains-def4-audit.md, paper re-opened): units verified against Def. 4, Lemma 1 (Cost) and (43) — one normalisation per K²·(edge length) on both sides of every level; (A_D), (Y_D), Lemma (C) 4|R| ≤ K'·A_max·B_max, (3.1), (3.3), Theorem 2 (K'(1−δ)² > (361/400)K²(δ+(μ−d)/(dK)) for d' ≤ d ≤ 1/40) and Theorem 3 (d ≥ 1/(40·max{2, ln(9K/20)}) invariant; in fact d_ℓ·m(K_ℓ) ≥ min{1/40, d_0·m(K_0)}) NO GAP FOUND; the earlier counter-chain K'=K+1, d~c/K is excluded by (Y_D) at every level; no scalar chain with d·ln K → 0 exists in the system. Correction: the statement must add that each piece factors row-/column-wise through its declared costs (without it (3.1) is false: 3×3 unit grid, |I|=1, costs (0,0), K=3, d=1/60). Model: brute-force tables recomputed per query, one inner pair per level, single-rectangle pieces, charged enumeration, whole-line groups. Not covered: memoised tables, several inner pairs, inner recursion, multi-rectangle pieces, sum accounting. Conclusions of Theorem 2 untested on certified non-losing levels (none exists in exhaustive range).`
