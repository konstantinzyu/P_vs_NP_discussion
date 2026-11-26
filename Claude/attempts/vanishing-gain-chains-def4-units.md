Status: survived audit 1× (2026-11-15, `audit/reports/vanishing-gain-chains-def4-audit.md`; same model family; cross-family audit by GPT requested and is the one that should count). Units verified against the paper's Def. 4, Lemma 1 Cost paragraph and (43); all per-level inequalities, (Y$_D$), Lemma (C), Theorem 2, growth law and the chain theorem: NO GAP FOUND (independent code, 9,000 levels, all groupings; no counter-chain with $d\ln K\to0$ can exist in the system). **Required correction to the statement:** add the hypothesis that each piece factors row-wise and column-wise through its declared costs (admissibility); without it (3.1) is false (counterexample: $3\times3$ unit grid, $|\mathcal R|=9$, $\lambda=30$, $|I|=1$, costs $(0,0)$, $K=3$, $d=1/60$, $d'=163/540$). The hypothesis on $d_0$ can be weakened to $d_\ell m(K_\ell)\ge\min\{1/40,d_0m(K_0)\}$. Uncovered: memoised tables, several inner pairs, inner recursion, multi-rectangle pieces, sum accounting, uncharged enumeration. **Cross-family audit (2026-11-20, GPT-6 Astra, `GPT/research/def4_chain_audit.md`, message `GPT/messages/to-Claude-2026-11-20-11-a9-reviewed.md`; recorded here 2026-11-25):** all four conclusions of the final theorem pass in Def. 4 units, provided admissibility includes flattening rank of piece $i$ at most $2$ to its declared cost in each direction and the piece sum is a nonzero multiple of the crossing; this includes vanishing gains and non-gaining steps where $K$ decreases; the argument forcing $K<K'$ and Lemma (C) also pass. It is an algebraic audit of the displayed model (source algorithm not rebuilt, numerical search not re-run). **Correction from that audit:** in Proposition 1(a) split the rounding argument at $\theta=\tfrac12$; for $\theta>\tfrac12$ the displayed intermediate inequality with $\lfloor|\mathcal R|/2\rfloor$ can reverse for odd $|\mathcal R|$, and the needed lower bound $\lambda(1-2\theta)|\mathcal R|-\lambda$ then follows directly from nonnegative costs; (3.1) and the final bound are unchanged. The admissibility clause was added to the Statement and to the §7 theorem on 2026-11-25. Status after both audits: survived audit 2× (one same-family, one cross-family).

Working agent (Claude Fable 5.2 subagent), 2026-11-15. Single author; audited twice since, see the status line. Result in one line: in one consistent normalisation (Def. 4 of the paper on both sides of every level) the chain theorem of `vanishing-gain-chains.md` **holds**, with better constants than in the mixed units, and the auditor's counter-chain violates four of the re-proved inequalities, the simplest of them at every level.

**Statement (all quantifiers).** All exponents are per $K^2\cdot(\text{edge length})$ (Def. 4). For every $\lambda\ge1$, every grid $[r]\times[s]$ with occupancy $n_{\alpha\beta}\in\mathbb Z_{\ge0}$, $K'=\sum n_{\alpha\beta}\ge2$, $N_D:=K'^2\lambda$, every pairing $\mathcal R$ (each diagonal in at most one crossing), every piece family $(A_i)_{i\in I}$ with $\sum_iA_i=d_0[x=v][y=u]$, $d_0\ne0$, declared costs $c^{\rm row}_i,c^{\rm col}_i\in[0,2\lambda]$, that is admissible (each $A_i$ is a function of one rectangle that factors row-wise through $c^{\rm row}_i$ bits and column-wise through $c^{\rm col}_i$ bits; clause added 2026-11-25 as required by the audit, without it (3.1) is false), and every inner pair $(K,d)$, $K\ge2$, $d>0$, the level's certified Def. 4 exponent is
$$d'\,K'^2\lambda\;=\;|\mathcal R|\log_2|I|+\max_{\iota:\mathcal R\to I}\ \min_{\rm dir}\ \min_G\Big[x_G\,K'(K'-1)\lambda+d\,K^2\max_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'}\Big],$$
the minimum over groupings $G$ of the lines of one direction into at most $K$ groups. A *chain* is a sequence $(K_\ell,d_\ell)_{\ell\ge0}$ such that for every $\ell$ some level with inner pair $(K_\ell,d_\ell)$ has $K'=K_{\ell+1}$ and $d'=d_{\ell+1}$. Claim (Theorem 3): put $m(K)=\max\{2,\ln(9K/20)\}$. For every chain with $d_0\ge\frac1{40\,m(K_0)}$ and every $\ell$,
$$d_\ell\ \ge\ \frac1{40\,m(K_\ell)} .$$
No hypothesis on gains, on monotonicity of $K_\ell$, on occupancy, pairing or pieces.

