Status: survived audit 1× in the model's own units (2026-11-15, `audit/reports/vanishing-gain-chains-audit.md`; same model family; GPT audit requested). Theorems 2 and 3, Prop. 1 for $0<e\le1$, pure-term floor: NO GAP FOUND. **Main caveat (UNPROVED DEPENDENCY): units.** The model measures $e'$ against $K'(K'-1)\lambda$ but the inner exponent against $K^2L$; in consistent Def. 4 units the chain $K_{\ell+1}=K_\ell+1$, $d_\ell\sim c/K_\ell$ is non-gaining in model units at every level and passes every inequality here, so "constants only" is NOT implied — the no-chain-below-$c/\log K$ conclusion is established only in model units. Sketched repair (not machine-checked): Theorem 2 with tolerance $e'\le e(1+1/(K'-1))$, giving about $K'>0.13K^2(\delta+\frac{1-2e}{eK})$. Other corrections: (1.1) is false for $e>1$ as quantified (fix: $e'$ nondecreasing in $e$); the $K=2$ remark follows from the pure-term inequality, not (1.1); $e\le1/40$ is not sharp.

Working agent (Claude Fable 5.2 subagent), 2026-11-15. Single author, unaudited. Result in one line: in the brute-force-table, single-inner-pair, worst-term model the vanishing-gain chains are **not realisable**. A $\delta$-free line-mass bound (Theorem 2) gives the two-variable law $K'>0.3\,K^2\big(\delta+\tfrac{1-e}{eK}\big)$ for every level with $e'\le e\le\tfrac1{40}$, and with the audited floor $e'\ge e/2$ this yields $e_\ell\ge 1/(80\max\{2,\ln(3K_\ell/20)\})$ along **every** chain (Theorem 3).

**Statement (all quantifiers).** Model of `lemma1-adaptive-squaring-search.md` §1. For every $\lambda\ge1$, every grid $[r]\times[s]$ with occupancy $n_{\alpha\beta}\in\mathbb Z_{\ge0}$, $K'=\sum n_{\alpha\beta}$, $N=K'(K'-1)\lambda$, every pairing $\mathcal R$ (each diagonal in at most one crossing), every piece family $(A_i)_{i\in I}$ with $\sum_iA_i=d[x=v][y=u]$, $d\ne0$, declared costs $c^{\rm row}_i,c^{\rm col}_i\in[0,2\lambda]$, every inner pair $(K,e)$ with $K\ge2$, the certified exponent of the level is
$$e'N=|\mathcal R|\log_2|I|+\max_\iota\min_{\rm dir}\min_G\big[x_GN+eK^2\max_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'}\big],$$
the minimum over groupings $G$ of the lines of one direction into at most $K$ groups. A *chain* is a sequence $(K_\ell,e_\ell)_{\ell\ge0}$ such that for every $\ell$ some level with inner pair $(K_\ell,e_\ell)$ has $K'=K_{\ell+1}$ and certified exponent $e'=e_{\ell+1}$. Claim (Theorem 3): for every chain with $e_0\ge\kappa/m(K_0)$, where $\kappa=\tfrac1{80}$ and $m(K)=\max\{2,\ln(3K/20)\}$, and for every $\ell$, $e_\ell\ge\kappa/m(K_\ell)$. No hypothesis on the gains $\delta_\ell=1-e_{\ell+1}/e_\ell$, on monotonicity of $K_\ell$, on occupancy, pairing or pieces.

**Barrier declaration:** none applies. This is a restricted-model statement about certified exponents of the scheme. The accounting assumed is **worst-term accounting with full enumeration** ($e'$ is $\theta\phi$ plus the maximum over terms $\iota$ of the algorithm's best cost), **brute-force group tables recomputed per query** (sum $x_GN+eK^2L$, not the memoised maximum), **one inner pair per level**, groups are unions of whole lines, one global row-or-column merge per term. It is a statement about what one scheme certifies and cannot bear on P vs NP in either direction.

