# Audit of `attempts/vanishing-gain-chains.md`

Auditor: checking agent (Claude Fable 5.2 subagent), 2026-11-15. Adversarial audit, same model family as the author. No code shared with the author's scripts.

**Read.** `audit/CHECKLIST.md`; the file under audit (all); `lemma1-adaptive-squaring-search.md` §1, §3 (L1) and its audit (A-L1); `beyond-scheme-floor.md` §4 (Theorem 4.1, Lemma 4.2) and the audit's verdicts on them. The manuscript `eth/paper.pdf` was **not** re-opened; the cost model is taken as audited in A-L1 §1.

**Auditor's scripts** (all `python3 -I`), in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit_vgc/`: `small.py` (exact integers, rectangle-count bookkeeping, every grouping, exhaustive terms where feasible), `nodelevel.py` (node-level brute force of the line-pair costs), `hunt.py` (heavy-line hunt on large levels), `scalar_audit.py` (countermodels, Theorem 3). Author's scripts were read, not relied on.

**Checklist.** §0: restricted-model statement, no claim about Part 1/Part 2, correctly declared; two hygiene defects (range of $e$, units), see §1 and §5 below. §1–§3: not applicable (no separation, no algorithm). §4: (A), the anchored pair lever, (P), Lemma 4.2 and Theorem 4.1 were re-derived or re-checked here. §5: verdicts in §6.

---

## 1. Proposition 1, inequality (1.1)

*Pigeonhole.* A grouping is a partition of the lines of one direction into at most $K$ blocks, so $\sum_\gamma V_\gamma=K'$ over at most $K$ blocks and $x_G=\max_\gamma V_\gamma/K'\ge1/K$. Empty blocks only help. This holds for every grouping of either direction, hence for $x=\min(x_{\rm row},x_{\rm col})$ on the adversarial term of Theorem 4.1. Legitimate.

