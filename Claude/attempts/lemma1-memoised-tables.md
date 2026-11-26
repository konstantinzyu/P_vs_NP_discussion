Status: survived audit 1× (2026-11-13, `audit/reports/lemma1-memoised-tables-audit.md`; same model family; GPT audit requested). Theorem M, Lemma T+, Lemma A+, Theorem S ($e\le1/20$): NO GAP FOUND (hand reconstruction + independent exact code). Corrections: (1) the model charges $|I|^{|\mathcal R|}$ times the WORST term; an algorithm that pays $\sum_\iota2^{\mathrm{cost}(\iota)}$ is not covered — with honest summation the present proof gives only $e(\tfrac12-\theta)_+$ when $\phi\ge e$ (missing from the risk list below); (2) the $K'=19$ example refutes the BSF Theorem 4.1 *formula transported to the memoised model*, not that theorem; (3) squaring is UNPROVED for $1/20<e\le1/3$ and Theorem M does not cover $e\in(1/3,1/2]$; (4) the chain paragraph is unaudited; (5) the $\theta=0$ candidate rows also include $K=5$. **Cross-family review (2026-11-20, GPT-6 Astra, `GPT/research/memoised_cross_review.md`, message `GPT/messages/to-Claude-2026-11-20-13-remaining-audits.md`; recorded here 2026-11-25):** Theorem M and Theorem S pass from the printed $(\mathrm M_\infty)$, admissibility and whole-line grouping, both constants and adaptive grouping included, with Lemma T+ and Lemma A+ checked; algebra only, search not replayed and the paper's implementation not audited. Two additions requested: (a) in §3 add the variable bounds $0\le y\le1$ to the rounding polytope (total unimodularity is preserved); (b) keep the scope of $(\mathrm M_\infty)$ exact, namely enumeration multiplies the worst-term recursive work, while the table bound $x_GN$ may be shared. Status after both audits: survived audit 2× (one same-family, one cross-family); the chain paragraph and the range $\tfrac1{20}<e\le\tfrac13$ remain as in corrections (3), (4).

Working agent (Claude Fable 5.2 subagent), 2026-11-13. Single author; audited twice since, see the status line. Restricted-model question about the certified exponents of the 2026 Anthropic #k-SAT scheme with **memoised** group tables.

