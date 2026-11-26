# Literature map 02: Algorithms-to-lower-bounds, Range Avoidance, SAT time–space, magnification

Compiled 2026-11-01. Every item carries a "Verified" line stating what primary source was checked. Notation: $\mathrm{SIZE}[s]$ = languages with Boolean circuits of size $s(n)$; "i.o." = infinitely many $n$; "a.e." = all large $n$; $\mathrm{E}=\mathrm{TIME}[2^{O(n)}]$; $\mathrm{S_2E}$ = symmetric-alternation exponential time; $\mathrm{E}^{\mathrm{NP}}\subseteq \mathrm{S_2E}\subseteq \mathrm{ZPE}^{\mathrm{NP}}$; Avoid = range avoidance (given $C:\{0,1\}^n\to\{0,1\}^{m}$, $m>n$, output $y\notin \mathrm{Range}(C)$).

---

## A. Established theorems

### A1. Williams' framework (circuit-analysis algorithms ⇒ circuit lower bounds)

**[IKW02] Impagliazzo–Kabanets–Wigderson, "In search of an easy witness", JCSS 65(4):672–694, 2002 (CCC'01).**
Easy witness lemma: if $\mathrm{NEXP}\subseteq \mathrm{P/poly}$ then every NEXP verifier has witnesses encodable by poly-size circuits; hence $\mathrm{NEXP}\subseteq \mathrm{P/poly}\Rightarrow \mathrm{NEXP}=\mathrm{MA}$; any derandomization of MA implies NEXP $\not\subseteq$ P/poly.
Verified: yes (Kabanets' page https://www.cs.sfu.ca/~kabanets/Research/ikw.html).

**[Wil10] Williams, "Improving exhaustive search implies superpolynomial lower bounds", STOC 2010 / SICOMP 2013.**
A Circuit-SAT algorithm for $n^{k}$-size circuits running in time $2^{n}/n^{\omega(1)}$ (for all $k$) implies $\mathrm{NEXP}\not\subseteq \mathrm{P/poly}$.
Verified: partially (cited as the base of [Wil11]; not fetched directly).

**[Wil11] Williams, "Non-uniform ACC circuit lower bounds", CCC 2011 (best paper); JACM 61(1), 2014.**
Thm 1.1: $\mathrm{NTIME}[2^n]$ has no poly-size (indeed quasi-poly-size) non-uniform ACC circuits. Thm 1.2: for each depth $d$ and modulus $m$ there is $\delta>0$ and $L\in\mathrm{E}^{\mathrm{NP}}$ with no depth-$d$ $\mathrm{ACC}[m]$ circuits of size $2^{n^\delta}$. Proof: a faster-than-$2^n$ ACC-SAT algorithm plus [IKW02]-type easy-witness argument.
Verified: yes (https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf).

**[MW18] Murray–Williams, "Circuit lower bounds for nondeterministic quasi-polytime: an easy witness lemma for NP and NQP", STOC 2018; ECCC TR17-188.**
Easy witness lemma for NP: if $\mathrm{NP}\subseteq\mathrm{SIZE}[n^k]$ then NP witnesses have circuits of size $n^{O(k^3)}$; same for $\mathrm{NQP}=\mathrm{NTIME}[2^{\mathrm{polylog}\,n}]$. Consequence: for every $k$, $\mathrm{NQP}\not\subseteq \mathrm{ACC^0\circ THR}$ of size $n^{\log^k n}$ (so $\mathrm{NQP}\not\subseteq\mathrm{ACC^0}$).
Verified: yes (https://eccc.weizmann.ac.il/report/2017/188/).

**[CR20] Chen–Ren, "Strong average-case circuit lower bounds from non-trivial derandomization", STOC 2020; ECCC TR20-010.**
Non-trivial nondeterministic CAPP algorithms (estimate acceptance probability of size-$S$ $\mathcal C$-circuits to $\pm 1/S$ in time $2^{n}/n^{\omega(1)}$) imply $\mathrm{NQP}$ (and $\mathrm{E}^{\mathrm{NP}}$) cannot be $(1/2+1/n^{\omega(1)})$-approximated by poly-size $\mathcal C$ circuits, for $\mathcal C\in\{\mathrm{ACC^0}, \mathrm{Sum\circ THR},\dots\}$; unconditionally for ACC$^0$.
Verified: yes (https://eccc.weizmann.ac.il/report/2020/010/).

**[CLW20] Chen–Lyu–Williams, "Almost-everywhere circuit lower bounds from non-trivial derandomization", FOCS 2020; ECCC TR20-150.**
There is $f\in\mathrm{E}^{\mathrm{NP}}$ such that for all large $n$, no $\mathrm{ACC^0}$ circuit of size $2^{n^{\varepsilon}}$ computes $f_n$ with accuracy $1/2+2^{-n^{\varepsilon}}$ (some $\varepsilon=\varepsilon(d,m)>0$). Tool: a constructive NTIME hierarchy ("refuters") converting i.o. algorithmic-method bounds into a.e. bounds.
Verified: yes (https://eccc.weizmann.ac.il/report/2020/150/).

### A2. Range avoidance and near-maximum circuit lower bounds

**[KKMP21] Kleinberg–Korten–Mitropolsky–Papadimitriou, "Total functions in the polynomial hierarchy", ITCS 2021, doi:10.4230/LIPIcs.ITCS.2021.44.**
Introduces the problem (as "1-Empty"/Empty) and the class APEPP (abundant polynomial empty pigeonhole principle) in the "total function polynomial hierarchy".
Verified: partially (DOI and attribution checked via Fortnow–Gasarch blog post of 2026-05; ITCS page not fetched).

**[Kor21] Korten, "The hardest explicit construction", FOCS 2021; arXiv:2106.00875.**
Constructing a truth table of (near-)maximal circuit complexity is complete for APEPP under $\mathrm{P}^{\mathrm{NP}}$ reductions (via Jeřábek 2004, re-read as a search reduction). Corollary: $\mathrm{EXP}^{\mathrm{NP}}$ contains a language of circuit complexity $2^{n^{\Omega(1)}}$ iff it contains one of complexity $2^n/(2n)$. Ramsey graphs, rigid matrices, extractors, codes reduce to Avoid.
Verified: yes (https://arxiv.org/abs/2106.00875v1).

**[RSW22] Ren–Santhanam–Wang, "On the range avoidance problem for circuits", FOCS 2022; ECCC TR22-048.**
(1) $\mathrm{FP}^{\mathrm{NP}}$ framework for $\mathcal C$-Avoid from circuit-analysis data structures; unconditional nontrivial $\mathrm{FP}^{\mathrm{NP}}$ algorithm for De Morgan formula Avoid (rectangular PCPs of proximity). (2) Circuit lower bounds for $\mathrm{E}^{\mathrm{NP}}$ are *equivalent* to circuit-analysis algorithms with $\mathrm{E}^{\mathrm{NP}}$ preprocessing (both i.o. and a.e.). (3) $\mathrm{AC^0}$-Avoid with polynomial stretch in $\mathrm{FP}^{\mathrm{NP}}$ ⇒ lower bounds against $\mathrm{NC^1}$; $\mathrm{NC^0_4}$-Avoid with stretch $n+n^{o(1)}$ ⇒ lower bounds against $\mathrm{NC^1}$ and branching programs. (4) Avoid $\in\mathrm{FNP}$ iff some propositional proof system breaks every non-uniform proof-complexity generator.
Verified: yes (https://eccc.weizmann.ac.il/report/2022/048).

**[GLW22] Guruswami–Lyu–Wang, "Range avoidance for low-depth circuits and connections to pseudorandomness", RANDOM 2022, doi:10.4230/LIPIcs.APPROX/RANDOM.2022.20.**
Avoid for $\mathrm{NC^0}$ circuits and connections to PRGs.
Verified: partially (DOI located; abstract not fetched).

**[ILW23] Ilango–Li–Williams, "Indistinguishability obfuscation, range avoidance, and bounded arithmetic", STOC 2023; ECCC TR23-038.**
If subexponentially secure iO exists, then Avoid $\in\mathrm{FP}$ implies $\mathrm{NP}=\mathrm{coNP}$. Also hardness under polynomially secure iO + a weak NETH variant; and (under iO + $\mathrm{coNP}\not\subseteq$ i.o.-AM) the dual weak pigeonhole principle is unprovable in $\mathrm{PV}_1$, separating $\mathrm{PV}_1$ from Jeřábek's $\mathrm{APC}_1$.
Verified: yes (https://eccc.weizmann.ac.il/report/2023/038/).

**[CHR24] Chen–Hirahara–Ren, "Symmetric exponential time requires near-maximum circuit size", STOC 2024; arXiv:2309.12912, ECCC TR23-144.**
Thm: $\mathrm{S_2E}/_1\not\subseteq\mathrm{SIZE}[2^n/n]$ (i.o. sense). Corollaries: same for $\Sigma_2\mathrm{E}$, $(\Sigma_2\mathrm{E}\cap\Pi_2\mathrm{E})/_1$, $\mathrm{ZPE}^{\mathrm{NP}}/_1$. Key tool: an unconditional *pseudodeterministic* $\mathrm{FZPP}^{\mathrm{NP}}/_1$ algorithm solving Avoid on infinitely many input lengths (output is a canonical $y_C$ w.p. $\ge 2/3$, else $\bot$). Yields i.o. pseudodeterministic $\mathrm{FZPP}^{\mathrm{NP}}/_1$ constructions of Ramsey graphs, rigid matrices, two-source extractors, linear codes, $K^{\mathrm{poly}}$-random strings. Proofs relativize. Previously best: $\Delta_3\mathrm{E}=\mathrm{E}^{\Sigma_2\mathrm P}$ (Miltersen–Vinodchandran–Watanabe 1999); for $\mathrm{S_2E}$, $\Sigma_2\mathrm E$ only half-exponential bounds (and Kannan's 1982 claimed $\Sigma_2\mathrm E\cap\Pi_2\mathrm E$ bound had a gap).
Verified: yes (https://arxiv.org/abs/2309.12912; https://eccc.weizmann.ac.il/report/2023/144/).

**[Li24] Zeyong Li, "Symmetric exponential time requires near-maximum circuit size: simplified, truly uniform", STOC 2024; arXiv:2310.17762 (v2 2024-04-04), ECCC TR23-156.**
Single-valued $\mathrm{FS_2P}$ algorithm for Avoid working on *every* input length, no advice. Main theorem: $\mathrm{S_2E}\not\subseteq \text{i.o.-}\mathrm{SIZE}[2^n/n]$ (i.e. a.e. near-maximum hardness). Corollaries: $\Sigma_2\mathrm{E}\cap\Pi_2\mathrm{E}\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$; $\mathrm{ZPE}^{\mathrm{NP}}\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$; pseudodeterministic $\mathrm{FZPP}^{\mathrm{NP}}$ constructions (Ramsey graphs, PRGs, etc.) without advice.
Verified: yes (https://arxiv.org/abs/2310.17762).

**[CHLR] Chen–Hirahara–Li–Ren, merged journal version (draft dated 2025-11-15; JACM 2026 per secondary source).**
Thm 1.2: $\Sigma_2\mathrm{E}\cap\Pi_2\mathrm{E}\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$. Thm 1.3: $\mathrm{S_2E}\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$. Cor 1.4: $\mathrm{ZPE}^{\mathrm{NP}}\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$. Thm 1.5 (Avoid): a randomized NP-oracle algorithm that on $C:\{0,1\}^n\to\{0,1\}^{n+1}$ outputs a canonical $y_C\notin\mathrm{Range}(C)$ w.p. $\ge 2/3$, else $\bot$. Cor 1.7: for $\delta_1+2\delta_2<1$, some $L\in\mathrm{S_2E}$ is not $(1/2+2^{-\delta_2 n})$-approximable by size-$2^{\delta_1 n}$ circuits. Cor 1.8: $\mathrm{S_2E}\not\subseteq\text{i.o.-}\mathrm{TIME}[2^{kn}]/2^{n-\alpha(n)}$ for any $k$ and $\alpha=\omega(1)$. All relativize. The paper notes explicitly: an $\mathrm{FP}^{\mathrm{NP}}$ algorithm for Avoid would give near-maximum bounds for $\mathrm{E}^{\mathrm{NP}}$, which faces a relativization barrier; this is why the result stops at single-valued $\mathrm{FS_2P}$ / pseudodeterministic $\mathrm{FZPP}^{\mathrm{NP}}$.
Verified: yes (https://hanlin-ren.github.io/files/pdf/CHLR_S2E_journal.pdf; JACM claim from https://lacker.io/complexity/problems/range-avoidance-fpnp-frontier.html, not independently checked).

**[CL24] Yilei Chen–Jiatu Li, "Hardness of range avoidance and remote point for restricted circuits via cryptography", STOC 2024; ECCC TR23-206.**
Under plausible lattice/coding assumptions (via new witness encryption), Avoid and Remote Point are not solvable by *nondeterministic* polynomial-time search algorithms, even for constant-depth input circuits.
Verified: yes (https://eccc.weizmann.ac.il/report/2023/206/).

**[GLV24] Gajulapalli–Li–Volkovich, "Oblivious classes revisited", ECCC TR24-049 (2024).**
For every $k$, an explicit $L_k\in\mathrm{O_2P}$ with no $n^k$-size circuits (previous smallest such class: $\mathrm{S_2P}$, Cai 2007); hierarchy theorem for $\mathrm{O_2TIME}$.
Verified: yes (https://eccc.weizmann.ac.il/report/2024/049/).

**[CLL25] Chen–Li (Jiatu)–Liang, "Maximum circuit lower bounds for exponential-time Arthur–Merlin", ECCC TR24-182 (Nov 2024).**
Thm 1.1: for every $\varepsilon\in(0,1)$, $(\mathrm{AMEXP}\cap\mathrm{coAMEXP})/2^{n^\varepsilon}\not\subseteq\mathrm{SIZE}[2^n/n]$; Thm 1.2: same against circuits with an $\mathrm{AM}\cap\mathrm{coAM}$ oracle. Via a quasi-poly-time AM protocol with short advice that i.o. outputs a canonical element of any dense coAM property ("conformity/resiliency/hitting").
Verified: yes (https://eccc.weizmann.ac.il/report/2024/182/download).

**[KPI25] Korten–Pitassi–Impagliazzo, "Stronger cell probe lower bounds via local PRGs", FOCS 2025; ECCC TR25-030.**
Links $\mathrm{NC^0}$ cryptography, $\mathrm{NC^0}$-Avoid and static data-structure lower bounds; best known unconditional poly-time (and $\mathrm{P}^{\mathrm{NP}}$) algorithms for $\mathrm{NC^0}$-Avoid in some stretch regimes; barrier: near-optimal space lower bound for an explicit problem ⇒ $\mathrm{EXP}^{\mathrm{NP}}\not\subseteq\mathrm{NC^1}$.
Verified: yes (Columbia CS announcement https://www.cs.columbia.edu/2026/five-research-papers-accepted-to-focs-2025; ECCC listing https://eccc.weizmann.ac.il/keyword/20131/).

**[HLZ26] Huang–Li (Xin)–Zhong, "Range avoidance and remote point: new algorithms and hardness", ITCS 2026; ECCC TR25-049 (rev. 5, Nov 2025).**
For any constant-depth unbounded-fan-in $\mathcal C\supseteq\mathrm{AC^0}$: $\mathcal C$-Avoid with stretch $n^{1+\varepsilon}$ is in $\mathrm{FP}^{\mathrm{NP}}$ iff $\mathrm{E}^{\mathrm{NP}}\not\subseteq \mathcal C\text{-SIZE}[2^{o(n)}]$ (answers a question of Korten). Analogous equivalence for Remote Point vs. inapproximability of $\mathrm{E}^{\mathrm{NP}}$. Subexponential ($2^{n^{1-\varepsilon/(k-1)+o(1)}}$) algorithms for $\mathrm{NC^0_k}$-Avoid at stretch $n^{1+\varepsilon}$.
Verified: yes (https://eccc.weizmann.ac.il/report/2025/049/; LIPIcs.ITCS.2026.79).

**[RWZ26] Ren–Wang–Zhong, "Hardness of range avoidance and proof complexity generators from demi-bits", ITCS 2026; ECCC TR25-191.**
A demi-bits generator $G:\{0,1\}^n\to\{0,1\}^{10n}$ (Rudich 1997) implies Avoid $\notin\mathrm{SearchNP}$ (answers Chen–Li); hardness even for constant-degree $\mathbb F_2$ polynomials under LPN/Goldreich-type demi-bits; $\mathrm{dwPHP(PV)}$ unprovable in $\mathrm{PV}_1$ under demi-bits secure against $\mathrm{AM}/O(1)$.
Verified: yes (https://eccc.weizmann.ac.il/report/2025/191/; LIPIcs.ITCS.2026.111).

**[GLS26] Ghentiyala–Li (Zeyong)–Stephens-Davidowitz, "Range avoidance, Arthur–Merlin, and TFNP", STOC 2026; ECCC TR25-210 (rev. 1, Sept 2026).**
Any (promise) decision problem that reduces to Avoid — even by randomized, adaptive, many-query reductions — lies in $\mathrm{AM}\cap\mathrm{coAM}$; hence Avoid is NP-hard only if PH collapses. Under assumptions, a randomized reduction from Avoid to a TFNP problem succeeding w.p. $1-\varepsilon$ for any $\varepsilon\ge 1/\mathrm{poly}$. Tool: an AM protocol upper-bounding $|\mathrm{Range}(C)|$ (dual to Goldwasser–Sipser).
Verified: yes (https://eccc.weizmann.ac.il/report/2025/210/).

**[RW26] Ren–Williams, "Near-maximum circuit lower bounds for exponential time with Merlin–Arthur queries", ECCC TR26-118 (July 2026).**
Thm 1.1: $\mathrm{E}^{\mathrm{prMA}}/_1\not\subseteq\mathrm{SIZE}[\Omega(2^n/n)]$, with the hard function in smart-$\mathrm{E}^{\mathrm{prMA}}/_1$ (queries respect the promise). Thm 1.2: an i.o. $\mathrm{FP}^{\mathrm{prMA}}/_1$ algorithm for Avoid on size-$n^d$ circuits. Cor 4.6: average-case ($\delta_1+2\delta_2<1$) and advice-class versions. Thm 5.1 (conditional): if $\mathrm{searchSAT}\in\mathrm{FP}^{\mathrm{NP}}_{tt}$ then $(\mathrm{MAE}\cap\mathrm{coMAE})/2^{\varepsilon n}\not\subseteq\mathrm{SIZE}[2^n/(2n)]$. Appendix: relativizing half-exponential bound for $\mathrm{E}^{\mathrm{prMA}}$. Ingredients: iterative win-win (Chen–Lu–Oliveira–Ren–Santhanam, FOCS 2023), Jeřábek–Korten reduction, PCP theorem, analysis of $\mathrm{P}^{\mathrm{NP}}[\#\mathrm{rounds}=r,\ \mathrm{length}=s]$. Lower bounds are stated i.o.
Verified: yes (https://eccc.weizmann.ac.il/report/2026/118/ and PDF).

**[LT26] Zeyong Li–Tell, "Trading time, space, and alternations: general plasticity for algorithms from hardness of range avoidance", ECCC TR26-233 (Oct 2026).** Conditional; see C.

Other 2025–26 ECCC items tagged "range avoidance" (titles verified on the ECCC keyword page, contents not checked): Kuntewar–Sarma TR25-034 (Avoid via Turán-type bounds); Gajulapalli–Ghentiyala–Li–Saraogi TR25-121 (downward self-reducibility in TFPH); Hirsch–Volkovich TR25-220 (Avoid vs MCSP); Li–Ren–Zhong TR26-196 (proof-complexity generators from demi-bits).

### A3. Time–space tradeoffs for SAT

**[For97/00] Fortnow, CCC 1997 / JCSS 2000.** SAT $\notin\mathrm{DTISP}[n^{1+o(1)}, n^{o(1)}]$ (rules out simultaneous near-linear time and $n^{o(1)}$ space; building on Kannan).
**[LV99] Lipton–Viglas, FOCS 1999.** SAT $\notin\mathrm{DTISP}[n^{\sqrt2-\varepsilon}, n^{o(1)}]$.
**[FvM00 / FLvMV05] Fortnow–van Melkebeek (CCC 2000); Fortnow–Lipton–van Melkebeek–Viglas, JACM 52(6), 2005.** Exponent $\phi=(1+\sqrt5)/2\approx1.618$.
**[Wil06] Williams, Computational Complexity 2006.** Exponent $\sqrt3\approx1.732$.
**[Wil08] Williams, "Time–space tradeoffs for counting NP solutions modulo integers", CCC 2007 / Computational Complexity 17(2), 2008.** For every $c<2\cos(\pi/7)\approx1.8019$: SAT $\notin\mathrm{DTISP}[n^c, n^{o(1)}]$. Current record.
**[Wil10b] Williams, "Alternation-trading proofs, linear programming, and lower bounds", STACS 2010; arXiv:1001.0746.** Finding the best alternation-trading proof reduces to an LP; computer search converges to $\approx1.8019$.
**[BW12] Buss–Williams, "Limits on alternation-trading proofs for time–space lower bounds", CCC 2012; Computational Complexity 24(3), 2015; ECCC TR11-031.** For the $n^{o(1)}$-space case, $c=2\cos(\pi/7)$ is exactly optimal for the alternation-trading method (confirming Williams' conjecture); analysis for $0<\varepsilon<1$ space $n^\varepsilon$.
**[MW21] Mudigonda–Williams, ITCS 2021, arXiv:2012.00330.** Same method against stronger verifiers: $n^{2.366}$ for QMA-type, $n^{1.465}$ for MA-type verifiers.
**[Wil25] Williams, "Simulating time with square-root space", STOC 2025; arXiv:2502.17779.** $\mathrm{TIME}[t]\subseteq\mathrm{SPACE}[\sqrt{t\log t}]$ for multitape TMs (via Cook–Mertz tree evaluation); consequently some linear-space problems need time $n^{2-\varepsilon}$ on multitape TMs. Does not itself improve the SAT exponent (it is a new speedup rule outside the [BW12] rule set; no paper yet exploits it for SAT, per the maintained record page).
Verified: [BW12] yes (https://eccc.weizmann.ac.il/report/2011/031); [Wil25] yes (https://www.arxiv.org/abs/2502.17779); the exponent history [For97]–[MW21] verified against van Melkebeek's survey abstract (ECCC TR07-099) and the maintained record page https://lacker.io/complexity/problems/sat-time-space-alternation-trading.html (secondary; original [LV99], [FvM00], [Wil06], [Wil08] pages not fetched).

### A4. Hardness magnification and the locality barrier

**[OS18] Oliveira–Santhanam, "Hardness magnification for natural problems", FOCS 2018; ECCC TR18-139.**
E.g.: if $\mathrm{MCSP}[2^{\sqrt n}]$ is not solvable on average (zero-error) by formulas of linear size, then $\mathrm{NP}\not\subseteq\mathrm{NC^1}$; if $\mathrm{MKtP}$ with a gap has no $N^{1+\delta}$-size circuits then $\mathrm{EXP}\not\subseteq\mathrm{P/poly}$; near-linear $\mathrm{AC^0}$ lower bounds for $\mathrm{VertexCover}$ with $(\log n)^c$ parameter ⇒ NP has no poly-size formulas.
Verified: yes (https://eccc.weizmann.ac.il/report/2018/139/).

**[MMW19] McKay–Murray–Williams, "Weak lower bounds on resource-bounded compression imply strong separations of complexity classes", STOC 2019.**
Thm 1.3: if for some $A\in\mathrm{PH}$ and constructible $s(n)\ge n$, search-$\mathrm{MCSP}^A[s(n)]$ has no $\mathrm{poly}(s)$-space, $\mathrm{poly}(s)$-update-time streaming algorithm, then $\mathrm{P}\ne\mathrm{NP}$. Thm 1.4: $N\cdot\mathrm{poly}(s)$-size, $\mathrm{poly}(s)$-depth circuit lower bounds for search-$\mathrm{MCSP}^A[s]$ ⇒ $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ (and $\mathrm{NC^1}$, $\mathrm{TC^0}$ variants). Conversely, such streaming algorithms *exist* with a $\Sigma_3\mathrm{SAT}^A$ oracle (Thm 1.2) — the source of the locality issue.
Verified: yes (https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf).

**[CJW19] Chen–Jin–Williams, "Hardness magnification for all sparse NP languages", FOCS 2019; ECCC TR19-118.**
If some $2^{n^{o(1)}}$-sparse $L\in\mathrm{NP}$ has no circuits of size $n^{1+\varepsilon}$ (some fixed $\varepsilon>0$), then $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$ for every $k$; same for De Morgan/$B_2$ formulas, branching programs, $\mathrm{AC^0}[6]$, $\mathrm{TC^0}$. Companion: Chen–Jin–Williams, "Sharp threshold results for computational complexity", STOC 2020; ECCC TR20-065.
Verified: yes (https://eccc.weizmann.ac.il/report/2019/118/); STOC 2020 paper: ECCC listing only.

**[CHOPRS20] Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam, "Beyond natural proofs: hardness magnification and locality", ITCS 2020 (doi:10.4230/LIPIcs.ITCS.2020.70); ECCC TR19-168; JACM 2022.**
(i) Some magnification theorems provably avoid natural proofs: slightly superlinear bounds for gap-MCSP imply nonexistence of natural properties (equivalently non-learnability / subexponentially secure PRFs). (ii) **Locality barrier**: in every known magnification frontier (MKtP vs $\mathrm{AC^0}$-XOR, MCSP vs formula-XOR, MCSP vs almost-formulas, MCSP vs GapAND-formulas, $(n-k)$-Clique vs $\mathrm{AC^0}$) the target problem *has* highly efficient circuits augmented with small-fan-in oracle gates; since the known lower-bound techniques for the weak model relativize to such local oracles, they cannot prove the required lower bound.
Verified: yes (https://eccc.weizmann.ac.il/report/2019/168/download).

---

## B. Open conjectures / problems (as stated in the sources)

1. **Avoid $\in\mathrm{FP}^{\mathrm{NP}}$ on all (or infinitely many) input lengths?** Open. Equivalent (Korten; RSW) to near-maximum ($2^n/n$ or $2^{\Omega(n)}$) circuit lower bounds for $\mathrm{E}^{\mathrm{NP}}$. [CHLR] note the $\mathrm{E}^{\mathrm{NP}}$ version faces a relativization barrier. The maintained problem page lists sub-questions: derandomize the existential quantifier of Li's $\mathrm{FS_2P}$ algorithm; derandomize the $\mathrm{FZPP}^{\mathrm{NP}}/_1$ algorithm; deterministic selector in the iterative win-win.
2. **$\Sigma_2\mathrm{EXP}\not\subseteq\mathrm{SIZE}[2^{\varepsilon n}]$?** [CHLR] Open Problem 1.1 (the $\Sigma_2\mathrm E\cap\Pi_2\mathrm E$ version is now a theorem; whether $\Sigma_2\mathrm{EXP}$ alone admits a relativization barrier is asked).
3. **$\mathrm{NEXP}\not\subseteq\mathrm{P/poly}$**, and $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$ for all $k$ — still open; best unconditional frontier for the algorithmic method remains $\mathrm{NQP}\not\subseteq\mathrm{ACC^0\circ THR}$ [MW18] and a.e./average-case ACC$^0$ bounds for $\mathrm{E}^{\mathrm{NP}}$ [CLW20, CR20].
4. **SAT $\notin\mathrm{DTISP}[n^{c}, n^{o(1)}]$ for some $c\ge 2\cos(\pi/7)$** — open; [BW12] shows alternation-trading alone cannot do it.
5. **Is Avoid NP-hard?** [GLS26]: only if PH collapses, so conjecturally no.

## C. Conditional results

- Avoid $\notin\mathrm{FP}$ under subexponential iO [ILW23]; $\notin\mathrm{SearchNP}$ under witness-encryption/lattice assumptions [CL24] or demi-bits generators [RWZ26].
- Deterministic construction of strings with $K^{\mathrm{poly}}$-complexity $n-o(n)$, and efficient Avoid for *uniform* near-minimal-stretch circuit families, assuming $\mathrm{TIME}[T]\not\subseteq\mathrm{TIME}^{\mathrm{NP}}[T^{\varepsilon}]/2^{\varepsilon n}$ (Korten–Santhanam, ECCC TR25-104, July 2025; verified https://eccc.weizmann.ac.il/report/2025/104/).
- $(\mathrm{MAE}\cap\mathrm{coMAE})/2^{\varepsilon n}\not\subseteq\mathrm{SIZE}[2^n/(2n)]$ if $\mathrm{searchSAT}\in\mathrm{FP}^{\mathrm{NP}}_{tt}$ [RW26, Thm 5.1].
- Under average-case hardness of a low-space variant of Avoid (plus mild derandomization), every $t$-time algorithm is simulable in space $t^{\varepsilon}$ (average-case), and in linear time with alternations [LT26]. Some assumption is necessary since the conclusion implies $\mathrm{P}\ne\mathrm{PSPACE}$.
- All magnification statements in A4 are conditional implications.

---

## D. What would be needed for $\mathrm{P}\ne\mathrm{NP}$ (or $\mathrm{P}=\mathrm{NP}$) from this direction

**Routes to $\mathrm{P}\ne\mathrm{NP}$ (each implies $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ or $\mathrm{P}\ne\mathrm{NP}$ directly).**

1. *Algorithmic method, NP level.* By [MW18]: a nondeterministic (or CAPP-type, [CR20]) Circuit-SAT algorithm for general $n^k$-size circuits running in time $2^{n}/n^{\omega(1)}$, for every $k$, yields $\mathrm{NQP}\not\subseteq\mathrm{SIZE}[n^k]$ for all $k$; pushing the easy-witness machinery from NQP to NP (not yet possible) would give $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$ for all $k$, still short of $\mathrm{NP}\not\subseteq\mathrm{P/poly}$. Barrier: for general circuits such algorithms are not known and would themselves be a form of derandomization; and natural-proofs [Razborov–Rudich 1997] blocks the usual way of exhibiting hard functions once the circuit class is strong enough to compute PRFs.
2. *Range avoidance.* Avoid $\in\mathrm{FP}^{\mathrm{NP}}$ gives $\mathrm{E}^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[2^n/n]$ [Kor21], not $\mathrm{P}\ne\mathrm{NP}$. To reach NP one would need Avoid (or a restricted-circuit version) in $\mathrm{FP}$ or $\mathrm{FNP}$-type classes: Avoid $\in\mathrm{FP}$ is conjecturally false (collapses $\mathrm{NP}=\mathrm{coNP}$ under iO [ILW23]), and Avoid $\in\mathrm{FNP}$ is equivalent to breaking all proof-complexity generators [RSW22]. Barriers: relativization for $\mathrm{E}^{\mathrm{NP}}$ [CHLR]; cryptographic hardness [ILW23, CL24, RWZ26]; AM∩coAM upper bound shows Avoid cannot be NP-hard without PH collapse [GLS26], so "Avoid is hard" cannot be derived from $\mathrm{P}\ne\mathrm{NP}$ by reduction either.
3. *Time–space.* Showing SAT $\notin\mathrm{DTISP}[n^c, n^{o(1)}]$ for every $c$ would not give $\mathrm{P}\ne\mathrm{NP}$; even $\mathrm{NTIME}[n]\not\subseteq\mathrm{TIME}[n^c]$ for all $c$ is open and would be a *uniform* separation only. Barrier: [BW12] — alternation-trading proofs cannot beat $2\cos(\pi/7)$; [Wil25]-type speedups may extend the rule set but no gain is proved.
4. *Magnification.* [MMW19, Thm 1.3]: a $\mathrm{poly}(s)$-space, $\mathrm{poly}(s)$-update streaming lower bound for search-$\mathrm{MCSP}^A[s]$ (any $A\in\mathrm{PH}$) implies $\mathrm{P}\ne\mathrm{NP}$; [CJW19]: an $n^{1+\varepsilon}$ circuit lower bound for any $2^{n^{o(1)}}$-sparse NP language implies $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]\ \forall k$. Barrier: locality [CHOPRS20] — these problems have near-linear circuits with small-fan-in oracle gates, and all known weak-model lower-bound techniques survive such gates; plus the relevant MCSP bounds are themselves beyond natural proofs (by design).

**Routes to $\mathrm{P}=\mathrm{NP}$.** Nothing in this literature supports $\mathrm{P}=\mathrm{NP}$; the direction is contrapositive. Note: $\mathrm{P}=\mathrm{NP}$ would place Avoid in $\mathrm{FP}^{\mathrm{NP}}=\mathrm{FP}$, hence (by [ILW23]) refute subexponentially secure iO, and would make $\mathrm{E}=\mathrm{E}^{\mathrm{NP}}$ require $2^n/n$ circuits via Korten's reduction — consistent, since $\mathrm{P}=\mathrm{NP}$ gives $\mathrm{E}=\Sigma_3\mathrm{E}$, which has Kannan's near-maximum-hard functions.

**Known general barriers applying to the whole direction.** Relativization (Baker–Gill–Solovay 1975; CHR/Li/RW proofs relativize, so they cannot alone reach non-relativizing targets such as $\mathrm{E}^{\mathrm{NP}}$ near-maximum bounds); algebrization (Aaronson–Wigderson 2009) for the PCP/ACC-SAT ingredients; natural proofs (Razborov–Rudich 1997) for any approach producing a constructive, large hardness property against $\mathrm{P/poly}$; locality (CHOPRS20) for magnification.
