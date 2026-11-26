# Audit of `attempts/lemma1-adaptive-squaring-search.md`

Auditor: checking agent (Claude Fable 5.2 subagent), 2026-11-13. Adversarial audit; no shared code with the author's scripts for the independent checks.

**Read.** `audit/CHECKLIST.md`; the file under audit (§1–§5); `attempts/beyond-scheme-floor.md` §4 (BSF); `audit/reports/beyond-scheme-floor-audit.md` §4–5, §7 (A-BSF); `GPT/research/beyond_scheme_cross_audit.md` (G-BSF); `NEXT-LEMMAS.md` Lemma 1; `eth/paper.pdf` @ `16a5ce41…` (existing clone, md5 `0b3a8ba5…` confirmed, `pdftotext` only): Def. 3–4, Lemma 1 with (26), Def. 5, Lemma 2, Prop. 3 with (33)–(36), Def. 7, Lemma 8, Theorem A with (40)–(44).

**Scripts.** Author's scripts present in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/lemma1/`. `verify_top.py` re-run: agrees ($613/1320$, $697/1320$, $219/440$, $175/376$, $103/210$). `proof_checks.py` re-run: reproduces (§2.6). Auditor's scripts, all in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit5/`: `indep.py` (independent model and every inequality of §3 on every grouping), `probe.py` (conclusions (i)–(iii) on larger levels that do gain), `chains.py` (scalar chains, exact rationals), `l42.py` (Lemma 4.2).

**Checklist.** §0: the statement is a restricted-model statement about certified exponents; no claim about Part 1/Part 2, and none follows. §1–§3 (barriers, lower/upper-bound items): not applicable, no separation and no algorithm is claimed; I confirm that nothing in the file is worded as one. §4 (dependencies): Theorem 4.1's inequality (A) and Lemma 4.2 were re-derived here, not taken on trust; no "routine" step was left unwritten except where flagged below. §5: verdicts in §6.

---

## 1. Cost model (§1 of the file) against the paper

$e'N=|\mathcal R|\log_2|I|+\max_\iota\min_{\rm dir}\min_G\,[x_GN+eK^2\max Y^G]$, $N=K'(K'-1)\lambda$.

**Faithful or generous to the algorithm** (checked against the cited lines of the paper):

- Line-pair cost $c_{\alpha\alpha'}$: paper (35) for occupancy 1; general occupancy is the obvious extension. Faithful.
- Table term $x_GN=V_\gamma(K'-1)\lambda$: paper charges $2^{2gP/K}$ with $P=g^3\lambda\ge g(g^2-1)\lambda$ and group size $\le 2g/K$ (Lemma 1 "Cost", Lemma 8). Model uses the exact count for the actual heaviest group. Generous.
- $L=\max Y^G$: paper has $L=\max\{1,\lfloor (U+gP/K)/K^2\rfloor\}$, resp. $\lceil (U+2\zeta gP)/K^2\rceil$, both $\ge\max Y$. Generous.
- $\min_{\rm dir}$ per $\iota$ versus "smaller total" (36), (41); arbitrary (unbalanced, padded) groupings versus good/balanced ones; all polynomial factors dropped. Generous.
- $\max_\iota$: paper (43), "the bound holds for every $\iota$", then (44) multiplies by $|I|^{|\mathcal R|}$. Faithful to what the paper certifies.

**Not generous to the algorithm** (each narrows the lemma's scope):

1. **Per-query recomputation of tables (most important).** The product $2^{x_GN}\cdot2^{eK^2L}$ is the paper's accounting, but a table $\widetilde W_\gamma$ has only $2^{(K-1)L}$ entries and $eK^2\ge K-1$ always, so memoising gives exponent $\max\{x_GN+(K-1)L,\ eK^2L\}$. The lemma is proved for the sum only. Remark (c) of the file claims the proof "uses the table term only through $x_G\le\mathrm{cost}/N$ and $x_G\ge x^*$"; this is **inaccurate**. Inequality (A), used in Step 1 and in the column exclusion of Step 2, needs additivity to absorb $-e\,x_G$ (it uses $x_G+e(1-x_G)\ge e$). Under the max accounting Step 1 only gives $\max\{x_G,\,e(1-x_G)-\dots\}$, a direction with $\delta\lesssim x_G\le(1-\delta)e$ is not excluded by the total lever, and excluding it needs a pair lever in the *non-anchored* direction, where $\iota_p$ controls no fiber. The memoised variant is unwritten, not "constants roughly doubled".
2. **Units.** Def. 4 measures the outer exponent against $K'^2\lambda$, the model against $K'(K'-1)\lambda$, while the inner call is in Def. 4 units. So $e'_{\rm model}=e'_{\rm Def.4}\,K'/(K'-1)$, and a Def. 4 gain $\delta$ is a model gain $\delta-(1-\delta)/(K'-1)$. Harmless: for $K'\ge1+2/\delta$ the constant worsens by $8$; for smaller $K'$ use $K<K'$ (§2.4) and $\delta^3K^2\le9$. Lemma 1 in Def. 4 units holds with $c=1/18432$.
3. **Enumeration charged at finite $\lambda$.** The paper absorbs $|I|^{|\mathcal R|}$ into $\mathrm{poly}(B+\lambda)$ (Prop. 3 "Cost", (44)); the model charges $\theta\phi$. This is the true count and agrees with Def. 4 as $\lambda\to\infty$ ($\theta\to0$ under Def. 7(c)). But the proof *uses* the charge: $\theta<e$ in (i) comes from it, and with the charge removed Step 1 (rows) and the Step 2 column exclusion need $\theta\lesssim\delta/8$ as a hypothesis.
4. **Worst case over $\iota$ plus full enumeration.** The true cost is $\sum_\iota2^{\mathrm{cost}(\iota)}$, between $\max_\iota$ and $|I|^{|\mathcal R|}\max_\iota$. Declared (assumption (v)). Under sum accounting (i) survives, the column exclusion of Step 2 does not as written.
5. **One inner pair $(K,e)$ per level**, the same for all $\iota$ and both directions (as in the paper). If the algorithm may pick, per $\iota$, among several certified pairs $(K_j,e_j)$, the same proof gives only $K'\ge c\,\delta^3K_jK_{j''}$ for the pairs used on $\iota_p$ and $\iota'_p$. Not treated in the file.
6. One piece family and one cost pair per piece for all rectangles; groups are unions of whole lines; per-rectangle pieces (BSF §3.3). Declared, except the first.

## 2. The proof in §3, line by line

**2.1 Preliminaries.** $[x=v][y=u]$ is a permutation matrix of size $2^{2\lambda}$ in the row split, so $\max_ic^{\rm row}_i\ge2\lambda-\log_2|I|=2\lambda(1-2\theta)$; same for columns. Correct.

**2.2 (A).** $U_{\rm row}=\lambda(K'^2-\sum A_\alpha^2)-4\lambda|\mathcal R|+2\sum_qc^{\rm row}_{\iota(q)}$ is an identity (both diagonals of a crossing join the same two rows). Inside-group part $\le\lambda(\sum V_\gamma^2-\sum A_\alpha^2)$ uses $c_i\le2\lambda$. $X^G\le K(K-1)\max Y^G$ holds with empty groups. Valid for every grouping and every term. Re-derived; `indep.py` slack $\ge0$.

**2.3 (B) and the quantifier.** $\alpha_1$ depends on the occupancy only. $\iota_p$ depends on the occupancy, $\mathcal R$, $i_1,i_2$ and $p=\delta/2$ only. $i_1,i_2$ depend on the declared costs only. None depends on $G$ or on the direction. So the adversary commits to three terms ($\iota\equiv i_1$, $\iota_p$, $\iota'_p$) before the algorithm moves, and the hypothesis $e'\le(1-\delta)e$ (a maximum over all terms) applies to each. This is the point both earlier audits flagged, and it is handled correctly.

For every row grouping: $\gamma_1\ni\alpha_1$, $\gamma_2$ heaviest other group, $V_{\gamma_2}\ge(K'-V_{\gamma_1})/(K-1)$ by pigeonhole over at most $K-1$ groups, and $\max Y\ge Y_{\gamma_1\gamma_2}\ge\sum_{\alpha'\in\gamma_2}c_{\alpha_1\alpha'}$ since costs are $\ge0$. Extremal groupings: heaviest line isolated ($x_G=x^*$, the bound is at its strongest); heaviest line merged with everything ($V_{\gamma_2}=0$, $x_G=1$, (P) reads $1\ge1$); empty groups and $K>r$ (pigeonhole weaker but valid, $K^2/(K-1)\ge K$ still used correctly). A line cannot be split in this model (groups are sets of lines), see §1 item 6.

**2.4 Steps 1–3, each inequality.**

- Step 1: rows under $\iota\equiv i_1$ give $\theta\phi+\mathrm{cost}\ge e+\theta\phi(1-2e)\ge e$; columns give $\theta\phi+e-e\phi\le(1-\delta)e$, hence $\phi\ge\delta$, $\theta<e$. Correct.
- Column exclusion under $\iota_p$: $e-e\phi+e\phi(1-p)(1-2\theta)+\theta\phi=e(1-\phi p(1-2\theta))+\theta\phi(1-2e)\ge e(1-p)>(1-\delta)e$. Correct. $\#\{i_2\}\ge(1-p)|\mathcal R|$ holds because the fibers of $\alpha_1$ are disjoint.
- Fiber rounding: actual cost minus $m\bar c$ equals $(pm-\lfloor pm\rfloor)(c^{\rm row}_{i_2}-c^{\rm row}_{i_1})\ge-2\lambda$. $m\le A_{\alpha_1}A_{\alpha'}/2$, $\bar c\le2\lambda$ give $c_{\alpha_1\alpha'}\ge\lambda p(1-2\theta)A_{\alpha_1}A_{\alpha'}-2\lambda$. $|\gamma_2|\le V_{\gamma_2}$ after deleting empty rows gives (L). Correct.
- (P): $(K'-V_{\gamma_1})/(K'-1)\ge1-x_G$, so $\mathrm{cost}\ge x_G+h^*(1-x_G)\ge\min(1,h^*)$; a gain forces $h^*<e$ and $e$ cancels. $1-2\theta>\tfrac13$ gives $x^*<12/(\delta K)$. Small case $A_{\max}<8/(\delta(1-2\theta))<24/\delta$. Correct.
- Step 3: $\delta(K'-1)\le2A_{\max}B_{\max}<1152K'^2/(\delta^2K^2)$. Correct; $1-1/K'\ge\tfrac12$.

Rounding losses are absorbed in the stated constants. No $o(1)$ term is hidden.

**2.5 The hypothesis $K\le K'$ is removable.** For any term and any two nonempty rows, $c_{\alpha\alpha'}\ge\lambda$. If the fiber is empty, $c=\lambda A_\alpha A_{\alpha'}$. If it contains a crossing on columns $\beta,\beta'$, the two nodes in cells $(\alpha,\beta),(\alpha',\beta)$ form a straight edge, never paired. Hence a grouping with two nonempty groups costs $\ge x_GN+eK^2\lambda$, i.e. $e'\ge eK^2/(K'(K'-1))>e$ when $K\ge K'$; one nonempty group costs $N$. So **any gain forces $K\le K'-1$**, the lemma is vacuous for $K\ge K'$, and it holds as stated in `NEXT-LEMMAS` without the extra hypothesis. In the paper $K<g<K'$ always ($K_{\ell+1}=g_\ell^2$, $g_\ell=2^{3\ell+x_0}K_\ell$; Prop. 3: $g=3K^8$), so it never was a restriction there. This also gives $K_\ell<K_{\ell+1}$ along any chain of gaining levels, which §4.2 of the file assumes.

**2.6 Attempts to break it.**

- `indep.py`: 20,400 random levels ($r,s\le6$; unit, sparse, heavy-cell and heavy-line occupancies; maximal and random sub-maximal pairings; $\lambda\in\{1,2,3,7,30\}$; families with $|I|\in\{1,2,3,4\}$ including $\theta=\tfrac12$, zero-cost pieces and the real $(4,6),(6,4)$; $K\in\{2,\dots,12,K',K'+3\}$; $\delta\in\{0.02,\dots,1\}$), **all** partitions into $\le K$ blocks in both directions, the proof's exact $\iota_p$, $\iota'_p$ with $i_1$ placed inside fibers in fixed and in random order. Pigeonhole, (A), (L), (P), both Step-1 bounds, the column exclusion, $c_{\alpha\alpha'}\ge\lambda$: minimum slack $\ge0$ everywhere (0 attained at the one-group partition). Two levels gain on the three terms; (i)–(iii) hold there.
- `probe.py`: 3,360 larger configurations (grids up to $24\times24$ and $24\times48$, heavy row or cross, $\lambda=30$, pieces $(59,0),(0,59)$, $K\in\{g/2,g-1,g,2g\}$), gains exhibited by explicit groupings. 400 gain on all three terms; all satisfy (i)–(iii) and $K<K'$. Largest $A_{\max}\delta K/K'$ observed $0.58$ (proved $<24$), smallest $K'/(\delta^3K^2)$ observed $15.6$ (proved $\ge1/1152$). The constants are far from sharp; nothing near a violation.
- `l42.py`: Lemma 4.2 on 20,000 levels, no violation.
- Author's `proof_checks.py`: re-run to completion (exit 0), 418 occupancies, 25,080 checks for each of the five families, all slacks $\ge0$ ((L), (P), (T) minimum $0$; Step-1 slacks $\ge+0.093$), as the file reports.

**2.7 Discrepancies between the file and its artefacts** (none affects the proof).

- `game.py::anchored_iota` is not the proof's $\iota_p$: it tops up $i_1$ off the fibers to $\lfloor p|\mathcal R|\rfloor$. The inequalities tested are unaffected ((L) sees fibers only, the top-up keeps $\#\{i_2\}\ge(1-p)|\mathcal R|$), but "the proof's terms" in §2 and §3 of the file is not literally true. `indep.py` uses the proof's term.
- `syn06_t0.summary.txt` on disk still shows `pr_col_total: min slack -0.1561`. The file says the bug was "fixed before the run reported here"; that is true of `proof_checks.py` only, the summary of `search.py` was not regenerated. My independent check of the same inequality on $(0,2\lambda),(2\lambda,0)$ families finds no violation, consistent with a checker bug.

## 3. Match with `NEXT-LEMMAS` Lemma 1

Same quantifiers: every $\lambda$, grid, integer occupancy, pairing with each diagonal in at most one crossing, piece family with $\sum A_i=d[x=v][y=u]$ and declared costs $\le2\lambda$, brute-force tables, worst-case accounting, $e\le\tfrac13$, direction and grouping chosen after $\iota$, every $\delta\in(0,1]$. The file proves it for "at most $K$ groups" (stronger) and with $c=1/2304$. The added $K\le K'$ is redundant (§2.5). "$c,C$" in `NEXT-LEMMAS`: $C$ is unused. Variant (ii) is not proved, as the file says. **The statement proved is the statement asked**, in the model of §1 with its six limitations.

## 4. The vacuity remark (§2 of the file)

$\theta=\log_22/(4\cdot3)=\tfrac1{12}$; costs $(4,6),(6,4)$ from Def. 5 with $t=1$, $\lambda=3$ (the caps at $2\lambda$ apply); $\rho_{\rm eff}=5/6$. Theorem 4.1 gives $e'-e\ge\phi(\tfrac1{12}-\tfrac e6)+(1-e)x-8e/(K'(K'-1))$. For $e\le\tfrac13$ the first term is $\ge\phi/36\ge0$, $(1-e)x\ge\tfrac23\cdot\tfrac1{K'}$, and the last is $\le\tfrac83/(K'(K'-1))$. A gain needs $K'-1<4$. Correct: no gain for $K'\ge5$. Slip: the gain condition is $\theta<e(1-\rho_{\rm eff})$, not $e(1-\rho_{\rm eff})/(1-e)$, and then $x<e/(12(1-e))$, not $e/12$; both slips are on the safe side or cosmetic ($\ge24$ lines at $e=\tfrac13$).

## 5. Chain consequence (§4 of the file)

**Unrolling with gains $\ge\delta_0$.** Put $a=\delta_0^3/2304$, $K_*=a^{-2}$. By §2.5, $K_\ell$ is strictly increasing. Within the model $e_{\ell+1}\ge x_G\ge1/K_\ell$. Let $\ell^*$ be the first level with $e_{\ell^*}\le\tfrac13$ and $K_{\ell^*}\ge K_*$; then $e_{\ell^*}\ge\min(\tfrac16,\tfrac1{2K_*})-o(1)$. Above it $y_\ell:=\log K_\ell-\log(1/a)$ satisfies $y_{\ell+1}\ge2y_\ell$, $y_{\ell^*}\ge\log(1/a)$, so at most $\log_2\log_2K$ levels follow, each losing a factor $\ge\tfrac12-8/(K(K-1))$ (Theorem 4.1), with convergent product. Hence $e(K)\ge c(\delta_0)/\log K$ with $c(\delta_0)\approx\delta_0^6/(4\cdot2304^2)$; the count of levels below $K_*$ in the file is correct but not needed. The earlier pitfall (chains reaching small $K$) does not recur, because the inequality is $e$-free and $K$ is monotone. **Valid, for chains in which every level has gain $\ge\delta_0$, calls the previous level as its only inner pair, and has $e_\ell\le\tfrac13$ from some point on.**

**Scalar countermodels** (`chains.py`, exact). $K_\ell=64\cdot4^\ell$: $K_{\ell+1}\ge\delta_\ell^3K_\ell^2/2304$ holds for $\ell\le5$ and fails for all $\ell\ge6$ (ratio $0.28$ at $\ell=6$, then $\times\tfrac14$ per level); with the $/1152$ form it fails from $\ell=5$. The file's threshold $2304\cdot4/\delta^3\approx1.1\cdot10^5$ is right. A-BSF's chain ($K_0=10^6$, ratio $16/9$, $\delta=\tfrac14$) fails at $\ell=0$ (ratio $0.26$). Both are excluded.

**$\delta_\ell\to0$.** The new inequality is empty when $\delta<(1152/K)^{1/3}$. Explicit scalar model: $K_\ell=6+\ell$, $e_\ell=100/(K_\ell+300)$, $\delta_\ell=1/(K_\ell+301)$. Over $2\cdot10^5$ levels it satisfies, with zero violations, the Theorem 4.1 floor, $e_{\ell+1}\ge1/K_\ell$, $K_{\ell+1}>K_\ell$, (iii), and the two further consequences I could extract from §3 plus Lemma 4.2 ($x_G\le\tfrac32e(1-\delta)$ from the pure terms, hence $\delta(K'-1)\le4.5e^2(1-\delta)^2K'^2$ and $e\ge2/(3K)$). There $e\sim100/K$ and $e\log K\to0$. So **without a lower bound on the gains the proved inequalities do not give $c/\log K$**, and $c(\delta_0)\to0$ polynomially. The file says this (UNPROVED DEPENDENCY); `NEXT-LEMMAS` Lemma 1(b) ("if proved … gives $e(K)\ge c'/\log K$ for arbitrary occupancy") does not, and is an **invalid inference as written**. No claim that such levels are realisable.

## 6. Verdicts

1. Cost model: **NO GAP FOUND IN CHECKS** {(26), Lemma 1 "Cost", (35), (36), (41)–(44), Def. 4} as a model of what the paper certifies; **not generous** in items 1–6 of §1. Remark (c) of the file: **INVALID INFERENCE** (the memoised accounting is not covered).
2. Theorem of §3 (Lemma 1, brute-force tables, sum accounting): **NO GAP FOUND IN CHECKS** {independence of $\iota_p$ from $G$; (A); (B) for isolated, merged, empty and padded groups; rounding; Steps 1–3 re-derived; 20,400 levels with all groupings; 400 gaining levels; Lemma 4.2}. Hypothesis $K\le K'$: redundant, proved in §2.5.
3. Match with `NEXT-LEMMAS` Lemma 1: **NO GAP FOUND**; variant (ii) **UNPROVED DEPENDENCY** as declared.
4. Vacuity remark: **NO GAP FOUND**; two cosmetic slips.
5. Chain corollary with gains $\ge\delta_0$: **NO GAP FOUND IN CHECKS** {monotone $K$, explicit unrolling, both counter-chains excluded}, with $c(\delta_0)\sim\delta_0^6$. Chains with $\delta_\ell\to0$: **UNPROVED DEPENDENCY**, scalar countermodel given. `NEXT-LEMMAS` 1(b) unqualified: **INVALID INFERENCE**.

**Overall: NO GAP FOUND IN CHECKS** {above}; **remaining risk:** (a) memoised tables and multiple inner pairs are natural moves outside the model, and the proof does not extend to them as written; (b) vanishing gains; (c) variant (ii), multi-rectangle pieces, per-composition accounting; (d) this is one audit by an agent of the same family as the author, and "no gap found" proves nothing by itself. Nothing here bears on Part 2.

**Recommended status line:**
`Status: open — audit (2026-11-13): §3 theorem (adaptive e-free squaring, K' ≥ δ³K²(1−1/K')/1152, brute-force tables, sum accounting, single inner pair) NO GAP FOUND; hypothesis K ≤ K' redundant (any gain forces K < K'); remark (c) (memoised tables) INVALID as stated — variant unproved; chain corollary valid only for gains ≥ δ0 with c(δ0) ~ δ0^6, vanishing gains UNPROVED (scalar countermodel K_ℓ = 6+ℓ, e_ℓ = 100/(K_ℓ+300)); NEXT-LEMMAS 1(b) must be qualified; artefacts: anchored_iota ≠ proof's ι_p, stale −0.1561 in syn06_t0.summary.txt.`