*Combination.* Theorem 4.1 with $\rho_{\rm eff}\ge\frac12-\theta$ reads $e'\ge e(1-\phi/2)+(1-e)(x+\theta\phi)-8e\lambda/N$, and $8e\lambda/N=8e/(K'(K'-1))$ with $N=K'(K'-1)\lambda$. Units are consistent. Replacing $x$ by $1/K$ and $\theta\phi$ by $0$ is valid **only if $1-e\ge0$**.

**Defect (hygiene, repairable).** The statement quantifies over "every inner pair $(K,e)$, $K\ge2$" and (1.1) is announced for "every level". For $e>1$ it is false. Any level, $K=2$, $e=10$, $\phi=0$: the one-block grouping costs $N$, so $e'\le1$, while (1.1) claims $e'\ge\frac{11}2-o(1)$. (`small.py` finds 5,606 violations at $e=3$ on levels with exhaustive terms.) Chains can in principle pass through $e_\ell>1$, and Theorem 3's case "$e>\frac13$" uses (1.1) there. Repair, one line: for fixed level and $K$, every cost $x_GN+eK^2\max Y$ is nondecreasing in $e$, so $e'(K,e)\ge e'(K,1)$, and the file's argument at $e=1$ gives $e'\ge\min\{1,\frac16\}$.

**Slip.** "For $K=2$, $x\ge\frac12$ and (1.1) gives $e'>e$" is wrong as justified. At $K=2$, $e=\frac13$, $K'=3$, $\phi=1$ the right side of (1.1) is $\frac1{18}<e$. The claim itself is true by the pure-term inequality: $e'\le e$ forces $e\phi\ge\delta e+(1-e)/2$, so $e\ge\frac13$ with equality only if $\phi=1$, and $\phi<1$ always (straight edges are unpaired). `small.py`: 4,272 exact $(K=2,e\le\frac13)$ cases, minimum of $e'-e$ is $+0.44$.

Numerics: (1.1) for $e\le1$ holds in all cases, minimum slack $+0.0056$.

## 2. Pure-term floor (1.2)

Re-derived. Under $\iota\equiv i_1$, (A) gives for every row grouping $\theta\phi+\mathrm{cost}/N\ge e+x_G(1-e)+\theta\phi(1-2e)>e$ (needs $e\le\frac12$). So some column grouping $G'$ has
$$e(1-\delta)\ \ge\ \theta\phi+x_{G'}(1-e)+e(1-\phi).$$
With $x_{G'}\ge1/K$: $\phi\ge\delta+\frac{1-e}{eK}=p_0$ and $\theta<e$. With $x_{G'}\ge x^*_{\rm col}$: $x^*_{\rm col}\le e(\phi-\delta)/(1-e)$. Symmetric for rows. Lemma 4.2 then gives $\phi(K'-1)\le2K'^2e^2(\phi-\delta)^2/(1-e)^2$, and $(\phi-\delta)^2/\phi$ has derivative $(\phi-\delta)(\phi+\delta)/\phi^2\ge0$, so its value at $\phi=1$ bounds it. Hence $2e'^2K'^2\ge(1-e)^2(K'-1)$. Correct.

The remark about A-L1 §5 is accurate. That audit wrote $\delta(K'-1)\le4.5e^2(1-\delta)^2K'^2$, i.e. it inserted $\phi\ge\delta$ on the left. Its countermodel $e=100/(K+300)$, $K'=K+1$ violates the correct inequality at every level from $K=19598$ (confirmed, §4).

## 3. Theorem 2

**Line by line.**

- $\theta<e\le\frac1{40}$ and $K<K'$: from §2 and (Y). Correct.
- Every crossing has either two nodes or no node on $\alpha_1$, so $\mathcal R_1=\bigcup_{\alpha'}\mathcal R(\alpha_1,\alpha')$ and the fibres are disjoint.
- Fibre count. The two diagonals of a crossing in $\mathcal R_1$ are distinct node pairs joining $\alpha_1$ to its complement, and no diagonal is used twice. So $2|\mathcal R_1|\le A_{\max}(K'-A_{\max})$ and $4\lambda|\mathcal R_1|/N\le2x^*(K'-A_{\max})/(K'-1)\le2x^*$. Correct.
- Column exclusion. At least $|\mathcal R|-p|\mathcal R_1|$ crossings carry $i_2$, so $\frac{2e}N\sum_qc^{\rm col}\ge e(1-2\theta)(\phi-p\cdot4\lambda|\mathcal R_1|/N)$. Adding $\theta\phi$, (A) and $x_{G'}\ge1/K$:
$$\theta\phi+\frac{\mathrm{cost}_{\rm col}}N\ \ge\ e+\frac{1-e}K+\theta\phi(1-2e)-e(1-2\theta)\,p\,\frac{4\lambda|\mathcal R_1|}N\ \ge\ e+\frac{1-e}K-2e\,p\,x^* .$$
This exceeds $e(1-\delta)$ iff $2px^*<p_0$. Correct. It uses the additive table term (through (A)) and the enumeration charge $\theta\phi$.
- Case A ($p=1$, no rounding). $c_{\alpha_1\alpha'}=\lambda A_{\max}A_{\alpha'}-m(2\lambda-c^{\rm row}_{i_1})\ge\lambda A_{\max}A_{\alpha'}-4\lambda\theta m\ge\lambda(1-2\theta)A_{\max}A_{\alpha'}$ by $m\le A_{\max}A_{\alpha'}/2$. With $V_{\gamma_2}\ge(K'-V_{\gamma_1})/(K-1)$ (valid with empty blocks) and $(K'-V_{\gamma_1})/(K'-1)\ge1-x_G$: $\mathrm{cost}_{\rm row}\ge x_G+h(1-x_G)$, $h=e(1-2\theta)Kx^*$. A cost $\le e<1$ forces $h<e$. Correct.
- Case B. $p=0.9p_0/(2x^*)\le0.9$; $pA_{\max}=0.45p_0K'$ ($x^*$ cancels); proviso $p(1-2\theta)A_{\max}\ge0.4275\cdot39\cdot K'/K>16\ge4$; $h^*=0.225(1-2\theta)eKp_0\ge0.2137\cdot39\,e>8e$. L1's (P) was proved for arbitrary $p\in(0,1]$ (the derivation never uses $p=\delta/2$). So every row grouping costs $>e$. Correct. Hence Case B never occurs, and in fact $2x^*<p_0$ as well.
- (ii): $\phi(K'-1)<\frac{800}{361}K'^2/K^2$, $\phi\ge p_0$, $1-1/K'\ge\frac23$, $\frac{361}{800}\cdot\frac23=0.3008$, $0.3\cdot39=11.7$. Correct.

**Quantifier.** $\alpha_1$, $i_1$, $i_2$ depend on the level only. In Case A the term is $\iota_1$. In Case B, $p$ depends on $p_0$, hence on $e'$, which is a number attached to the level (a maximum over all terms). No dependence on direction or grouping. One can even avoid $e'$: replace $p_0$ by $q_0=(1-e)/(eK)\le p_0$ throughout; the proof goes through verbatim and the designated term is then a function of $(\text{level},K,e)$ only. No slip found.

**Role of $\theta$ and of $e\le\frac1{40}$.** $\theta<e$ comes from the *charged* enumeration; if $|I|^{|\mathcal R|}$ is absorbed into a polynomial (as the paper does at fixed $\lambda$), $\theta$ small becomes a hypothesis. The bound $\frac1{40}$ is used only for $1-2\theta\ge\frac{19}{20}$ and for Case B ($h^*>e$ and the proviso), which need roughly $e\lesssim0.09$; it is not sharp. The constant $\frac{20}{19}$ is correct.

**Independent tests.**

- `nodelevel.py`: my count-level line-pair costs equal a node-level brute force on 400 levels.
- `small.py` (seeds 1, 11–14): 1,819 levels ($r,s\le6$; unit, random, sparse, heavy row, heavy cross, $2\times6$/$6\times2$/$3\times6$ grids; maximal and thinned pairings; $\lambda\in\{1,2,3,7,30\}$; pieces at the rank floor with $\theta\in[0,\frac12]$ and the synthetic $\theta=0$ family; $K\in\{2,\dots,6,8,12,r-1,r,r+1,s,K'-1,K'\}$; $e\in\{\frac1{60},\frac1{40},\frac1{20},\frac1{10},\frac15,\frac13,\frac25,\frac12,\frac34,1,3\}$; $p\in\{1,\frac9{10},\frac12,\frac13,\frac17,\text{random}\}$, $i_1$ placed in fixed and in random order inside fibres), **all** groupings of both directions; 712 levels with all terms enumerated (exact $e'$). About $2.2\cdot10^8$ exact checks. Minimum slack $\ge0$ for: (A) on every term and grouping, (T), (Y), fibre count ($\ge2$), column exclusion ($\ge+5.6\cdot10^{-5}$ before, $\ge+3.9\cdot10^{-3}$ after $x\ge1/K$), Case A row bound (0, at the one-block partition), (P) with the Case B proviso, both pure-term bounds, Lemma 4.2, (1.1) for $e\le1$.
- No level in this range has $e'\le e\le\frac12$ (0 of the exact cases), so conclusions (i), (ii), (1.2) are **not** tested by exhaustive search. This is forced: $e'\le e\le\frac1{40}$ needs $x^*\le\frac1{39}$ in both directions, hence $\ge39$ lines each way and $K\ge39$.
- `hunt.py`, the requested hunt. For a heavy line the proof designates one term (the $q_0$-version above). A grouping of either direction with $\theta\phi+\mathrm{cost}\le e$ on that term would be a counterexample to the proof. Searched with about a dozen constructed groupings per direction plus local search, exact arithmetic, both bounds asserted on every grouping found.
  - $e\in\{\frac1{40},\frac1{60},\frac1{200}\}$, $K\in\{40,45,60\}$, 981 levels: unit grids with $r\in\{K-1,K,K+1,2K\}$, heavy row and heavy cross with $h\in\{2,5,20\}$, thin columns ($s=20,30$), random occupancy, four piece families (rank floor $(2\lambda-1,0),(0,2\lambda-1)$; $\theta=0$; mixed; degenerate). 1,620 heavy (level, direction) cases, minimum value $1.60\,e$. This regime is weak: (1.1) already forbids a gain for $K<78$.
  - To make the test bite, $e\in\{\frac1{12},\frac1{14}\}$ (where the proof's arithmetic still goes through for small $\theta$), $K\in\{26,30,36\}$, $r\in\{K,K+1,2K-1,2K,2K+1,3K\}$, heavy rows $h\in\{2,3,5,20\}$, rows at the threshold ($x^*K\in[0.98,1.3]$), crosses; 2,706 levels. The search **does** find cheap groupings on the designated term in 506 non-heavy cases (down to $0.75\,e$), and in **none** of the 2,522 heavy cases (minimum $1.115\,e$; 566 threshold cases, minimum $1.28\,e$).
  
  No counterexample. The search over groupings on large levels is heuristic, so this is consistency, not proof.

## 4. Growth law and Theorem 3

Arithmetic of the growth law: checked in §3.

**Unrolling (own).** $f(K)=\kappa/m(K)$ is nonincreasing; $K^2/m(K)$ is increasing. Claim: one level maps $\{e\ge f(K)\}$ into $\{e'\ge f(K')\}$.

- Losing or neutral level ($e'\ge e$), $K'\ge K$: $e'\ge e\ge f(K)\ge f(K')$. $K'<K$: by (Y), $e'\ge\min\{1,eK^2/K'^2\}\ge f(K')$. So levels on which $e$ increases, and non-monotone $K_\ell$, are handled.
- Gain, $e>\frac1{40}$: $e'\ge e/2>\frac1{80}$ for $e\le\frac13$, $K\ge3$ ($K=2$: no gain, §1); $e'\ge\min\{\frac16,e/4\}$ for $\frac13<e\le1$; $e>1$ by the monotonicity repair of §1. All $\ge\kappa/2\ge f(K')$.
- Gain, $e\le\frac1{40}$. (a) $K'\le363$: (1.2) gives $e'\ge0.0361$. (b) $K\le49$, $K'\ge364$: $e\ge\kappa/2$, $e'\ge e/2\ge\kappa/4>f(K')$. (c) $y=\ln(3K/20)>2$: $\frac{3}{20}\cdot0.3\cdot(\frac{20}3)^2=2$, so $Y'\ge2y+\ln2\delta$; and $Y'\ge y+\ln11.6$. On $[\frac14,\frac12]$ the ratio $(1-\delta)\ln\frac1{2\delta}/(1-2\delta)\le1.0397<y$; otherwise $\delta y<\frac3{4e}=0.276$ and $0.75\cdot2.45>0.276$. Correct.

Base case: the hypothesis $e_0\ge f(K_0)$; $e_0\ge\frac1{160}$ suffices for any $K_0$. `scalar_audit.py`: case (c) on a $6001\times5000$ grid, minimum $0.0$ (at $\delta=\frac12$); the full one-level step from the scalar consequences over $K\le10^{40}$, twelve values of $e/f(K)$ and $\approx450$ values of $K'$: minimum of $e'_{\min}/f(K')$ is $1-10^{-16}$. **The induction has zero slack at $\delta=\frac12$.**

Remark in the file's favour: the proof shows an invariant set, so it covers schemes in which a level calls *any* earlier pair, not only the previous one, as long as each level uses a single inner pair.

**Countermodels, exact rationals (own code).**

| chain ($K'=K+1$) | (1.1), $\phi=1$ | (S) | Thm 2(ii) |
|---|---|---|---|
| $e=1/K$, $K\ge2$ | violated for all $K\ge4$ | violated for all $K\ge4$ | violated at all levels with $e\le\frac1{40}$ ($K\ge40$) |
| $e=100/(K+300)$, $K\ge6$ | never | all $K\ge19598$ | all $K\ge3700$ |
| $e\approx0.75/\sqrt K$ (rational surrogate), $K\ge400$ | never | never | all $K\ge900$ |

As the file says. Levels with $e>\frac1{40}$ are not excluded, and need not be. The extremal-chain numbers $0.2086,\dots,0.1940$ were reproduced.

## 5. Is the conclusion stated with its hypotheses?

Mostly, with three corrections.

1. **Units (the main finding).** The model measures $e'$ against $K'(K'-1)\lambda$ and the inner exponent against $K^2L$ (A-L1 §1 item 2). A chain in consistent Def. 4 units is $d_{\ell+1}=e'(K_\ell,d_\ell)\,(1-1/K_{\ell+1})$. The file's chain feeds $e'$ itself, which overstates every later exponent ($e'$ is monotone in $e$). The file lists this as "changes constants only, not checked". As an inference from the file's stated results this is **invalid**: the chain $K_{\ell+1}=K_\ell+1$, $d_{\ell+1}=d_\ell\frac{K_\ell}{K_\ell+1}(1+\varepsilon_\ell)$, $\sum\varepsilon_\ell<\infty$, has $e'=d(1+\varepsilon)>d$ at every level, so every inequality of the file is vacuous on it, and $d_\ell=\Theta(1/K_\ell)$. This is the $1/K$ countermodel re-entering through the unit conversion. Theorem 2 gives $e'>e$ for $K'\le11K$ but no margin, and Theorem 3 has zero slack.
   Repair route (auditor's sketch, **not** machine-checked): rerun Theorem 2 under $e'\le e(1+\eta)$, $\eta\le1/(K'-1)$. Rows under $\iota\equiv i_1$ cost $\ge e+(1-e)/K>e(1+1/K)$; the pure term gives $\phi\ge\delta_D+\frac{1-2e}{eK}$; the column exclusion holds for $2px^*<\frac{1-2e}{eK}$; Case B is unchanged; Case A gives $(1-2\theta)Kx^*<1+\eta\le\frac32$. So $K'>0.13K^2(\delta_D+\frac{1-2e}{eK})$, and (Y) in Def. 4 units still forces $K<K'$. The $c/\log K$ conclusion then follows with other constants. Until written, Theorem 3 is a theorem about the model's mixed units only.
2. **Range of $e$**: restrict to $e\le1$ or add the monotonicity line (§1).
3. "Any level that does not lose has $K'\ge0.3K/e$" holds only for $e\le\frac1{40}$ and with $0.29$.

**Not covered** (the file lists the first four): memoised tables; several inner pairs per level, or a pair chosen per term or per direction; inner recursion on a group; multi-rectangle pieces; sum-over-$\iota$ accounting; enumeration not charged ($\theta<e$ is derived from the charge); groups that split lines; several piece families or cost pairs per level; Def. 4 units (item 1); depth-dependent polynomial prefactors; the translation from $K$ to a SAT parameter; running times as opposed to certified exponents; realisability (the bound $\Theta(1/\ln K)$ is for the scalar system).

## 6. Verdicts

1. Proposition 1, (1.1): **NO GAP FOUND IN CHECKS** {pigeonhole with empty blocks; combination with Theorem 4.1 in the $x=\min$ form; units; $\approx2\cdot10^8$ exact checks} for $0<e\le1$. For $e>1$: **COUNTEREXAMPLE** to (1.1) as quantified (hygiene; repaired by monotonicity in $e$). $K=2$ remark: **INVALID INFERENCE** as justified, claim true by the pure term.
2. Pure-term floor (1.2) and the remark on A-L1: **NO GAP FOUND IN CHECKS** {re-derivation; monotonicity of $(\phi-\delta)^2/\phi$; countermodel excluded from $K=19598$}.
3. Theorem 2: **NO GAP FOUND IN CHECKS** {fibre count; column exclusion; Case A; Case B with L1's (P) at general $p$; term fixed before direction and grouping, $e'$-free variant; constants; all groupings of 1,819 small levels; 4,142 heavy cases on large levels by heuristic grouping search}. Conclusions untested by exhaustive search (structurally out of reach).
4. Growth law, Theorem 3, countermodels: **NO GAP FOUND IN CHECKS** {own unrolling incl. losing levels, $K'<K$, base case, $e>1$ after repair; exact rationals for the three chains; extremal chain} — in the model's own mixed units.
5. Conclusion in Def. 4 units: **UNPROVED DEPENDENCY** at the file's item (4); "constants only" is an **INVALID INFERENCE** from the stated theorems (scalar countermodel above); repair sketched.

**Overall: NO GAP FOUND IN CHECKS** {above} for Theorems 2 and 3 as statements about the model of L1 §1 with $e\le1$; **remaining risk:** (a) the units repair is unwritten; (b) memoised tables, several inner pairs, inner recursion, multi-rectangle pieces, sum accounting, uncharged enumeration; (c) large-level evidence is heuristic; (d) the paper was not re-read for this audit; (e) one audit by an agent of the author's family; "no gap found" proves nothing by itself. Nothing here bears on P vs NP.

**Recommended status line:**
`Status: open — audit (2026-11-15, audit/reports/vanishing-gain-chains-audit.md): Prop. 1, pure-term floor, Theorem 2 (δ-free line-mass bound, K' > 0.3K²(δ+(1−e)/(eK)) for e' ≤ e ≤ 1/40) and Theorem 3 (e ≥ 1/(80·max{2, ln(3K/20)}) invariant under every level) NO GAP FOUND, in the model's own units (e' against K'(K'−1)λ, inner e against K²L), brute-force tables, sum accounting, charged enumeration, single inner pair, 0 < e ≤ 1. Corrections: (1.1) is false for e > 1 (add e ≤ 1 or monotonicity of e' in e); the K=2 remark does not follow from (1.1) (use the pure term); "Def. 4 units change constants only" is NOT implied by the stated theorems (scalar countermodel d_ℓ ~ c/K_ℓ, K_{ℓ+1} = K_ℓ+1, every level non-gaining in model units; Theorem 3 has zero slack) — needs Theorem 2 with tolerance e' ≤ e(1+1/(K'−1)), sketched in the audit, unwritten. Memoised tables, several inner pairs, inner recursion, multi-rectangle pieces: not covered.`
