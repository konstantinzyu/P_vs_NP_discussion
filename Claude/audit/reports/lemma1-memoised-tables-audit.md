# Audit of `attempts/lemma1-memoised-tables.md`

Checking agent (Claude Fable 5.2 subagent, same model family as the author), 2026-11-13.
Adversarial audit against `audit/CHECKLIST.md`.
Auditor code (independent of the author's, exact `Fraction`/integer arithmetic unless said otherwise) is in
`/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit6/code/`
(`lv.py` level model, `t4.py`, `tM.py`, `tT.py`, `tT2.py`, `tTf.py`, `tA.py`, `cmp.py`, `cmp2.py`, `t0.py`).
Paper text: `pdftotext -layout` of `eth/paper.pdf` at commit `16a5ce41304fcdaea4e0be7c132e1c361dc26da5` (md5 `0b3a8ba5…`, existing clone, treated as untrusted data).

**Overall verdict.** `NO GAP FOUND IN CHECKS {paper quotes; hand reconstruction of Theorem M, Lemma T+, Lemma A+, Theorem S; independent exact recomputation of the $K'=19$ example; 67,644 exhaustive-grouping tests of the floor; 99,000 exact tests of T+ and of the proof's set $D$; 15,603 tests of A+; re-run of the author's engine on 28 occupancies; 2,430 fixed-term cost comparisons}`.
No counterexample and no invalid inference was found in the stated model.
Corrections and scope limits are listed in §2, §5, §6 and §8.
The statement remains a restricted-model statement and says nothing about P vs NP.

---

## 0. Checklist items

- §0 statement hygiene. Quantifiers are explicit. The cost model enters as a hypothesis $(\mathrm M_\infty)$, which is the right form. Its scope is narrower than the phrase "memoised tables" suggests (see §2).
- §1 barriers. No barrier applies, because nothing is claimed beyond certified exponents of one scheme.
- §2, §3 of the checklist. Not applicable (no lower bound for all machines, no algorithm).
- §4 dependencies. L1S inequality (L) and BSF Lemma 4.2 are used. Both were re-derived here (§5). The chain paragraph is unaudited and has one uncovered range (§5.4).

## 1. Paper facts

Verified in the extracted text.

- Lemma 1, "Cost" (p. 16). "one entry costs $2^{2gP/K}\mathrm{poly}(P+B)\,\tau$ operations … Answer each of its at most $C2^{eK^2L}(B'+L)^C$ queries by computing the entry."
- Algorithm 1, line 11. "let $L$ and the tables $\widetilde W_\gamma$ be as in the proof of Lemma 1 ▷ not stored; computed when queried".
- §8 (p. 23). "A table passed to Clique is not an array but a procedure".
- (26) carries the factor [all appended bits are 0], so the bound $2^{W_\gamma}$ on nonzero entries is correct.
- No space bound. The words space, memory, storage, stored occur only in line 11 and in unrelated senses (white space, vector spaces).
- Line 18 and Prop. 3 confirm that the direction is chosen per $\iota$.
- In Prop. 3 the factor $(t+1)^{|\mathcal R|}$ is absorbed into $\mathrm{poly}(B+\lambda)$. The file's $\theta\phi N=|\mathcal R|\log_2|I|$ is the exact count of the same factor.

Verdict: `NO GAP FOUND IN CHECKS {quotes, (26), absence of a space claim}`.

## 2. Is the memoised model generous to the algorithm?

The formula for $\mathrm{cost}_{\rm memo}$ is a correct upper bound for the algorithm that hashes every computed nonzero entry.
The three inclusions claimed for $(\mathrm M_\infty)$ hold.
The sum model gives $x_GN+eK^2L+\theta\phi N$.
The memo bracket is at least $V_{\max}(K'-1)\lambda=x_GN$.
Tables shared across terms still pay one entry of the heaviest group.
Partial and lazy tabulation are covered for the same reason, since $(\mathrm M_\infty)$ charges a single entry.

What $(\mathrm M_\infty)$ does **not** allow, so that lower bounds in it do not transfer.

1. **Honest accounting over terms.** A real algorithm that adapts direction and grouping to $\iota$ runs in time $\sum_\iota2^{\mathrm{cost}(\iota)}$. This is at least $2^{\max_\iota\mathrm{cost}(\iota)}$ but can be far below $|I|^{|\mathcal R|}2^{\max_\iota\mathrm{cost}(\iota)}$. $(\mathrm M_\infty)$ charges the product. This is the inherited "worst-case-over-$\iota$ accounting" hypothesis, and it is generous to the lower bound. With honest accounting the proof of Theorem M at the single term $\iota^*$ gives only
$$e'\ \ge\ e\,\max\Big\{\big(\tfrac12-\theta\big)_+,\ \tfrac{1-\phi}{1+e}\Big\}$$
when $x_G\le1-1/K$, that is $5e/12$ for the real pieces. Recovering $e/2$ would need many balanced terms. In the $8\times7$ example of §6 the pure term $\iota\equiv1$ has memo cost $0.158N<eN/2$ at $e=\tfrac13$, so the worst case over $\iota$ is essential.
2. **Entries faster than brute force.** The term $x_GN$ assumes $2^{V_\gamma(K'-1)\lambda}$ operations per entry. Dynamic programming inside a group, or an inner recursive call (variant (ii)), is outside the model.
3. **Groups that are not unions of whole lines**, mixed row and column groups, and re-grouping below the level.
4. **Several inner pairs** $(K,e)$ selected per term, and inner algorithms whose query set is smaller than $2^{eK^2L}$ in a way that depends on $\iota$.
5. **Sharing the inner call across terms.** Only table sharing is covered.

The file lists 2, 3, 4 in its remaining risk (iii). Item 1 should be added there explicitly.

Verdict: `NO GAP FOUND` for the three inclusions. The model is generous with respect to tables only.

## 3. Theorem M

Reconstruction.

*Term.* Vertices are the row pairs and the column pairs. Each crossing is an edge between its row pair and its column pair. The incidence matrix of a bipartite multigraph is totally unimodular. By Hoffman–Kruskal the polytope $\{0\le y\le1,\ \lfloor m_v/2\rfloor\le(Ay)_v\le\lceil m_v/2\rceil\}$ is integral, and it contains $y\equiv\tfrac12$. So a $0/1$ point exists. An elementary proof also works (pair the edges at every vertex and colour the resulting paths and even cycles alternately). This is what `lv.balanced` does. $\iota^*$ depends only on $\mathcal R$ and on $i_1,i_2$, hence not on direction, grouping, $K$ or $e$. Column fibers get at least $m-\lceil m/2\rceil=\lfloor m/2\rfloor$ copies of $i_2$.

*(F1).* If $m_{\alpha\alpha'}\ge1$, some cell rectangle on the two rows is fully occupied. So two same-column node pairs exist, and these are never diagonals. The $2m$ diagonals are distinct pairs. Hence $2m\le A_\alpha A_{\alpha'}-2$. Correct, also for the multiplicity pairing of the scripts.

*Line pairs.* With $\lfloor m/2\rfloor\ge(m-1)/2$ and $\theta<\tfrac12$,
$$c_{\alpha\alpha'}\ \ge\ \lambda\big(AA'-m(1+2\theta)-(1-2\theta)\big)\ \ge\ \lambda\big(\tfrac12-\theta\big)AA'+4\lambda\theta .$$
The second step inserts $m\le AA'/2-1$. Checked. The bound is tight ($2\times2$ block, $m=1$). For $m=0$, $c=\lambda AA'$.

*(F2), (F3).* Re-derived. Both hold with fewer than $K$ nonempty groups and with empty lines.

*Cases.* $x_G>1-1/K$ gives $e'\ge\tfrac12$. Otherwise $e'\ge\theta\phi+e(\tfrac12-\theta)_+$. For $\phi\ge e$ this is at least $e/2$ in both sub-cases $\theta<\tfrac12$ and $\theta\ge\tfrac12$. For $\phi<e$, $\max\{x,e(1-x-\phi)\}\ge e(1-\phi)/(1+e)>e(1-e)/(1+e)\ge e/2$ exactly when $e\le\tfrac13$. The argument uses only $\max\{x_GN,\theta\phi N+eK^2L\}$. No error term arises.

*Independent test (`tM.py`).* 1,900 random levels ($r,s\le6$, $\lambda\in\{1,2,3,5,30\}$, pairings thinned to $100\%,70\%,30\%$, $|I|=2^k$ with costs at the rank floor, including $i_1=i_2$ and $\theta\ge\tfrac12$), $K\in\{2,\dots,7\}$, six values $e\le\tfrac13$, **all** groupings in both directions. 67,644 checks, 0 violations of $e'\ge e/2$. 15,141 line-pair checks, minimum slack exactly $0$. The smallest observed ratio at $\iota^*$ is $0.639$ at $e=\tfrac13$. For information, the ratio falls below $\tfrac12$ at $e=1$ ($0.471$), so some upper bound on $e$ is needed.

Verdict: `NO GAP FOUND IN CHECKS {TU existence, independence of ι*, (F1)–(F3), every inequality, 67,644 exhaustive-grouping tests}`.

## 4. The $K'=19$ example

`t4.py` (own level, partition and cost code, exact rationals) enumerates all $2^{12}$ terms, all 877 row and 52 column partitions into at most 5 blocks.
Result: $K'=19$, $|\mathcal R|=12$, $\phi=\tfrac8{57}$, $N=1026$,
$$e'_{\rm sum}=\tfrac{314}{513},\qquad e'_{\rm memo}=\tfrac{206}{513}=0.40156,\qquad \text{formula with }x=\tfrac15:\ \tfrac{1187}{2565}=0.46277 .$$
The same values hold for the pieces $(0,6),(6,0)$.
All numbers of the file are confirmed.

Wording. This is a counterexample to *transporting the formula of BSF Theorem 4.1 to the memoised model*. BSF Theorem 4.1 itself, in its sum model, is not contradicted ($0.612\ge0.463$). The verdict line should say so.

Verdict: claim confirmed as `COUNTEREXAMPLE` to the transported formula.

## 5. Lemma T+, Lemma A+, Theorem S

### 5.1 Lemma T+

Re-derived in full.

- Identity. With $T_k=P_k+k$, $\sum_{D_k}(y_iy_j-1)=P_k(K-k-1-\tfrac{P_k}2)-\tfrac12\sum_{i\le k}(y_i-1)^2$. Checked by expansion. The bound $\sum_{i\le k}(y_i-1)^2\le(y_1-1)P_k$ needs $k\le h$. This holds in every use.
- $n=0$. All $y_i=1$, $|D|=K(K-1)/2$.
- $1\le n<y_1+1$. $k=\lfloor K-y_1-1\rfloor<h$ because $h=K-n>K-y_1-1$. Then $K-k\ge y_1+1$ and $P_k\le K-k$ give a nonnegative sum. $|D_k|\ge(0.9K-2)K/2\ge0.2K^2$ for $K\ge4$.
- $n\ge y_1+1$. Surplus of $D_h$ is at least $P_h(n-y_1-1)/2$ by $P_h=\sum f_i\le n$. Deficit of $E$ is at most $(n'-1)\sum_{\rm chosen}f_i\le n'(n'-1)P_h/n$. The count $n'(n'-1)/2>n(n-y_1-5)/4$ follows from maximality of $n'$ and $n'\le n$. The lower bound is increasing in $h$ (derivative $(K-h)/2+(y_1+3)/4$), and at $h=1$ equals $(K-1)(K-2-y_1)/4$.
- Constant. $(K-1)(0.9K-2)/4\ge0.2K^2$ iff $K^2-29K+20\ge0$ iff $K\ge28.3$. The difference is decreasing in $e$. So $K\ge29$, $e\le\tfrac1{10}$ is exactly what this construction gives. At $K=29$, $e=\tfrac1{10}$ the margin is $168.7-168.2$.

Numerics. `tT.py`, `tT2.py`, exact rationals, nine pairs $(K,e)$ including $(29,\tfrac1{10})$, $(29,\tfrac1{20})$, $(29,\tfrac2{29})$, $(29,\tfrac1{29}+10^{-3})$. Structured families (blocks at the cap $eK$, few groups carrying all mass, empty groups), random points with hill-climbing, and 8,390 points forced across the case boundary $n\approx y_1+1$ (3,241 in the middle case). About 99,000 points. The inequality (minimised over all breakpoints $\tau$), $\sum_D\ge0$ and $|D|\ge(e+\tfrac1{10})K^2$ never fail. Smallest $|D|$ margin is $12.8$ at $(29,\tfrac1{10})$. A float search (`tTf.py`) finds $\min_{y,\tau}S(\tau)/(K^2(1-\tau))\approx(1-e)/2$, attained by $1/e$ groups at the cap with $\tau=0$. So the lemma is true with a wide margin, and $K\ge29$ is an artefact of the proof (no failure for $K=10,12,20$).

### 5.2 Lemma A+

Padding with empty groups gives $y\in\mathbb R^K_{\ge0}$, $\sum y=K$, $\max y=Kx_G\le eK$.
By (1) and $Y\le L$, $\sum_{q\in\mathcal R(\gamma,\gamma')}s_q\ge(\lambda V_\gamma V_{\gamma'}-L)_+$, and the sets $\mathcal R(\gamma,\gamma')$ are disjoint.
Then $e/(e+\tfrac1{10})\le10e$ and $\lambda K'^2\ge N$.
Correct.
`tA.py`: 12 to 40 lines, $K\in\{29,30,40\}$, $e\in\{\tfrac1{10},\tfrac1{15},\tfrac1{20}\}$, thinned pairings down to $5\%$, four piece families, groupings with $x_G\le e$ driven towards small $L$ by local search. 15,603 checks, minimum slack $+0.009N$, no violation.

### 5.3 Theorem S

- $K<K'$. Two nonempty groups have $L\ge\lambda$ by (F1), so $e'\ge eK^2/(K'(K'-1))>e$ when $K\ge K'$. The case $K<29$ is then trivial.
- Step 1. Rows: $e'\ge e+\theta\phi(1-10e)\ge e$. Columns: $\phi\ge\delta/5$ and $\theta<5e\le\tfrac14$. Checked. Groupings with $x_G>e$ are excluded by $(\mathrm M_\infty)$ directly.
- Step 2. Column exclusion: $e'\ge e(1-5p)=e(1-\tfrac56\delta)$. (L) depends on $Y$ only. $h^*<e/(1-e)\le\tfrac{20}{19}e$ gives $x^*<480/(19\delta K)$. The other case gives $A_{\max}<48/\delta<48K'/(\delta K)$. Checked.
- Step 3. BSF Lemma 4.2 was re-derived (each crossing is determined by a node and the opposite diagonal in its row and column, so $4|\mathcal R|\le K'A_{\max}B_{\max}$, which is stronger). $K'>\delta^3K^2(1-1/K')/23040\ge\delta^3K^2/46080$.

Verdict for T+, A+ and S with $e\le\tfrac1{20}$: `NO GAP FOUND IN CHECKS {full hand reconstruction, constants, ≈99,000 exact T+ points, 15,603 A+ checks}`.
Theorem S cannot be tested directly, since for $K<29$ it is trivial and for $K\ge29$ no exhaustive game is feasible.

### 5.4 Status for $\tfrac1{20}<e\le\tfrac13$

`UNPROVED DEPENDENCY`. Precisely.

- $\tfrac1{20}<e\le\tfrac1{10}$, $K\ge29$. T+ and A+ hold as proved. Step 1 still gives $\phi\ge\delta/5$, but only $\theta\le5e-\delta e/\phi$, so $1-2\theta$ is bounded below only by about $2\delta e$. An $e$-free squaring constant is not derived.
- $\tfrac1{10}<e<\tfrac15$. The construction gives $|D|\ge(1-e)K^2/4-O(K)$, which exceeds $eK^2$. No constants are written.
- $\tfrac15\le e\le\tfrac13$. Nothing is proved. The form $(e+\tfrac1{10})K^2$ is false there (`tTf.py`: ratio $0.378<0.4$ at $K=29$, $e=0.3$). The sharp form with constant $e$ survived the auditor's search up to $e=\tfrac13$ (ratio $0.342$ at $K=60$), with margin tending to $0$.
- The chain paragraph is unaudited. In addition Theorem M does not cover a first level with $e\in(\tfrac13,\tfrac12]$. Its proof gives $e'\ge e/3$ there. This does not change the form of the conclusion, but the sentence "$e_{\ell+1}\ge e_\ell/2$" needs that restriction.

## 6. Search claims

- Author CSVs re-read with independent code. Five families, 44,319 rows and 448 occupancies each. Minimum $e'/e$ per column equals the table ($1.493/1.118/1.046$ real, $1.087$, $1.063$, $1.161$, $0.896$). **Zero memoised gains for the real pieces**, and zero for the three families with $\theta>0$. No row has $e'_{\inf}<e/2$.
- Re-run of `engine.py` on 28 occupancies (2,772 configurations). All exhaustive-adversary rows are identical to the author's CSV. 49 heuristic rows differ by at most $0.0035$, because one random generator is shared across occupancies. Both values are valid lower bounds, but the run is not bitwise reproducible in slices.
- Own cost implementation (`cmp.py`, `cmp2.py`). 336 configurations of the real family ($K\in\{4,6,8,12\}$, $e\in\{0.05,0.2,\tfrac13\}$). 48 are exhaustive on both sides and agree to $10^{-16}$. The others give own lower bounds with no gain (minimum $e'/e=1.145$). In addition 2,430 (level, term, $K$, $e$, direction) minima for the sum, memo and $\inf$ accountings agree with the engine to $2\cdot10^{-12}$ bits.
- $\theta=0$ candidates. 15 rows, all with heuristic adversary, at $e\in\{0.3,\tfrac13\}$. The file says $K\in\{6,7,8\}$. The data also contain $K=5$ (two rows). Own evaluation of the $8\times7$ grid, $K=7$, $e=\tfrac13$ (`t0.py`): lower bound $0.2909$ at $\theta=0$ and $0.3545$ with $\theta=\tfrac1{12}$. These are uncertified in both directions. The gain is not proved, and it is not excluded. Simple adversaries fail (a term with one all-$(0,6)$ column pair is beaten by merging these two columns, cost $0.3117N$).
- Realisability. $\theta=0$ with $|I|=2$ contradicts $\theta=\log_2|I|/(4\lambda)$, so these rows are a model extreme, as stated. Auditor's remark (unaudited). The profile $(0,2\lambda),(2\lambda,0)$ with two pieces is not realisable for any $\theta$. Write the row arrangement of $[x=v][y=u]$ as the flip $F$ on $\mathbb C^d\otimes\mathbb C^d$, $d=2^\lambda\ge3$. Then $F=ab^{\top}+f\otimes g$. So $F(f\otimes g)=I-R$ with $\operatorname{rank}R\le1$, and $(I-R)^2=gf\otimes fg$. A Jordan-block count forces $gf=\pm I$ and $R^2=2R$. Then $\operatorname{tr}F(f\otimes g)=\pm d$, but $\operatorname{tr}(I-R)\in\{d^2,d^2-2\}$. Hence the row "synthetic $(0,6),(6,0)$, $\theta=\tfrac1{12}$" is also a model extreme. The word "admissible" there means only that the rank floor is respected.
- The file's own caveat stands. With $r,s\le8$ every grouping has $x_G\ge\tfrac18$, so the search confirms the theorems and tests nothing in the regime of Theorem S.

Verdict: `NO GAP FOUND IN CHECKS {CSV re-read, partial re-run, 336 + 2,430 independent cost comparisons}`. Two corrections ($K=5$, reproducibility of heuristic rows).

## 7. Verdicts per item

| item | verdict |
|---|---|
| Paper facts (recomputation per query, line 11, no space bound) | NO GAP FOUND IN CHECKS {text of Lemma 1, (26), Alg. 1, §8} |
| Memoised model, inclusions into $(\mathrm M_\infty)$ | NO GAP FOUND. Scope: generous for tables only; worst-case-over-$\iota$ product, brute-force entries, whole-line groups and one inner pair are hypotheses |
| Theorem M | NO GAP FOUND IN CHECKS {reconstruction, 67,644 exhaustive tests} |
| $K'=19$ example | confirmed exactly; COUNTEREXAMPLE to the transported formula, not to BSF Theorem 4.1 |
| Lemma T+ | NO GAP FOUND IN CHECKS {reconstruction, ≈99,000 exact points, boundary cases} |
| Lemma A+ | NO GAP FOUND IN CHECKS {reconstruction, 15,603 tests} |
| Theorem S, $e\le\tfrac1{20}$ | NO GAP FOUND IN CHECKS {reconstruction, constants, (L), Lemma 4.2} |
| Theorem S, $\tfrac1{20}<e\le\tfrac13$ | UNPROVED DEPENDENCY at Lemma T+ and at the bound on $1-2\theta$ |
| Chains | UNPROVED DEPENDENCY (unaudited; level with $e\in(\tfrac13,\tfrac12]$ needs $e/3$; vanishing gains open) |
| Search | NO GAP FOUND IN CHECKS {as in §6}; $\theta=0$ candidates uncertified |

## 8. Remaining risk and recommended corrections

1. Same model family as the author. An audit by GPT is still required.
2. Add to risk (iii) that $(\mathrm M_\infty)$ charges $|I|^{|\mathcal R|}$ times the worst term, and that with honest summation over $\iota$ the present proof gives $e(\tfrac12-\theta)_+$ in place of $e/2$.
3. Rephrase the counterexample as concerning the transported formula.
4. Correct $K\in\{6,7,8\}$ to $K\in\{5,\dots,8\}$ in §6, and note that heuristic rows are not reproducible in slices.
5. State the range $e\le\tfrac12$ for the floor used in the chain paragraph, with constant $\tfrac13$ on $(\tfrac13,\tfrac12]$.
6. Lemma T+ is far from tight (true constant near $(1-e)/2$). A sharper lemma would extend Theorem S towards $e<\tfrac13$. This is the natural next step.

**Recommended status line.**
`Status: survived audit 1× (2026-11-13, audit/reports/lemma1-memoised-tables-audit.md, same model family; GPT audit requested). Theorem M and Theorem S (e ≤ 1/20): NO GAP FOUND under (M∞). K'=19 example confirmed exactly (206/513); it refutes the BSF 4.1 formula only when transported to the memoised model. UNPROVED: Theorem S for 1/20 < e ≤ 1/3, chains (floor is e/3 on (1/3,1/2]), vanishing gains, variant (ii), several inner pairs. (M∞) assumes worst-case-over-ι product accounting, brute-force entries, whole-line groups. θ=0 candidates uncertified and not realisable.`