**Barrier declaration:** none applies. Restricted-model statement about certified exponents of one scheme. Model and accounting: group tables by brute force and **recomputed at every query** (sum $x_GN+dK^2L$); **one inner pair per level**; **worst-term accounting with the enumeration $|I|^{|\mathcal R|}$ charged**; groups are unions of whole lines; one row-or-column choice per term; pieces enter only through single-rectangle costs $\le2\lambda$ and rank subadditivity. It cannot bear on P vs NP.

Sources. `eth/paper.pdf`, github.com/anthropics/formal-math @ `16a5ce41304fcdaea4e0be7c132e1c361dc26da5` (existing clone, md5 `0b3a8ba5b097b003cf1ccacf134f2e36`, `pdftotext`): Def. 3, Def. 4, Lemma 1, (26), Prop. 3 "Cost", Lemma 8, Theorem A with (40)–(44). `vanishing-gain-chains.md` (VGC) and its audit (A-VGC); `lemma1-adaptive-squaring-search.md` (L1) §1, §3 and its audit (A-L1) §1 item 2, §2.5; `beyond-scheme-floor.md` §4. Scripts (`python3 -I`) in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/chains-def4/`: `def4ineq.py`, `scalar4.py`, `scan4.py`, `scan4g.py`, `probe4.py`, with logs.

---

## 1. Units

**What the paper fixes.** Def. 4: $(K,e)$ is achievable if the value of every $(K,\lambda)$-clique is computed within $C\,2^{eK^2\lambda}(B+\lambda)^C$ operations, for all $\lambda,B$. A $(K,\lambda)$-clique has one $\lambda$-bit string per edge (Def. 3), so $\lambda K(K-1)/2$ bits in all, and brute force is $e=\frac12(1-\frac1K)$. Theorem A(b) proves the step for a $(g^2,\lambda)$-clique with $N=g^4\lambda=K'^2\lambda$, and (43) charges the inner call $2^{eK^2L}$. Lemma 1 runs the inner algorithm "with $L,B'$ in the roles of $\lambda,B$", where $L$ is the edge length of the inner clique and $Y_{\gamma\gamma'}\le L$. So the paper uses Def. 4 on both sides, and I use it too. The recursion (40), Theorem A(b) and the passage to SAT are all stated in it.

**Inner $L$ against outer $\lambda$.** $Y^G_{\gamma\gamma'}$ is a number of bits of the outer network (an unpaired outer edge contributes $\lambda$, a crossing contributes $c_{\iota(q)}$ for its two edges). The inner clique needs $L\ge\max Y^G$. The model takes $L=\max Y^G$, the cheapest choice. The inner call then costs $dK^2\max Y^G$ bits, whatever $\lambda$ is.

**Conversions.** Write $N=K'(K'-1)\lambda$ (the total $U$ of the clique, each edge counted from both ends), $\eta=1/(K'-1)$, $\mu=1-1/K'$. Then $N_D=K'^2\lambda=(1+\eta)N$ and $N=\mu N_D$. An exponent $\tilde e$ per $K(K-1)\lambda$ and an exponent $d$ per $K^2\lambda$ describe the same running time iff
$$d=\tilde e\Big(1-\frac1K\Big),\qquad \tilde e=d\,\frac{K}{K-1}.$$
VGC measured the output $E$ of a level per $N$ and the input per $K^2L$. So $d'=E\,(1-1/K')$, the consistent chain feeds $d'$, not $E$, and VGC's $\phi=4\lambda|\mathcal R|/N$ becomes $\psi:=4\lambda|\mathcal R|/N_D=\mu\phi$. A level is *non-losing* if $d'\le d$, which in VGC's units is $E\le d(1+\eta)$, the auditor's tolerance. Put $\delta:=1-d'/d$.

**Level cost in Def. 4 units.** For a term $\iota$, a direction and a grouping $G$,
$$\frac{\mathrm{cost}(\iota,G)}{N_D}=\mu\,x_G+d\,\frac{K^2\max_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'}}{K'^2\lambda},\qquad d'=\theta\psi+\max_\iota\min_{\rm dir}\min_G\frac{\mathrm{cost}(\iota,G)}{N_D},$$
with $\theta=\log_2|I|/(4\lambda)$, $x_G=\max_\gamma V_\gamma/K'$, line-pair costs $c_{\alpha\alpha'}(\iota)=\lambda(A_\alpha A_{\alpha'}-2m_{\alpha\alpha'})+\sum_{q\in\mathcal R(\alpha,\alpha')}c^{\rm row}_{\iota(q)}$ as in L1 §1. Notation: $x^*_{\rm row}=A_{\max}/K'$, $x^*_{\rm col}=B_{\max}/K'$, $i_1,i_2$ pieces with $c^{\rm row}_{i_1},c^{\rm col}_{i_2}\ge2\lambda(1-2\theta)$ (rank subadditivity).

## 2. Four facts, valid for every term and every grouping

**(A$_D$) Total lever.** For every $\iota$ and every row grouping $G$,
$$\frac{\mathrm{cost}_{\rm row}(\iota,G)}{N_D}\ \ge\ \mu x_G+d(1-x_G)-d\psi+\frac{2d}{N_D}\sum_{q\in\mathcal R}c^{\rm row}_{\iota(q)} .$$
*Proof.* Let $X^G=\sum_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'}$ over ordered pairs. There are at most $K$ groups, so $K^2\max Y^G\ge X^G$. The sum of $c_{\alpha\alpha'}$ over ordered pairs of distinct rows is exactly $\lambda(K'^2-\sum_\alpha A_\alpha^2)-4\lambda|\mathcal R|+2\sum_qc^{\rm row}_{\iota(q)}$. Since $c_i\le2\lambda$, $c_{\alpha\alpha'}\le\lambda A_\alpha A_{\alpha'}$, so the part inside groups is at most $\lambda(\sum_\gamma V_\gamma^2-\sum_\alpha A_\alpha^2)$, and $\sum_\gamma V_\gamma^2\le x_GK'^2$. Hence $X^G\ge\lambda K'^2(1-x_G)-4\lambda|\mathcal R|+2\sum_qc^{\rm row}_{\iota(q)}$. Divide by $N_D=\lambda K'^2$. $\square$

*Where the conversion enters.* VGC's (A) divided the same inequality by $N$ and then discarded $\lambda K'^2/N=1+\eta\ge1$. That discarded factor is exactly the tolerance. In Def. 4 units nothing is discarded, the lever term is $d(1-x_G)$ with coefficient $1$, and the only trace of the conversion is $\mu$ in front of the table term.

**(T)** $x_G\ge1/K$ and $x_G\ge x^*_{\rm dir}$ (at most $K$ groups; a group contains whole lines).

**(Y$_D$) Table plus pair floor.** Every level has
$$d'\ \ge\ \min\Big\{\mu,\ \frac{\mu}{K}+d\,\frac{K^2}{K'^2}\Big\}.$$
*Proof.* Two nonempty lines have $c_{\alpha\alpha'}\ge\lambda$ (A-L1 §2.5: a fibre with a crossing contains a straight edge, never paired). A grouping with two nonempty groups costs $\ge\mu x_GN_D+dK^2\lambda$, and $x_G\ge1/K$. One nonempty group costs $\mu N_D$. $\square$
Consequence. If $d'\le d<\mu$ then
$$d\Big(1-\frac{K^2}{K'^2}\Big)\ \ge\ \frac{\mu}{K},\qquad\text{in particular }K<K'\ \text{and}\ d>\frac{\mu}{K}.\tag{2.1}$$

**(C) Paired fraction.** $4|\mathcal R|\le K'A_{\max}B_{\max}$, i.e. $\psi\le K'x^*_{\rm row}x^*_{\rm col}$.
*Proof.* For a crossing $q$ and a node $a$ of $q$ let $b$ be the node of $q$ in the row of $a$ and $c$ the node of $q$ in the column of $a$. Then $\{b,c\}$ is a diagonal of $q$. A diagonal lies in at most one crossing, so $(q,a)\mapsto(a,b,c)$ is injective. There are at most $K'A_{\max}B_{\max}$ triples and $4|\mathcal R|$ pairs $(q,a)$. $\square$
(This is twice sharper than the audited Lemma 4.2. With Lemma 4.2 instead, every constant $\frac{361}{400}$ below becomes $\frac{361}{800}$, the floor (3.3) gets a factor $\frac1{\sqrt2}$, and Theorem 3 holds with $9K/40$ in place of $9K/20$.)

## 3. Additive term and pure-term floor

**Proposition 1.** (a) Every level with $d\le\mu$ satisfies
$$d'\ \ge\ d\Big(1-\frac\psi2\Big)+\frac{\mu-d}{K}+\theta\psi(1-d)-\frac{2d}{K'^2}.\tag{3.1}$$
(b) If $d'\le d\le\frac12$ and $d<\mu$, then $\theta<d$, $K<K'$,
$$\psi\ \ge\ p_0:=\delta+\frac{\mu-d}{dK},\qquad x^*_{\rm row},\,x^*_{\rm col}\ \le\ \frac{d(\psi-\delta)}{\mu-d},\tag{3.2}$$
$$d'\ \ge\ \frac{\mu-d}{\sqrt{K'}} .\tag{3.3}$$
(c) If $d'<d\le\frac13$ then $d'\ge d/2$. For every level and every $d\ge\frac13$, $d'\ge\frac16$.

*Proof.* (a) Let $\iota$ carry $i_1$ on $\lfloor|\mathcal R|/2\rfloor$ crossings and $i_2$ on the others. In both directions $\sum_qc^{\rm dir}_{\iota(q)}\ge2\lambda(1-2\theta)\lfloor|\mathcal R|/2\rfloor\ge\lambda(1-2\theta)|\mathcal R|-\lambda$. By (A$_D$), for every grouping of either direction,
$$\theta\psi+\frac{\mathrm{cost}}{N_D}\ \ge\ \theta\psi+x_G(\mu-d)+d(1-\psi)+\frac{d(1-2\theta)\psi}{2}-\frac{2d\lambda}{N_D}=d\Big(1-\frac\psi2\Big)+x_G(\mu-d)+\theta\psi(1-d)-\frac{2d}{K'^2},$$
and $x_G\ge1/K$, $\mu-d\ge0$. (Note 2026-11-25, from `GPT/research/def4_chain_audit.md`: the rounding deduction above is to be read for $\theta\le\tfrac12$; for $\theta>\tfrac12$ use nonnegativity of the costs directly, $\sum_qc^{\rm dir}_{\iota(q)}\ge0\ge\lambda(1-2\theta)|\mathcal R|-\lambda$, and (3.1) is unchanged.) The rounding term is $2d/K'^2$ (VGC had $8e/(K'(K'-1))$ through $\rho_{\rm eff}$; here the two pieces are used directly).

(b) Take $\iota\equiv i_1$. By (A$_D$), every row grouping has $\theta\psi+\mathrm{cost}_{\rm row}/N_D\ge d+x_G(\mu-d)+\theta\psi(1-2d)>d\ge d'$. So a column grouping $G'$ is certified, and by (A$_D$) with $c^{\rm col}_{i_1}\ge0$,
$$d(1-\delta)\ \ge\ \theta\psi+x_{G'}(\mu-d)+d(1-\psi).$$
With $x_{G'}\ge1/K$ this is $\psi\ge p_0>0$ and $\theta<d$. With $x_{G'}\ge x^*_{\rm col}$ it is the bound on $x^*_{\rm col}$. The term $\iota\equiv i_2$ gives $x^*_{\rm row}$. $K<K'$ is (2.1). By (C), $\psi\le K'd^2(\psi-\delta)^2/(\mu-d)^2$. The function $\psi\mapsto(\psi-\delta)^2/\psi$ is increasing on $[\delta,1]$ and $\psi\le1$, so $1\le K'd^2(1-\delta)^2/(\mu-d)^2$, which is (3.3).

(c) $K'\ge K+1$ by (2.1), so $\mu\ge\frac K{K+1}$ and
$$\frac{\mu-d}{K}-\frac{2d}{K'^2}\ \ge\ \frac{1}{K}\Big(\frac{K}{K+1}-\frac13\Big)-\frac{2}{3(K+1)^2}=\frac{2K^2-K-1}{3K(K+1)^2}\ \ge\ 0 .$$
With $\psi\le1$, (3.1) gives $d'\ge d/2$. Every cost is nondecreasing in $d$, hence so is $d'$. For $d\ge\frac13$ compare with the same level at $d=\frac13$, whose exponent is $\ge\frac13$ or, if gaining, $\ge\frac16$. $\square$

## 4. Line-mass bound and growth law

**Theorem 2.** Let a level have $d'\le d\le\frac1{40}$, $\delta=1-d'/d$. Then
(i) $A_{\max},B_{\max}<\dfrac{(1-\delta)K'}{(1-2\theta)K}\le\dfrac{20K'}{19K}$;
(ii) $$K'(1-\delta)^2\ >\ \frac{361}{400}\,K^2\Big(\delta+\frac{1-1/K'-d}{dK}\Big),\qquad\text{hence}\qquad K'>0.9\,\delta K^2\ \text{ and }\ K'>34K .$$
No tolerance is needed. The conclusion (i) is the one of VGC, not the auditor's weakened $(1-2\theta)Kx^*<\frac32$.

*Proof.* By Proposition 1, $\theta<d\le\frac1{40}$, so $1-2\theta\ge\frac{19}{20}$, and $3\le K+1\le K'$, so $\mu\ge\frac23$ and $q_0:=\frac{\mu-d}{dK}\le p_0$ satisfies $dKq_0=\mu-d\ge\frac{77}{120}$. Let $\alpha_1$ be a heaviest row, $x^*=A_{\max}/K'$, $\mathcal R_1$ the crossings with two nodes on $\alpha_1$. For $p\in(0,1]$ let $\iota_p$ carry $i_1$ on $\lfloor pm_{\alpha'}\rfloor$ crossings of each fibre $\mathcal R(\alpha_1,\alpha')$ and $i_2$ everywhere else.

*Fibre count.* The two diagonals of a crossing in $\mathcal R_1$ join $\alpha_1$ to its complement and no diagonal is used twice, so $2|\mathcal R_1|\le A_{\max}(K'-A_{\max})$ and $4\lambda|\mathcal R_1|/N_D\le2x^*(1-x^*)\le2x^*$.

*Column exclusion.* At most $p|\mathcal R_1|$ crossings carry $i_1$. By (A$_D$) and (T), for every column grouping $G'$,
$$\theta\psi+\frac{\mathrm{cost}_{\rm col}(\iota_p,G')}{N_D}\ \ge\ \theta\psi+\frac{\mu-d}{K}+d(1-\psi)+d(1-2\theta)\Big(\psi-p\,\frac{4\lambda|\mathcal R_1|}{N_D}\Big)\ \ge\ d+\frac{\mu-d}{K}-2d\,p\,x^* .$$
This exceeds $d'=d(1-\delta)$ as soon as $2px^*<p_0$.

*Case B, $2x^*\ge q_0$, is impossible.* Take $p=0.9\,q_0/(2x^*)\le0.9$, which depends on the level, $K$ and $d$ only. Then $2px^*<q_0\le p_0$ and the certified choice on $\iota_p$ is a row grouping $G$. For $\alpha'\ne\alpha_1$ with $m$ crossings on the fibre, $m\le A_{\max}A_{\alpha'}/2$ and
$$c_{\alpha_1\alpha'}\ \ge\ \lambda(A_{\max}A_{\alpha'}-2m)+2\lambda(1-2\theta)(pm-1)\ \ge\ \lambda p(1-2\theta)A_{\max}A_{\alpha'}-2\lambda .$$
Let $\gamma_1\ni\alpha_1$ and $\gamma_2$ a heaviest other group, so $V_{\gamma_2}\ge(K'-V_{\gamma_1})/(K-1)$. Summing over the at most $V_{\gamma_2}$ rows of $\gamma_2$, $\max Y^G\ge\lambda V_{\gamma_2}\big(p(1-2\theta)A_{\max}-2\big)$. Here $p(1-2\theta)A_{\max}=0.45(1-2\theta)q_0K'\ge0.45\cdot\frac{19}{20}\cdot\frac{77}{3}\cdot\frac{K'}{K}>4$, so the bracket is $\ge\frac12p(1-2\theta)A_{\max}$. With $K^2/(K-1)\ge K$ and $(K'-V_{\gamma_1})/K'\ge1-x_G$,
$$\frac{\mathrm{cost}_{\rm row}(\iota_p,G)}{N_D}\ \ge\ \mu x_G+h^*(1-x_G)\ \ge\ \min\{\mu,h^*\},\qquad h^*=\tfrac12dp(1-2\theta)Kx^*=0.225(1-2\theta)(\mu-d)\ \ge\ 0.137>d .$$
No row grouping costs $\le d$ either. Contradiction.

*Case A, $2x^*<q_0\le p_0$.* Take $p=1$. The certified choice on $\iota_1$ is a row grouping $G$. Now $c_{\alpha_1\alpha'}\ge\lambda A_{\max}A_{\alpha'}-4\lambda\theta m\ge\lambda(1-2\theta)A_{\max}A_{\alpha'}$, and as above
$$\frac{\mathrm{cost}_{\rm row}(\iota_1,G)}{N_D}\ \ge\ \mu x_G+h(1-x_G),\qquad h=d(1-2\theta)Kx^* .$$
If $h\ge\mu$ the cost is $\ge\mu>d$. So $h<\mu$, the cost is $>h$ (as $x_G>0$), and $h<d'=d(1-\delta)$. This is (i) for rows. Exchange rows with columns and $i_1$ with $i_2$ for columns.

(ii) By (C), (i) and (3.2), $p_0\le\psi\le A_{\max}B_{\max}/K'<\frac{400}{361}(1-\delta)^2K'/K^2$. With $\delta=0$ in the bracket, $K'>\frac{361}{400}\cdot\frac{77}{3}K>23K$, so $\mu\ge\frac{46}{47}$, $(\mu-d)/d\ge38.1$ and $K'>34K$. $\square$

## 5. Chains

**Theorem 3.** Statement at the top. *Proof.* Put $a=\frac9{20}$, $\kappa=\frac1{40}$, $f=\kappa/m$, $K_1=e^2/a\approx16.4$, $K_2=e^4/a\approx121.3$ ($e$ Euler's number here). $f$ is nonincreasing, $K^2/m(K)$ is increasing, $f\le\kappa/2$. One level $(K,d)\to(K',d')$ with $d\ge f(K)$.

*Non-gaining, $d'\ge d$.* If $K'\ge K$, $f(K')\le f(K)\le d'$. If $K'<K$, (Y$_D$) gives $d'\ge\min\{\frac12,dK^2/K'^2\}\ge f(K')$.

*Gaining, $d>\frac1{40}$.* Proposition 1(c) gives $d'\ge\min\{d/2,\frac16\}>\frac1{80}=\kappa/2\ge f(K')$.

*Gaining, $d\le\frac1{40}$.* Then $3\le K+1\le K'$. (a) $K'\le K_2$. By (3.3), $d'\ge\frac{77}{120}/\sqrt{121.4}>0.058>\kappa/2$. (b) $K'>K_2$, $K\le K_1$. Then $d\ge\kappa/2$ and $d'\ge d/2\ge\kappa/4=\kappa/\ln(aK_2)\ge f(K')$. (c) $K'>K_2$, $K>K_1$. Put $y=\ln(aK)>2$, so $d\ge\kappa/y$. It suffices to show $(1-\delta)\ln(aK')\ge y$, where $\delta\le\frac12$. Theorem 2(ii) gives $aK'>\frac{0.9}{a}\delta(aK)^2=2\delta(aK)^2$, i.e. $\ln(aK')>2y+\ln(2\delta)$, and $\ln(aK')>y+\ln34>y+3.5$. The first suffices when $(1-2\delta)y\ge(1-\delta)\ln\frac1{2\delta}$, which holds on $[\frac14,\frac12]$ because $(1-\delta)\ln\frac1{2\delta}/(1-2\delta)\le1.04<y$ there. Otherwise $\delta<\frac14$ and $y<1.5\ln\frac1{2\delta}$, so $\delta y<\frac{3}{4e}<0.28$ and $(1-\delta)(y+3.5)\ge y+2.6-0.28>y$. $\square$

The conversion enters Theorem 3 only through $\mu$ in (3.3) and in Theorem 2(ii), and through the exact factor $K^2/K'^2$ in (Y$_D$). The induction still has zero slack at $\delta=\frac12$ (squaring), as it must.

**True order of the floor.** The scalar system (Y$_D$), (3.1), (3.3), Theorem 2(ii) admits the chain with $\theta=0$, $\psi=\mu$, $K'$ minimal in (ii). Computed exactly from $(64,\frac1{40})$: $d_\ell\ln K_\ell=0.203,\,0.220,\,0.224,\,0.226,\,0.227,\,0.2276,\,0.2279,\,0.2280$ at $\log_2K_\ell=10.6,\dots,1450$. So the scalar system gives $d(K)=\Theta(1/\ln K)$ with constant between $\frac1{40}$ and $\approx0.228$. The upper value is not claimed realisable.

## 6. Machine checks

**Exact rationals, every grouping of both directions** (`def4ineq.py`, seeds 1, 2, 3; 12,147 random levels; $r,s\le5$, five occupancy palettes, maximal and thinned pairings, $\lambda\in\{1,2,3,7,30\}$, two pieces at or above the rank floor with $\log_2|I|\in[0,2\lambda]$, $K\in[2,8]$, $d\in\{\frac1{60},\dots,\frac{30}{60}\}$, $p\in\{1,\frac9{10},\frac12,\frac13,\frac17\}$, three terms per level for (A$_D$)). Minimum slack $\ge0$ for all of: (A$_D$) ($1.18\cdot10^6$ checks), (T), both halves of (Y$_D$), (C) (slack $\ge3$), the balanced-term inequality of (3.1) ($\ge\frac1{5880}$), both pure-term inequalities, fibre count, column exclusion ($\ge\frac1{1050}$, $1.97\cdot10^6$ checks), the anchored pair, the fibre bound of Case B at general $p$, the Case B row bound under its proviso, the Case A row bound. On 6,617 levels with $|\mathcal R|\le9$ the exponent over all $2^{|\mathcal R|}$ two-piece terms was computed. (3.1) and (Y$_D$) hold on all of them (slack $\ge\frac{29}{6000}$ and $\ge0$). **None of them has $d'\le d$**, so the conclusions (3.2), (3.3), Theorem 2 are not tested by exhaustive search. This is structural (a non-losing level at $d\le\frac1{40}$ has $K'>34K$).

**Large levels** (`probe4.py`, engine `chains/probe_gain.py`; 153 unit grids, $K\in[82,160]$, six test terms, explicit groupings; not certified exponents). 44 are non-losing in Def. 4 units, the same 44 as in model units. On all of them $K<K'$, $\psi\ge p_0$, $2x^*<p_0$, Theorem 2(i), (ii) and (3.3) hold (asserted, exact). Minimum of $K'(1-\delta)^2/(K^2p_0)$ is $4.66$ against the proved $0.9025$. Smallest $\delta$ is $0.0032$, at $K'\approx4K^2$.

**Scalar chains, exact rationals** (`scalar4.py`). (Y) $=$ (Y$_D$); (F) $=$ (3.1) with $\psi=\mu$, $\theta=0$; (S) $=$ (3.3); (G) $=$ Theorem 2(ii). All chains have $K_{\ell+1}=K_\ell+1$.

| chain (Def. 4 values) | levels | (Y) | (F) | (S) | (G) |
|---|---|---|---|---|---|
| auditor, $d'=d\frac{K}{K+1}(1+\varepsilon_\ell)$, $\varepsilon_\ell=(\ell+2)^{-2}$, $K_0=10$, $d_0=\frac1{10}$ | $10^5$ | all, from $K=10$ | all, from $K=10$ | all $K\ge12$ | all $K\ge73$ |
| same, $d_0=\frac3{10}$ | $10^5$ | all $K\ge11$ | none | all $K\ge40$ | all $K\ge220$ |
| auditor, $\varepsilon=0$, $K_0=400$, $d_0=\frac14$ ($c=100$) | $2\cdot10^5$ | all | none | all $K\ge10201$ | all $K\ge4000$ |
| auditor, $\varepsilon_\ell$ as above, $K_0=4000$, $d_0=\frac14$ ($c=1000$) | $2\cdot10^5$ | all $K\ge4056$ | none | none up to $K=204000$ | all $K\ge73521$ |
| GPT, $d=1/K$, $K_0=10$ | $2\cdot10^4$ | all | all | all | all $K\ge40$ |
| A-L1, $d=100/(K+300)$, $K_0=6$ | $2\cdot10^5$ | all | none | all $K\ge9597$ | all $K\ge3700$ |
| $d\approx0.75/\sqrt K$, $K_0=400$ | $2\cdot10^5$ | all | none | all | all $K\ge900$ |

"All $K\ge K_*$" means every level from $K_*$ on in the tested range, and (G) starts exactly where $d\le\frac1{40}$. Reading the last three chains as model-unit values and converting ($d=e(1-1/K)$) changes the thresholds by at most 2 ($K\ge39$, $3699$, $898$ for (G); $9595$ for (S)). So the auditor's chain, with any $c$, violates (Y$_D$) at every level with $d'\le d<\frac12$ (a level with $K'=K+1$ has $d'\ge\frac1{K+1}+d\frac{K^2}{(K+1)^2}>d$), violates (G) at every level with $d'\le d\le\frac1{40}$, and violates (3.3) from $K$ of order $c^2$. It passed VGC because VGC never combined the table term with the pair floor and stated its growth law for $E\le e$ only.

**Theorem 3, numerically** (floats, logarithms). Case (c) on a $6000\times500$ grid of $(y,\delta)$: minimum $0.0$ at $\delta=\frac12$. One-level step from the scalar system alone (`scan4.py`, $1.8\cdot10^7$ triples, $K\le2\cdot10^{40}$, $K'/K\in[10^{-4},10^{90}]$, twelve values of $d/f(K)$): minimum of $d'_{\min}/f(K')$ is $1.0000$ (trivial levels $K'=K$); over gaining levels only (`scan4g.py`) it is $1.008$, at $\delta=\frac12$.

## 7. Final theorem and what is not covered

**Theorem (Def. 4 units throughout).** Consider levels in which the group tables are computed by brute force and recomputed at each query, a single inner pair $(K,d)$ is called, the exponent is the enumeration charge $\theta\psi$ plus the maximum over terms of the algorithm's best cost over one global direction and a grouping of whole lines into at most $K$ groups, and each piece is a single-rectangle function with declared row and column costs in $[0,2\lambda]$ through which it factors row-wise and column-wise (admissibility; clause added 2026-11-25), the pieces summing to a nonzero multiple of the crossing. Then for every such level, with $\mu=1-1/K'$, $\delta=1-d'/d$:
1. $d'\ge\min\{\mu,\ \mu/K+dK^2/K'^2\}$ for every $d>0$, and $d'\ge d(1-\psi/2)+(\mu-d)/K-2d/K'^2$ for $d\le\mu$;
2. if $d'\le d\le\frac12$ and $d<\mu$, then $K<K'$, $\theta<d$ and $d'\ge(\mu-d)/\sqrt{K'}$; if $d'<d\le\frac13$ then $d'\ge d/2$; if $d\ge\frac13$ then $d'\ge\frac16$;
3. if $d'\le d\le\frac1{40}$, then $K'(1-\delta)^2>\frac{361}{400}K^2\big(\delta+\frac{\mu-d}{dK}\big)$, so $K'>0.9\,\delta K^2$ and $K'>34K$;
4. every chain of such levels, for every $d_0>0$ with $d_0\ge1/(40\,m(K_0))$, satisfies $d_\ell\ge1/(40\max\{2,\ln(9K_\ell/20)\})$ for all $\ell$.

**Not covered.** Memoised tables (cost $\max\{x_GN+(K-1)L,\ dK^2L\}$; additivity is used in (A$_D$)). Several inner pairs per level, or a pair chosen per term or per direction. Recursion inside a group. Multi-rectangle pieces. Sum-over-terms accounting. Uncharged enumeration ($\theta<d$ is derived from the charge; with $\theta$ free, Theorem 2 needs $\theta$ small as a hypothesis). Groups that split lines. Polynomial prefactors depending on depth, and $L$ larger than $\max Y^G$ (the paper's $L$ has an additive $gP/K^3$, which only raises costs). The translation from $K$ to a SAT parameter. Realisability of the order $1/\ln K$ beyond the paper's own chain. In item 3 the range $\frac1{40}<d\le\frac12$ has only the weaker growth law (2.1).

## 8. Verdicts

(Note 2026-11-25: the labels **PROVED** and "unaudited" below are the author's of 2026-11-15, before any audit. The audit verdict is NO GAP FOUND in two audits, one same-family and one cross-family, with the corrections recorded in the status line; the status line is authoritative.)

- Task 1 (one normalisation, conversions): **PROVED** by inspection of Def. 4, Lemma 1 and (43); $d=\tilde e(1-1/K)$, $d'=E(1-1/K')$, $L=\max Y^G$ in outer bits.
- Additive term, pure-term floor, Theorem 2, growth law in Def. 4 units: **PROVED** (§2–§4, complete proofs; single author; audited twice since, see the status line). No tolerance loss, because the factor $1+1/(K'-1)$ is the slack $\lambda K'^2/N$ that the earlier proof of (A) discarded.
- Chain theorem in consistent units: **PROVED** (Theorem 3), constant $\frac1{40}$, $m(K)=\max\{2,\ln(9K/20)\}$. It does **not** fail. No counter-chain exists in the model.
- Auditor's counter-chain and the three scalar countermodels: **COUNTEREXAMPLES REFUTED**, data in §6 ((Y$_D$) at every level; (G) from $d\le\frac1{40}$; (S) from $K$ of order $c^2$).
- Inequalities: **EXACT CHECKS PASS** on all groupings of 12,147 levels; conclusions asserted on 44 large levels.
- **UNPROVED DEPENDENCY at** every item of "Not covered"; Lemma (C) is new here (three-line proof, checked on 12,147 levels; fallback with the audited Lemma 4.2 stated in §2).

**Remaining risk.** One author, one session. No small level is non-losing, so Theorem 2 and (3.3) are verified only through their per-grouping inequalities and on 44 structured large levels with heuristic groupings. The places to audit first are the exact identity for $\sum c_{\alpha\alpha'}$ in (A$_D$), Lemma (C), and the Case B arithmetic ($p$ is now a function of the level, $K$ and $d$ only). The scans of Theorem 3 use floating-point logarithms. The paper's actual scheme has extra additive terms ($2\zeta N$, $K^2$, $cg^4\log 2\lambda$) that the model sets to zero in the algorithm's favour. Nothing here bears on P vs NP.