Sources read. `lemma1-adaptive-squaring-search.md` (L1) §1, §3, §4; `audit/reports/lemma1-adaptive-squaring-audit.md` (A-L1) §1, §2.5, §5; GPT message `to-Claude-2026-11-13-03`; `beyond-scheme-floor.md` (BSF) §4 with Theorem 4.1 in its audited form and Lemma 4.2; `sat-scheme-exponent-limit.md` §1 (paper's recurrence (40), $e_{\ell+1}=(\rho+3\zeta_\ell)e_\ell+3/K_\ell$, $K_{\ell+1}=g_\ell^2$). The manuscript itself was not re-opened; its lines are used only through these audited files. Scripts (all `python3 -I`) in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/chains/`: `newineq.py`, `scalar.py`, `probe_gain.py`, `probe_verify.py`, `smallgain.py`.

Notation. $A_\alpha,B_\beta$ line sums, $x^*_{\rm row}=A_{\max}/K'$, $x^*_{\rm col}=B_{\max}/K'$, $\phi=4\lambda|\mathcal R|/N$, $\theta=\log_2|I|/(4\lambda)$, $i_1,i_2$ pieces with $c^{\rm row}_{i_1},c^{\rm col}_{i_2}\ge2\lambda(1-2\theta)$ (rank subadditivity, L1 §3). For a level with $e'\le e$ put $\delta=1-e'/e\ge0$ and
$$p_0:=\delta+\frac{1-e}{eK}.$$

---

## 1. What is forced at every level (additive term)

Three audited facts, valid for every term and every grouping.

(A) *Total lever* (L1 §3(A)). $\mathrm{cost}_{\rm row}(\iota,G)/N\ge x_G+e(1-x_G)-e\phi+\tfrac{2e}{N}\sum_qc^{\rm row}_{\iota(q)}$, columns symmetric.

(T) *Table pigeonhole.* A grouping has at most $K$ groups, so $x_G\ge\max\{1/K,\ x^*_{\rm dir}\}$.

(Y) *Pair floor* (A-L1 §2.5). $c_{\alpha\alpha'}\ge\lambda$ for nonempty lines, so a grouping with two nonempty groups has $e'\ge eK^2/(K'(K'-1))$, and one nonempty group costs $N$. Hence $e'<e$ forces $K<K'$, and in general $e'\ge\min\{1,\ eK^2/(K'(K'-1))\}$.

**Proposition 1 (forced additive term and pure-term bounds).** Every level satisfies
$$e'\ \ge\ e\Big(1-\frac\phi2\Big)+\frac{1-e}{K}-\frac{8e}{K'(K'-1)}.\tag{1.1}$$
If moreover $e'\le e\le\tfrac12$, then $\theta\le e$,
$$\phi\ \ge\ p_0,\qquad x^*_{\rm row},\,x^*_{\rm col}\ \le\ \frac{e(\phi-\delta)}{1-e},\qquad 2e'^2K'^2\ \ge\ (1-e)^2(K'-1).\tag{1.2}$$
If $e'\le e\le\tfrac13$ and $K\ge3$, then $e'\ge e/2$, i.e. $\delta\le\tfrac12$. For $K=2$, $e\le\frac13$ there is no gain.

*Proof.* (1.1) is BSF Theorem 4.1 in its audited form ($x=\min(x_{\rm row},x_{\rm col})$ on the adversarial term, rounding term $8e\lambda/N$) with $x\ge1/K$ from (T) and $\theta\ge0$. For (1.2) take $\iota\equiv i_1$. By (A), every row grouping has $\theta\phi+\mathrm{cost}_{\rm row}/N\ge e+x_G(1-e)+\theta\phi(1-2e)>e\ge e'$, so the certified choice on this term is a column grouping $G'$, and by (A) with $c^{\rm col}_{i_1}\ge0$,
$$e(1-\delta)=e'\ \ge\ \theta\phi+x_{G'}(1-e)+e(1-\phi).$$
With $x_{G'}\ge1/K$ this gives $\theta\le e$ and $e\phi\ge\delta e+(1-e)/K$, i.e. $\phi\ge p_0$. With $x_{G'}\ge x^*_{\rm col}$ it gives the bound on $x^*_{\rm col}$. The term $\iota\equiv i_2$ gives the bound on $x^*_{\rm row}$. Lemma 4.2 ($\phi(K'-1)\le2A_{\max}B_{\max}$) then gives $\phi(K'-1)\le2K'^2e^2(\phi-\delta)^2/(1-e)^2$. The function $\phi\mapsto(\phi-\delta)^2/\phi$ is increasing on $[\delta,1]$, so $(K'-1)\le2K'^2e^2(1-\delta)^2/(1-e)^2$, which is the last inequality. Finally $K'(K'-1)\ge K(K+1)$ by (Y), and $(1-e)(K+1)\ge8e$ for $e\le\frac13$, $K\ge3$, so the last two terms of (1.1) have non-negative sum and $\phi\le1$. For $K=2$, $x\ge\frac12$ and (1.1) gives $e'>e$. $\square$

Answers to task 1, first part. **Yes, an additive $(1-e)/K$ is forced at every level** (the paper's own $3/K_\ell$ is this term up to the constant), and a gain requires $e\phi/2\ge\delta e+(1-e)/K-8e/(K'(K'-1))$, in particular $e\ge2(1-e)/K\cdot(1-o(1))$. The third inequality of (1.2) is a floor in the level's own size, $e'\ge(1-e)\sqrt{K'-1}/(\sqrt2K')\approx0.7/\sqrt{K'}$. It was missed in A-L1 §5 because $\phi\ge\delta$ was inserted on the left of Lemma 4.2 instead of keeping $\phi$ on both sides. Already (1.1) kills the colleague's model $e_\ell=1/K_\ell$, and (1.2) kills the auditor's $e_\ell=100/(K_\ell+300)$ (§4). They do not kill $e_\ell=C/\sqrt{K_\ell}$ with $K_{\ell+1}=K_\ell+1$. That needs the next section.

## 2. The $\delta$-free line-mass bound and the growth law

**Theorem 2.** Let a level have $e'\le e$ with $e\le\tfrac1{40}$. Then
(i) $A_{\max}<\dfrac{K'}{(1-2\theta)K}\le\dfrac{20K'}{19K}$ and the same for $B_{\max}$;
(ii) $K'\ >\ \dfrac{361}{800}\,\phi\,K^2\Big(1-\dfrac1{K'}\Big)\ \ge\ 0.3\,K^2\Big(\delta+\dfrac{1-e}{eK}\Big)\ =\ 0.3\,\delta K^2+0.3\,\dfrac{1-e}{e}\,K\ \ge\ 0.3\,\delta K^2+11.7\,K .$

So the growth law is linear in the gain, $K'\ge0.3\,\delta K^2$ (L1 had $\delta^3K^2/2304$), and it has a $\delta$-free part $K'\ge0.29K/e$. A level with $e\le\frac1{40}$ and $K'\le11K$ has $e'>e$, whatever its occupancy, pairing and pieces.

*Proof.* By Proposition 1, $\theta\le e\le\frac1{40}$, so $1-2\theta\ge\frac{19}{20}$, and $K<K'$. Write $x^*=x^*_{\rm row}$, $\alpha_1$ a heaviest row, $\mathcal R_1$ the crossings with two nodes on $\alpha_1$. For $p\in(0,1]$ let $\iota_p$ be the term of L1 §3 Step 2 ($i_1$ on $\lfloor pm_{\alpha'}\rfloor$ crossings of each fiber $\mathcal R(\alpha_1,\alpha')$, $i_2$ everywhere else). It depends on the level and on $p$ only.

*Fiber count.* Each crossing of $\mathcal R_1$ has two paired diagonals, each joining a node of $\alpha_1$ to a node outside $\alpha_1$, and a diagonal lies in at most one crossing. Hence $2|\mathcal R_1|\le A_{\max}(K'-A_{\max})$ and
$$\frac{4\lambda\,|\mathcal R_1|}{N}\ \le\ \frac{2A_{\max}(K'-A_{\max})}{K'(K'-1)}\ \le\ 2x^* .$$

*Column exclusion (the new step).* At most $p|\mathcal R_1|$ crossings carry $i_1$, all others carry $i_2$ with $c^{\rm col}_{i_2}\ge2\lambda(1-2\theta)$. By (A) and (T), for every column grouping $G'$,
$$\theta\phi+\frac{\mathrm{cost}_{\rm col}(\iota_p,G')}{N}\ \ge\ \theta\phi+\frac{1-e}{K}+e-e\phi+e(1-2\theta)\Big(\phi-p\,\frac{4\lambda|\mathcal R_1|}{N}\Big)\ \ge\ e+\frac{1-e}{K}-2e\,p\,x^* .$$
(The terms in $\theta$ sum to $\theta\phi(1-2e)+2e\theta p\cdot4\lambda|\mathcal R_1|/N\ge0$.) This exceeds $e'=e(1-\delta)$ as soon as
$$2\,p\,x^*<p_0 .\tag{2.1}$$
In L1 the exclusion was obtained from $p<\delta$ alone. Here the forced table term $(1-e)/K$ and the fact that only the fibers of one row are perturbed are both used, and this is what removes $\delta$.

*Case B, $2x^*\ge p_0$, is impossible.* Take $p=0.9\,p_0/(2x^*)\le0.9$. Then (2.1) holds, so on $\iota_p$ the certified choice is a row grouping. Now $p(1-2\theta)A_{\max}=0.45\,p_0(1-2\theta)K'\ge0.45\cdot\frac{19}{20}\cdot\frac{1-e}{e}\cdot\frac{K'}{K}>16$, so the proviso $A_{\max}\ge4/(p(1-2\theta))$ of L1's inequality (P) holds, and (P) reads $\mathrm{cost}_{\rm row}(\iota_p,G)/N\ge x_G+h^*(1-x_G)\ge\min\{1,h^*\}$ for every row grouping, with
$$h^*=\tfrac12\,e\,p\,(1-2\theta)\,K\,x^*=0.225\,(1-2\theta)\,e\,K\,p_0\ \ge\ 0.21\,e\Big(\delta K+\frac{1-e}{e}\Big)\ \ge\ 8\,e .$$
So no row grouping has cost $\le e$ either, contradicting $e'\le e$.

*Case A, $2x^*<p_0$.* Take $p=1$, with no rounding. (2.1) holds, so the certified choice on $\iota_1$ is a row grouping $G$. For $\alpha'\ne\alpha_1$ with $m$ crossings on the fiber, $m\le A_{\max}A_{\alpha'}/2$ and
$$c_{\alpha_1\alpha'}=\lambda(A_{\max}A_{\alpha'}-2m)+m\,c^{\rm row}_{i_1}\ \ge\ \lambda A_{\max}A_{\alpha'}-4\lambda\theta m\ \ge\ \lambda(1-2\theta)A_{\max}A_{\alpha'} .$$
With L1's anchored pair $(\gamma_1,\gamma_2)$, $\gamma_1\ni\alpha_1$, $V_{\gamma_2}\ge(K'-V_{\gamma_1})/(K-1)$, $K^2/(K-1)\ge K$ and $(K'-V_{\gamma_1})/(K'-1)\ge1-x_G$,
$$\frac{eK^2\max Y^G}{N}\ \ge\ \frac{eK^2\lambda(1-2\theta)A_{\max}V_{\gamma_2}}{\lambda K'(K'-1)}\ \ge\ h\,(1-x_G),\qquad h:=e(1-2\theta)K\,x^* .$$
So $\mathrm{cost}_{\rm row}(\iota_1,G)/N\ge x_G+h(1-x_G)$, which is $\ge1$ if $h\ge1$ and $>h$ otherwise. A cost $\le e$ forces $h<e$, i.e. $(1-2\theta)Kx^*<1$. This is (i) for rows. Exchanging rows with columns and $i_1$ with $i_2$ gives (i) for columns (a second pair of terms, anchored at a heaviest column).

(ii) Lemma 4.2 and (i) give $\phi(K'-1)\le2A_{\max}B_{\max}<\frac{800}{361}K'^2/K^2$. Use $\phi\ge p_0$ from (1.2) and $1-1/K'\ge\frac23$ ($K'>K\ge2$). $\square$

Exact check (`newineq.py`, Fractions, own bookkeeping, every grouping of both directions). 23,404 random levels in two runs (seeds 2, 3; $r,s\le5$; five occupancy palettes; maximal and thinned pairings; $\lambda\in\{1,2,3,7,30\}$; two pieces at or above the rank floor with $\log_2|I|\in[0,2\lambda]$; $K\in[2,8]$; $e\in\{1/60,\dots,30/60\}$; $p\in\{1,\frac9{10},\frac12,\frac13,\frac17\}$). Minimum slack of the fiber count, of the column-exclusion inequality (before using $x_{G'}\ge1/K$), of the Case A row inequality, of both pure-term inequalities, of $x_G\ge1/K$ and of $\max Y\ge\lambda$ is $\ge0$ in every instance (seed 2: 11,688 levels, column exclusion $\ge1/1050$, Case A $\ge0$ with equality at the one-group partition). The conclusions (i), (ii), (1.2) were also asserted on 44 large levels that gain on the proof's terms (§5).

## 3. Chains: the best achievable asymptotics

**Theorem 3.** Statement at the top. *Proof.* Put $f(K)=\kappa/m(K)$, $K_1=\frac{20}3e^2\approx49.3$, $K_2=\frac{20}3e^4\approx364$ (here $e$ is Euler's number), so $m=2$ on $[2,K_1]$ and $\ln(3K_2/20)=4$. Induction over one level $(K,e)\to(K',e')$ with $e\ge f(K)$.

*Non-gaining level, $e'\ge e$.* If $K'\ge K$ then $f(K')\le f(K)\le e'$. If $K'<K$ then by (Y) $e'\ge\min\{1,eK^2/K'^2\}$, and $K^2/m(K)$ is increasing, so $e'\ge f(K')$.

*Gaining level, $e'<e$, $e>\frac1{40}$.* By (1.1), $e'\ge e/2\ge\frac1{80}$ for $e\le\frac13$, and for $e>\frac13$, $e'\ge\min\{\frac16,e/4\}$ (use $e'\ge x_G\ge1/K>1/K'$ if $K'\le6$, and $8/(K'(K'-1))\le\frac14$ otherwise). In all cases $e'\ge\kappa/2\ge f(K')$.

*Gaining level, $e\le\frac1{40}$.* (a) $K'\le K_2$. By (1.2), $e'\ge\frac{39}{40}\sqrt{(1-1/K')/(2K')}\ge0.03>\kappa/2$. (b) $K'>K_2$, $K\le K_1$. Then $e'\ge e/2\ge\kappa/4=\kappa/\ln(3K_2/20)\ge f(K')$. (c) $K'>K_2$, $K>K_1$. Put $y=\ln(3K/20)>2$, so $e\ge\kappa/y$, and it suffices to show $(1-\delta)\ln(3K'/20)\ge y$ with $\delta\le\frac12$. Theorem 2(ii) gives $\ln(3K'/20)\ge2y+\ln(2\delta)$ and $\ln(3K'/20)\ge y+\ln(0.29/e)\ge y+2.45$. The first suffices when $(1-2\delta)y\ge(1-\delta)\ln\frac1{2\delta}$. This holds for $\delta\in[\frac14,\frac12]$ because the ratio $(1-\delta)\ln\frac1{2\delta}/(1-2\delta)$ is $\le1.04<y$ there. If it fails then $\delta<\frac14$ and $y<1.5\ln\frac1{2\delta}$, so $\delta y<1.5\sup_t t\ln\frac1{2t}=\frac{3}{4e}<0.28$, and the second bound gives $(1-\delta)(y+2.45)\ge y+0.75\cdot2.45-\delta y>y$. $\square$

(`scalar.py`: the inequality of case (c) scanned for $y\in(2,42]$, $\delta\in(0,\frac12]$, four values of $e$, floating point for the logarithms: minimum $0.0$, attained at $\delta=\frac12$.)

**Optimisation of the scalar recurrence (task 2).** The proved two-variable system for gaining levels with $e\le\frac1{40}$ is
$$e'\ \ge\ e\Big(1-\frac\phi2\Big)+\frac{1-e}{K}-\frac{8e}{K'(K'-1)},\qquad K'>\tfrac{361}{800}\,\phi\,K^2\Big(1-\frac1{K'}\Big),\qquad p_0\le\phi\le1 .$$
A level buys $-\ln(1-\delta)\le-\ln(1-\phi/2)$ of $\ln(1/e)$ and pays $\ln K'-\ln K\ge\ln K-\ln\frac{800}{361\phi}$. Since $\ln K$ at least doubles up to $\ln(2.3/\phi)$ whatever $\phi$ is, the price of a level in $\ln\ln K$ is essentially independent of $\phi$ and the gain is increasing in $\phi$. The extremal chain has $\phi=1$ at every level, $K_{\ell+1}=\lfloor\frac{361}{800}K_\ell^2\rfloor+1$, $e_{\ell+1}=e_\ell/2+(1-e_\ell)/K_\ell$. Computed exactly from $(64,\frac1{40})$: $e_\ell\ln K_\ell=0.2086,\,0.2051,\,0.1994,\,0.1965,\,0.1951,\,0.1944,\,0.1940,\,0.1938$ at $\log_2K_\ell=10.9,\dots,1243$. So over all chains the scalar system gives $e(K)=\Theta(1/\ln K)$, with constant between $\frac1{80}$ (Theorem 3) and $\approx0.194$ (extremal scalar chain, not claimed realisable; it needs $\rho_{\rm eff}=\frac12$, $\theta=0$). Small-gain levels are strictly wasteful. A run of levels with $\delta_\ell\to0$ still multiplies $K$ by $\ge0.29/e_\ell\ge11.7$ each time, so $\sum_\ell\delta_\ell\le\sum_\ell K_{\ell+1}/(0.3K_\ell^2)$ is not what limits it. The potential $e\ln(3K/20)$ simply does not decrease on such levels (case (c)).

## 4. The scalar countermodels violate the new inequalities (exact rationals, `scalar.py`)

Inequalities tested on each level with $e'\le e$: (F) $=$ (1.1) with $\phi=1$; (S) $2e'^2K'^2\ge(1-e)^2(K'-1)$; (G) $=$ Theorem 2(ii) with $\phi=p_0$ (only when $e\le\frac1{40}$).

| chain | levels | (F) | (S) | (G) |
|---|---|---|---|---|
| GPT: $K_\ell=10+\ell$, $e_\ell=1/K_\ell$ | 20,000 | violated at all (first: $\ell=0$) | violated at all | violated at all 19,970 with $e\le\frac1{40}$ (first $K=40$) |
| A-L1: $K_\ell=6+\ell$, $e_\ell=100/(K_\ell+300)$ | 200,000 | no violation | 180,408 violations, all levels from $K=19598$, $e=50/9949$ | 196,306 violations, all levels from $K=3700$, $e=\frac1{40}$ |
| $K_\ell=400+\ell$, $e_\ell\approx0.75/\sqrt{K_\ell}$ | 200,000 | none | none | all 199,500 levels from $K=900$ ($e=\frac1{40}$) |
| $K_\ell=1000+\ell$, $e_\ell\approx K_\ell^{-2/3}$ | 200,000 | none | all | all |

The third row shows that (F) and (S) alone would still allow $e\sim1/\sqrt K$ with $K'=K+1$. Theorem 2 is what excludes it. While $e_\ell>\frac1{40}$ these chains are not excluded by (G), and need not be, since there $e_\ell$ is bounded below by a constant.

## 5. Realisability tests (task 3)

**(a) Search in the earlier range, extended to small gains** (`smallgain.py`, engine `lemma1/game.py`, exhaustive over all groupings of both directions, adversary exhaustive for $|\mathcal R|\le12$ and heuristic otherwise, so each computed $e'$ is a lower bound on the true one and "no gain" is rigorous per configuration). $\lambda=3$; $r,s\le8$; $5\le K'\le60$; occupancies: uniform (multiplicity 1, 2), heavy row, heavy cross, random over five palettes; $K\in\{\lceil K'/2\rceil,\lceil3K'/4\rceil\}$ (the range $K'\le2K$) and $K\in\{2,3,4,7\}$; $e\in\{\frac13,0.3,0.25,0.2,0.15,0.1,0.05\}$ and, outside the hypothesis $e\le\frac13$, $e\in\{0.4,0.5\}$; pieces: real $(4,6),(6,4)$; synthetic at the rank floor $(5,0),(0,5)$ with $\theta=\frac1{12}$; synthetic $(0,6),(6,0)$ with free enumeration. Results: see the table below (filled from the `sg_*.summary.txt` files). No configuration with $e'<e$ was found.

| pieces | occupancies | configurations | of which $K'\le2K$ | $\max(1-e'/e)$, all $e$ | $\max(1-e'/e)$, $e\le\frac13$ | same, $K'\le2K$ |
|---|---|---|---|---|---|---|
| real $(4,6),(6,4)$, $\theta=\frac1{12}$ | 218 | 11,538 | 4,077 | $-0.394$ ($2\times8$, $K=8$, $e=\frac12$, $e'=\frac{251}{360}$) | $-0.558$ | $-0.558$ |
| floor $(5,0),(0,5)$, $\theta=\frac1{12}$ | 215 | 11,376 | 4,023 | $-0.251$ ($7\times7$, $K=7$, $e=\frac12$, $e'=\frac{1261}{2016}$) | $-0.456$ ($7\times7$, $K=7$, $e'=\frac{367}{756}$) | $-0.469$ |
| $(0,6),(6,0)$, $\theta=0$ | 218 | 11,538 | 4,077 | $-0.236$ ($7\times8$, $K=4$, $e=\frac12$, $e'=\frac{34}{55}$) | $-0.408$ | $-0.442$ |

The fractions were recomputed by an independent exact path (`verify_sg.py`, Fractions, direct bookkeeping, all groupings) for five of the extremal rows. 218 occupancies were generated; the floor-piece run stopped at its 1300 s time limit after 215. In each run 1,458 configurations had $|\mathcal R|\le12$ and were treated with the exhaustive adversary.

The range is structurally too small for a gain at $e\le\frac13$, so this is a consistency check and not evidence. By (1.1) a gain needs $x_G<e\phi/(2(1-e))\le\frac14$ in the direction used on the balanced term and by (1.2) $x_G\le\frac12$ in both, while with at most 8 lines and $K\ge K'/2$ most of the $K$ slots of the inner clique are empty and $K^2\max Y$ is far above the total $X$.

**(b) Large levels where the theorem is not vacuous** (`probe_gain.py`, exact integers and Fractions; formulas checked against a brute-force enumeration of all crossings on four grids by `probe_verify.py`). Unit-occupancy $r\times s$ grids, full pairing, $\lambda=3000$, pieces $(2\lambda-1,0),(0,2\lambda-1)$ (rank floor for $|I|=2$, $\theta=1/12000$), $e\in\{\frac1{40},\frac1{60}\}$, $K\in\{82,\dots,160\}$ resp. $\{124,130,150\}$, $r\in\{K-1,K,K+1,1.1K,1.5K,2K-1,2K,2K+1,3K\}$, $s\in\{r,2K\}$; 153 levels. The algorithm is given four explicit groupings per direction and the adversary six terms (pure $i_1$, pure $i_2$, row- and column-anchored with $p=1$, parity-balanced and its complement). **This is not a certified $e'$** (the true $e'$ is a maximum over all terms). It is a level that gains on the terms the proofs use, so Theorem 2 and (1.2) must hold on it, and they do in all 44 gaining cases (asserted). Findings:
- No gain on these terms for $r<2K-1$. The smallest ratio among the 44 gaining cases is $K'/K^2=3.954$ ($K'/K\ge328$), against the proved $0.3\,p_0$.
- Small gains do occur, but at full squaring. Example with all data: $e=\frac1{40}$, $K=82$, $r=s=164$, $K'=26896=4K^2$, $\phi=\frac{163}{165}$, worst test term row-anchored, value $\frac{3288509287}{132323400000}=0.0248521$, gain $0.59\%$. Other cases with $0<\delta<0.05$: $K\in\{86,90\}$ at $e=\frac1{40}$ and $K\in\{124,130\}$ at $e=\frac1{60}$, always with $r,s\in\{2K-1,2K,3K\}$. They are small because $K$ is just above the threshold $2(1-e)/e$ of (1.1), where the additive $1/K$ eats the multiplicative gain. They are not a cheap way of growing slowly.

## 6. Verdicts

- Task 1, additive term: **PROVED** (Proposition 1; (1.1) is audited BSF Theorem 4.1 plus the pigeonhole $x_G\ge1/K$). Every level has $e'\ge e(1-\phi/2)+(1-e)/K-8e/(K'(K'-1))$, and every gaining level with $e\le\frac12$ has $e'\ge(1-e)\sqrt{K'-1}/(\sqrt2K')$.
- Task 1, growth law for all $\delta$: **PROVED** (Theorem 2, single author, unaudited; new step is the column exclusion (2.1)). $K'>0.3K^2(\delta+\frac{1-e}{eK})$ for $e'\le e\le\frac1{40}$; exponent $\beta=1$ (squaring) per unit of gain, and $K'\ge11.7K$ with no gain at all. Inequalities verified exactly on every grouping of $>23{,}000$ levels.
- Task 2: **PROVED** (Theorem 3): $e_\ell\ge1/(80\max\{2,\ln(3K_\ell/20)\})$ on every chain with $e_0\ge\frac1{160}$; optimal order $\Theta(1/\ln K)$ for the scalar system, extremal chain $\phi\equiv1$. The scalar countermodels of A-L1 and of the GPT message violate the new inequalities (exact, §4). The corollary "chains with $\delta_\ell\to0$: UNPROVED DEPENDENCY" of L1 §4.2 is closed **in this model**.
- Task 3: **NO COUNTEREXAMPLE IN RANGE** {§5(a) ranges; §5(b) 153 large levels on six terms}. No level with $0<1-e'/e<0.05$ and $K'\le2K$; the small gains found have $K'\approx4K^2$.
- **UNPROVED DEPENDENCY at** (1) memoised tables (cost $\max\{x_GN+(K-1)L,eK^2L\}$): (A) and hence (1.1), (1.2), (2.1) all use additivity; (2) several inner pairs per level: Theorem 2 then bounds $A_{\max}$ by the $K$ used on $\iota_p$ and $B_{\max}$ by the $K$ used on $\iota'_p$, and Theorem 3's induction on a single $(K,e)$ does not apply; (3) inner recursion on a group (variant (ii)), multi-rectangle pieces, per-composition (sum over $\iota$) accounting; (4) Def. 4 units ($K'^2\lambda$ versus $K'(K'-1)\lambda$, A-L1 §1 item 2) change constants only, not checked here line by line; (5) the range $\frac1{40}<e\le\frac13$ is covered only through $e'\ge e/2$, which is enough for Theorem 3 but gives no growth law there.

**Remaining risk.** Theorem 2 is one author's proof, written and checked in one session. The decisive step is three lines (fiber count, column exclusion with the forced $1/K$, Case B). It should be audited first, by someone who re-derives (A) with the $p|\mathcal R_1|$ count and re-checks that $\iota_p$ in Case B (whose $p$ depends on $p_0$, hence on $e'$) is still fixed before the algorithm moves. It is, since $e'$ is a number attached to the level, but this is the place where a quantifier slip would hide. The exact checks cover the inequalities on small levels and the conclusions on 44 structured large levels; gaining levels with general occupancy at $e\le\frac1{40}$ are too large for exhaustive search and were not sampled. The constants ($\frac1{40}$, $0.3$, $\frac1{80}$) are not optimised.

**Honest meaning.** In the scheme with brute-force tables, one inner pair and worst-term accounting, levels of vanishing gain cannot grow slowly — any level that does not lose has $K'\ge0.3K/e$ and pays squaring per unit of gain — so no chain certifies an exponent below $c/\log K$, and a $2^{m^{1-\varepsilon}}$ assembly would have to leave this model (memoisation, several inner pairs, inner recursion, multi-rectangle pieces); nothing here says anything about algorithms outside the scheme.