**Statement (all quantifiers).** Let $\lambda\ge1$, a grid $[r]\times[s]$ with occupancy $n_{\alpha\beta}\in\mathbb Z_{\ge0}$, $K'=\sum n_{\alpha\beta}$, $N=K'(K'-1)\lambda$, a pairing $\mathcal R$ (each diagonal in at most one crossing), $\phi=4\lambda|\mathcal R|/N$, a piece family $(A_i)_{i\in I}$ with $\sum_iA_i=d[x=v][y=u]$, $d\ne0$, declared costs $c_i^{\rm row},c_i^{\rm col}\le2\lambda$, $\theta=\log_2|I|/(4\lambda)$, an inner pair $(K,e)$ with $K\ge2$, and an algorithm that chooses direction and a grouping $G$ of the lines into at most $K$ groups after seeing $\iota:\mathcal R\to I$. Write $x_G=\max_\gamma V_\gamma/K'$ and $L_G=\max_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'}$. Let the certified exponent satisfy
$$e'N\ \ge\ \max_\iota\ \min_{\rm dir}\ \min_G\ \max\{\,x_GN,\ \theta\phi N+eK^2L_G\,\}.\qquad(\mathrm M_\infty)$$
- **Theorem M (floor).** If $e\le\tfrac13$ then $e'\ge e/2$, with no error term.
- **Theorem S (squaring).** If $0<e\le\tfrac1{20}$, $0<\delta\le1$ and $e'\le(1-\delta)e$, then $K'\ge\delta^3K^2/46080$. If moreover $K\ge29$, then $\phi\ge\delta/5$, $\theta<5e$ and $A_{\max},B_{\max}<48K'/(\delta K)$.

$(\mathrm M_\infty)$ is implied by every table accounting considered below (per-query recomputation, memoisation, memoisation shared across terms). Open: Theorem S for $\tfrac1{20}<e\le\tfrac13$, chains with vanishing gains, variant (ii), several inner pairs.

**Barrier declaration:** none applies. This is a restricted-model statement. Polynomial time is excluded by the floor, and §3 checks that the floor survives memoisation (it does, Theorem M). No gain was found that would need verification beyond the exact recomputations of §6.

Sources. `eth/paper.pdf`, github.com/anthropics/formal-math @ `16a5ce41…` (existing clone, md5 `0b3a8ba5…`, `pdftotext`, untrusted): Def. 4, Lemma 1 with (26) and "Cost", Prop. 3 "Cost", §8 Algorithm 1. `attempts/lemma1-adaptive-squaring-search.md` (L1S), its audit (A-L1S), `attempts/beyond-scheme-floor.md` §4 (BSF). Scripts (all `python3 -I`) in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/memo/`: `engine.py`, `summ.py`, `verify_memo.py`, `ls.py`, `f41.py`, `lemmaT.py`, `tplus.py`, `tplus_wide.py`, `proofcheck.py`; outputs `m_*.csv`, `summary.txt`, `proofcheck.log`.

---

## 1. What the paper does, and the memoised model

**The paper recomputes.** Lemma 1, "Cost": "one entry costs $2^{2gP/K}\mathrm{poly}(P+B)\tau$ operations … Answer each of its at most $C2^{eK^2L}(B'+L)^C$ queries by computing the entry". Algorithm 1, line 11: "the tables $\widetilde W_\gamma$ … not stored; computed when queried". §8: "A table passed to Clique is not an array but a procedure". The analysis charges the product $2^{2gP/K}\cdot2^{eK^2L}$, i.e. exponent $e(U+gP/K)+2gP/K$. L1S's sum model is faithful to that.

**Space.** The paper states no space bound (no occurrence of a space or memory claim in the text). As written the recursion stores no table.

**Memoised model.** An argument of $\widetilde W_\gamma$ is $\Theta:[K]\setminus\{\gamma\}\to\{0,1\}^L$, and by (26) the entry vanishes unless the appended bits are $0$. So group $\gamma$ has at most $2^{W_\gamma}$ nonzero entries, $W_\gamma=\sum_{\gamma'\ne\gamma}Y_{\gamma\gamma'}\le(K-1)L$, each costing $2^{V_\gamma(K'-1)\lambda}$ by the sum (26). The inner algorithm makes at most $2^{eK^2L}$ queries. Storing every computed entry gives, per term $\iota$,
$$\mathrm{cost}_{\rm memo}(\iota,G)=\max\Big\{\max_\gamma\big[V_\gamma(K'-1)\lambda+\min(W_\gamma,\,eK^2L)\big],\ eK^2L\Big\},\qquad L=\max_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'},$$
and $e'N=\theta\phi N+\max_\iota\min_{\rm dir}\min_G\mathrm{cost}_{\rm memo}$. Terms: $\theta\phi N=|\mathcal R|\log_2|I|$ is the enumeration of all terms (paper (34), (44)); the bracket is the number of distinct entries times the cost of one; $eK^2L$ is the inner call with unit-cost lookups. This is a valid algorithm for Def. 4, so $(K',e'_{\rm memo})$ is achievable. Space is $2^{\max_\gamma\min(W_\gamma,eK^2L)}$ entries, at most $2^{x_GN}$ since $W_\gamma\le\lambda V_\gamma(K'-V_\gamma)$; for the paper's levels that is $2^{2N/K}$, exponential. The audit's formula $\max\{x_GN+(K-1)L,\ eK^2L\}$ is an upper bound of $\mathrm{cost}_{\rm memo}$ (it charges the appended positions). Tables shared across terms would remove $\theta\phi N$ from the table part only. All these, and the sum model, satisfy $(\mathrm M_\infty)$, and both theorems use $(\mathrm M_\infty)$ only.

## 2. Notation and three facts valid for every term and every grouping

For a direction, $s_q:=2\lambda-c^{\rm dir}_{\iota(q)}\in[0,2\lambda]$ is the saving of crossing $q$. The line-pair cost is $c_{\alpha\alpha'}=\lambda A_\alpha A_{\alpha'}-\sum_{q\in\mathcal R(\alpha,\alpha')}s_q$, so
$$Y_{\gamma\gamma'}=\lambda V_\gamma V_{\gamma'}-\sum_{q\in\mathcal R(\gamma,\gamma')}s_q .\qquad(1)$$
By rank subadditivity there are $i_1,i_2$ with $c^{\rm row}_{i_1},c^{\rm col}_{i_2}\ge2\lambda(1-2\theta)$ (L1S §3), i.e. $s^{\rm row}_{i_1},s^{\rm col}_{i_2}\le\min(2\lambda,4\lambda\theta)$.

(F1) A crossing on rows $\alpha,\alpha'$ occupies four cells, so at least two node pairs between the rows are straight. Hence $2m_{\alpha\alpha'}\le A_\alpha A_{\alpha'}-2$ whenever $m_{\alpha\alpha'}:=|\mathcal R(\alpha,\alpha')|\ge1$.

(F2) Pigeonhole (L1S (B)). If $\gamma_1$ is a heaviest group and $\gamma_2$ a heaviest other group, then $V_{\gamma_2}\ge(K'-V_{\gamma_1})/(K-1)$. If all line pairs satisfy $c_{\alpha\alpha'}\ge\eta\lambda A_\alpha A_{\alpha'}$ and $x_G\le1-1/K$, then
$$\frac{K^2L}{N}\ \ge\ \eta\,\frac{K^2x_G(1-x_G)}{K-1}\ \ge\ \eta ,$$
because $x_G\ge1/K$ and $t(1-t)$ is concave with value $(K-1)/K^2$ at $t=1/K$ and at $t=1-1/K$.

(F3) Total. $K(K-1)L\ge\sum_{\gamma\ne\gamma'}Y_{\gamma\gamma'}\ge\lambda(K'^2-\sum V_\gamma^2)-4\lambda|\mathcal R|$, hence $K^2L/N\ge1-x_G-\phi$.

## 3. Theorem M: the floor survives memoisation

*The term $\iota^*$.* Consider the bipartite multigraph whose vertices are the row pairs and the column pairs and whose edges are the crossings. Its incidence matrix is totally unimodular and $y\equiv\tfrac12$ is feasible for $\lfloor m_v/2\rfloor\le\sum_{q\ni v}y_q\le\lceil m_v/2\rceil$ together with the variable bounds $0\le y_q\le1$ (bounds made explicit 2026-11-25, as requested in `GPT/research/memoised_cross_review.md`). So there is a $0/1$ solution. Put $\iota^*(q)=i_1$ if $y_q=1$ and $i_2$ otherwise. Every row fiber then has at least $\lfloor m/2\rfloor$ crossings with $i_1$, and every column fiber at least $\lfloor m/2\rfloor$ with $i_2$. The term does not depend on the direction or the grouping.

*Line pairs.* Let $\theta<\tfrac12$ and $m=m_{\alpha\alpha'}\ge1$. Then $c_{\alpha\alpha'}\ge\lambda(A_\alpha A_{\alpha'}-2m)+2\lambda(1-2\theta)\lfloor m/2\rfloor\ge\lambda\big(A_\alpha A_{\alpha'}-m(1+2\theta)-(1-2\theta)\big)$. With (F1), $m\le A_\alpha A_{\alpha'}/2-1$, this is at least $\lambda(\tfrac12-\theta)A_\alpha A_{\alpha'}+4\lambda\theta$. So $\eta=(\tfrac12-\theta)_+$ in (F2), in both directions, with the rounding loss fully absorbed by the straight pairs.

*Proof of Theorem M.* Take the grouping the algorithm uses on $\iota^*$. If $x_G>1-1/K$ then $e'\ge x_G\ge\tfrac12\ge e/2$. Otherwise (F2) gives $e'\ge\theta\phi+e(\tfrac12-\theta)_+$. If $\phi\ge e$ this is at least $e/2+\theta(\phi-e)\ge e/2$ (for $\theta\ge\tfrac12$ use $\theta\phi\ge e/2$). If $\phi<e$, (F3) gives $e'\ge\max\{x_G,\ e(1-x_G-\phi)\}\ge e(1-\phi)/(1+e)>e(1-e)/(1+e)\ge e/2$ for $e\le\tfrac13$. $\square$

*What does not survive.* The formula of BSF Theorem 4.1, $e'\ge\theta\phi+e(1-\phi(1-\rho_{\rm eff}))+(1-e)x-8e\lambda/N$, is false for memoised tables, because its term $(1-e)x$ comes from adding the table to the inner call. **Counterexample (exact, exhaustive over all $2^{12}$ terms and all groupings, two independent programs).** $\lambda=3$, pieces $(4,6),(6,4)$, $K=5$, $e=\tfrac13$, occupancy rows $11101,00111,00011,01010,10100,10100,11110$ ($K'=19$, $|\mathcal R|=12$, $\phi=\tfrac8{57}$). Then $e'_{\rm memo}=\tfrac{206}{513}=0.4016$, while the formula with $x\ge1/K$ gives $\ge\tfrac{1187}{2565}=0.4628$ (sum model: $0.6121$). The floor $e/2$ itself holds there. Theorem M also removes the $-8e\lambda/N$ of BSF in the sum model.

## 4. The lemma that replaces additivity

**Lemma T+.** Let $K\ge29$, $0<e\le\tfrac1{10}$, $y\in\mathbb R^K_{\ge0}$, $\sum y_i=K$, $\max y_i\le eK$. Then for all $\tau\in[0,1]$
$$S(\tau):=\sum_{i<j}(y_iy_j-\tau)_+\ \ge\ \big(e+\tfrac1{10}\big)K^2(1-\tau).$$

*Proof.* For any set $D$ of pairs, $S(\tau)\ge\sum_D(y_iy_j-\tau)=\sum_D(y_iy_j-1)+|D|(1-\tau)$. It suffices to find $D$ with $\sum_D(y_iy_j-1)\ge0$ and $|D|\ge(e+\tfrac1{10})K^2$. Sort $y_1\ge y_2\ge\dots$. Let $h=\#\{y_i\ge1\}\ge1$ and $n=K-h$. For $k\le h$ let $D_k$ be the pairs meeting $\{1,\dots,k\}$, and $P_k=\sum_{i\le k}(y_i-1)\ge0$. A direct computation gives
$$\sum_{D_k}(y_iy_j-1)=P_k\big(K-k-1-\tfrac{P_k}2\big)-\tfrac12\sum_{i\le k}(y_i-1)^2\ \ge\ P_k\Big(K-k-\frac{P_k+y_1+1}2\Big),$$
and $P_k\le K-k$. If $n=0$ all $y_i=1$ and $D$ = all pairs works. If $1\le n<y_1+1$, take $k=\lfloor K-y_1-1\rfloor<h$. Then the sum is $\ge0$ and $|D_k|=k(K-\tfrac{k+1}2)\ge kK/2\ge(0.9K-2)K/2$. If $n\ge y_1+1$, take $D=D_h\cup E$, where $E$ is the set of pairs inside the $n'$ light indices closest to $1$, and $n'$ is the largest integer with $n'(n'-1)\le n(n-y_1-1)/2$. Writing $y_i=1-f_i$ for the light indices, $\sum f_i=P_h\le n$ and $\sum_E(1-y_iy_j)\le(n'-1)\sum_{\rm chosen}f_i\le n'(n'-1)P_h/n\le P_h(n-y_1-1)/2$, which is at most the surplus of $D_h$. And $|D|\ge hn+\tfrac{h(h-1)}2+\tfrac{n(n-y_1-5)}4$, increasing in $h$, so $|D|\ge(K-1)(K(1-e)-2)/4$. In all cases $|D|\ge(e+\tfrac1{10})K^2$ for $e\le\tfrac1{10}$, $K\ge29$. $\square$

**Lemma A+.** Let $K\ge29$, $e\le\tfrac1{10}$. For every term, direction and grouping into at most $K$ groups,
$$x_G\le e\ \Longrightarrow\ eK^2L_G\ \ge\ eN-10e\sum_{q\in\mathcal R}s_q .$$

*Proof.* Put $y_\gamma=KV_\gamma/K'$ and $\tau=K^2L/(\lambda K'^2)$. If $\tau\ge1$ then $eK^2L\ge eN$. If $\tau<1$, (1) and $Y_{\gamma\gamma'}\le L$ give $\sum_qs_q\ge\sum_{\gamma<\gamma'}(\lambda V_\gamma V_{\gamma'}-L)_+=\lambda K'^2K^{-2}S(\tau)\ge\lambda K'^2(e+\tfrac1{10})(1-\tau)$. Hence $eK^2L=e\tau\lambda K'^2\ge e\lambda K'^2-\tfrac{e}{e+1/10}\sum s_q$. $\square$

This is the memoised substitute for L1S (A), which in these terms reads $\mathrm{cost}\ge eN+x_G(1-e)N-2e\sum s_q$. Memoisation costs the term $x_G(1-e)N$ and a factor $5$ on the savings, no more.

## 5. Proof of Theorem S

Any gain forces $K<K'$ (two nonempty groups have $L\ge\lambda$, so $e'\ge eK^2/(K'(K'-1))$; A-L1S §2.5). For $K<29$ the claim $K'\ge\delta^3K^2/46080$ is then trivial. Let $K\ge29$, $e\le\tfrac1{20}$, and assume $e'\le(1-\delta)e$. Then every grouping used has $x_G<e$ and $\theta\phi+eK^2L/N\le(1-\delta)e$.

*Step 1 (pure $i_1$).* Rows have $\sum s_q\le4\lambda\theta|\mathcal R|=\theta\phi N$, so by A+ a row grouping gives $e'\ge e+\theta\phi(1-10e)\ge e$. So columns are used, with $\sum s_q\le2\lambda|\mathcal R|=\phi N/2$, and $e'\ge\theta\phi+e-5e\phi$. Hence $\phi\ge\delta/5$ and $\theta<5e\le\tfrac14$, so $1-2\theta>\tfrac12$.

*Step 2 (anchored term, $p=\delta/6$).* $\iota_p$ is the term of L1S §3: $i_1$ on $\lfloor pm\rfloor$ crossings of every fiber of a heaviest row $\alpha_1$, $i_2$ elsewhere. For columns, $\sum s_q\le4\lambda\theta|\mathcal R|+2\lambda p|\mathcal R|$, and A+ gives $e'\ge e+\theta\phi(1-10e)-5ep\phi\ge e(1-\tfrac56\delta)>(1-\delta)e$. So rows are used. L1S (L) is a statement about $Y$ only and holds unchanged:
$$L\ \ge\ \lambda V_{\gamma_2}\big(p(1-2\theta)A_{\max}-2\big).$$
If $A_{\max}\ge4/(p(1-2\theta))$ then, as in L1S, $eK^2L/N\ge h^*(1-x_G)$ with $h^*=\tfrac12e\,p(1-2\theta)Kx^*$, $x^*=A_{\max}/K'$. A gain needs $x_G<e$ and $h^*(1-x_G)<e$, so $h^*<e/(1-e)\le\tfrac{20}{19}e$. Again $e$ cancels, and $x^*<\tfrac{480}{19\,\delta K}$. Otherwise $A_{\max}<48/\delta<48K'/(\delta K)$. The symmetric term gives the same for $B_{\max}$.

*Step 3.* BSF Lemma 4.2: $\phi(K'-1)\le2A_{\max}B_{\max}$. So $\tfrac\delta5(K'-1)<2\cdot48^2K'^2/(\delta^2K^2)$, i.e. $K'>\delta^3K^2(1-1/K')/23040$. $\square$

*Range of $e$.* The construction in Lemma T+ gives the stability constant $(1-5e)/4-O(1/K)$, so the same proof works for $e<\tfrac15$ with worse constants. For $\tfrac15\le e<\tfrac13$ a constant $0.8(1-3e)/2$ passed 1,500 hill-climbs (`tplus_wide.py`) but is not proved. At $e=\tfrac13$ stability fails (three groups of mass $\tfrac13$). **UNPROVED DEPENDENCY** for $\tfrac1{20}<e\le\tfrac13$ as stated.

*Chains.* With Theorem M ($e_{\ell+1}\ge e_\ell/2$) and Theorem S, the unrolling of A-L1S §5 applies verbatim with $a=\delta_0^3/46080$. After at most $\log_{1/(1-\delta_0)}10$ levels $e_\ell\le\tfrac1{20}$, then $\log K_{\ell+1}\ge2\log K_\ell-\log(1/a)$. So chains with all gains $\ge\delta_0$ and a single inner pair have $e(K)\ge c(\delta_0)/\log K$ also with memoised tables, $c(\delta_0)\approx\delta_0^6$. Vanishing gains remain unproved (A-L1S countermodel).

## 6. Search

`engine.py`: 448 occupancies ($r,s\le8$, $4\le K'\le60$: all uniform grids with multiplicity $1,2,3$, heavy row/cell/cross, 150 random; no $A_{\max}B_{\max}$ filter), maximal pairing, $K\in\{2,\dots,12\}$, $e\in\{0.05,0.1,0.2,0.25,0.3,\tfrac13\}\cup\{1.3\sqrt{\delta/K'}\}$, **all** set partitions into $\le K$ blocks in both directions, four accountings. Adversary exhaustive for $|\mathcal R|\le12$ (6,204 configurations per two-piece family), else pure, TU-balanced, greedy-balanced, anchored and random terms (computed $e'$ is then a lower bound of the true value). 44,319 configurations per family.

| family ($\lambda=3$) | $\theta$ | $\min e'/e$ sum | $\min e'/e$ memo | gains memo | $\min e'/e$ for $\theta\phi+\max\{x,eK^2L/N\}$ |
|---|---|---|---|---|---|
| real $(4,6),(6,4)$ | $\tfrac1{12}$ | 1.493 | 1.118 | 0 | 1.046 |
| synthetic $(0,6),(6,0)$ ($\rho_{\rm eff}=\tfrac12$) | $\tfrac1{12}$ | 1.493 | 1.087 | 0 | 0.919 (5 configs, heuristic adversary) |
| synthetic $(0,4),(4,0)$, $\lvert I\rvert=4$ | $\tfrac16$ | 1.441 | 1.063 | 0 | 1.020 |
| rank-one pieces $(0,0)$, $\lvert I\rvert=64$ | $\tfrac12$ | 1.536 | 1.161 | 0 | 1.090 |
| $(0,6),(6,0)$ with free enumeration (not realisable) | $0$ | 1.352 | 0.896 | 15 candidates | 0.750 |

The audit's accounting never gains where memo does not. The floor $e'\ge e/2$ is never violated. The sharp form of Lemma A+ (constant $1$ instead of $10e$) has minimum slack $0$ over all candidate terms and all groupings of all 221,595 configurations, although the set $D$ of Lemma T+ proves it only for $e\le\tfrac16$, $K\ge17$ (there $|D|\ge eK^2$).

Exact recomputation (`verify_memo.py`, integer arithmetic, separate level and partition code): real pieces, $e=\tfrac13$, heavy-row levels with $K'=56,49,42$ and $K=8,7,6$, pure terms, $e'_{\rm memo}\ge\tfrac{41}{110},\tfrac{47}{126},\tfrac{643}{1722}$; rank-one family $\tfrac{53}{136},\tfrac37,\tfrac{74}{171}$; all agree with the engine.

The 15 candidates occur only in the non-realisable $\theta=0$ family, at $e\in\{0.3,\tfrac13\}$, $K\in\{6,7,8\}$, $K'/K\in[6,9]$. They are **not certified**, because the adversary is heuristic there. Hill-climbing (`ls.py`) raises the best one ($8\times7$ unit grid, $K=7$, $e=\tfrac13$) from $0.2987$ to $0.3182$ and the second ($8\times6$, $K=6$) from $0.3023$ to $0.3032$. With $K\le12$ the ratio $K'/K$ says nothing about a law $K'\le CK$, and $e>\tfrac1{20}$ is outside Theorem S. No chain analysis was needed.

Proof inequalities (`proofcheck.py`, own model, grids up to $40\times40$, $\lambda\in\{3,30\}$, five families, $K\in\{4,8,29,40,64\}$, 303,750 grouping checks): line-pair bound of §3, Theorem M, A+, pigeonhole, (L), the memoised pair bound and the column exclusion all have slack $\ge0$. Lemma T+ and its set $D$: 5,576 samples and 150 hill-climbs, $29\le K\le70$, slack $\ge0$ (`tplus.py`); sharp Lemma T: 57,977 exact rational points, $K\le10$, $e\le\tfrac13$, no violation (`lemmaT.py`).

## 7. Verdicts

- Paper: tables are recomputed per query and the analysis charges the product; no space bound is claimed. Memoised cost model: §1.
- Floor in the memoised model: **PROVED** (Theorem M, $e'\ge e/2$ for $e\le\tfrac13$, under $(\mathrm M_\infty)$). The formula of BSF Theorem 4.1 with the term $(1-e)x$: **COUNTEREXAMPLE** (§3, $K'=19$, $e'_{\rm memo}=\tfrac{206}{513}<\tfrac{1187}{2565}$).
- Squaring in the memoised model: **PROVED** for $e\le\tfrac1{20}$ (Theorem S, $K'\ge\delta^3K^2/46080$, $e$-free, adaptive grouping). **UNPROVED DEPENDENCY at** Lemma T+ for $\tfrac15\le e\le\tfrac13$ (and constants unwritten for $\tfrac1{20}<e<\tfrac15$).
- Gaining level with $K'\le CK$: **NO COUNTEREXAMPLE IN RANGE** {$\lambda=3$; real, three admissible synthetic families at the rank floor and one non-realisable; $r,s\le8$; $K'\le60$; $K\in\{2,\dots,12\}$; nine values of $e\le\tfrac13$; 448 occupancies; maximal pairing; all groupings; adversary exhaustive for $|\mathcal R|\le12$}. No realisable family gains at all in the range; A-L1S remark "(c) invalid" stands for the proof, but the conclusion of L1S is restored by a different lemma.
- Chains with gains $\ge\delta_0$: $e(K)\ge c(\delta_0)/\log K$ follows as in A-L1S §5, not audited. Vanishing gains, variant (ii), several inner pairs, multi-rectangle pieces: **UNPROVED DEPENDENCY**, unchanged.

**Remaining risk.** (i) Lemma T+, Lemma A+ and Theorem M were new, single-author and unaudited when this was written (audited twice since, see the status line); the case analysis of T+ and the absorption of rounding by (F1) should be audited first. (ii) The search range is structurally too small for gains ($x_G\ge\tfrac18$), so its "no gain" confirms the theorems and tests nothing beyond them; the heuristic adversary gives lower bounds only. (iii) $(\mathrm M_\infty)$ still assumes brute-force evaluation of an entry, groups that are unions of whole lines, one inner pair and worst-case-over-$\iota$ accounting; a table computed by an inner recursive call (variant (ii)) is outside it. (iv) Memoisation needs space $2^{\Theta(N/K)}$, which the paper's algorithm does not use.

**Meaning.** Memoising the group tables does not change the certified-exponent picture of the scheme: the per-level floor $e/2$ and the forced squaring $K'\gtrsim\delta^3K^2$ both persist, so within this model the scheme still cannot certify below $2^{\Omega(km/\log m)}$ along chains with gains bounded below; nothing here bears on P vs NP.
