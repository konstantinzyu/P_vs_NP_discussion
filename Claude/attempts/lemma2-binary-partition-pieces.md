Status: open

# Lemma 2 (NEXT-LEMMAS): binary-partition pieces and $\rho_{\rm eff}\to\tfrac12$ — tested, refuted as stated

**Lemma (as posed, all quantifiers).** Let $\mathcal B=\mathbb Q[t_1,t_2,t_4,\dots]\subset V=\mathbb Q[t_1,t_2,t_3,\dots]$, $\deg t_j=j$, $\mathcal B_E$ its weight-$E$ part, $p_B(E)=\dim\mathcal B_E$. For every integer $\lambda\ge1$ let $h=h(\lambda)$ be least with $p_B(h)\ge2^\lambda$, let $\mu(x)$ be the $x$-th binary partition of $h$ ($x\in\{0,1\}^\lambda$, lexicographic order), and let $A_s:(\{0,1\}^\lambda)^4\to\mathbb Q$, $s\in I=\{-2h,\dots,2h\}$, be the functions obtained from Appendix B of `eth/paper.pdf` (github.com/anthropics/formal-math @ `16a5ce4`), eqs (47), (48), (53), with $\mathcal B$ in place of $V$. Then for every $\lambda$: (i) there is $d_h\ne0$ with $\sum_{s\in I}A_s(x,y,u,v)=d_h[x=v][y=u]$ for all $x,y,u,v$; (ii) every $A_s$ factors row-wise through $\lceil\log_2\sum_{i=0}^{2h}p_B(s+i)\rceil$ bits and column-wise through $\lceil\log_2\sum_{i=0}^{2h}p_B(2h-s-i)\rceil$ bits. Consequently $\rho_{\rm eff}=\tfrac12+O(1/\log h)$ and $\theta=\log_2|I|/(4\lambda)=O(\lambda^{-1/2})$.

Barrier declaration: restricted-model algorithmic statement about one piece family inside the grid scheme $\mathcal S$ of `sat-scheme-exponent-limit.md` (SSEL). Even if true it attains only the scheme's $c/\log K$ floor (SSEL Theorem 3, paper's grid setting), i.e. time $2^{\Theta(km/\log m)}$-type; not $2^{m^{1-\varepsilon}}$, not polynomial time. No bearing on P vs NP itself.

**Result.** (i) is false for every reading of "in place of $V$" that I could formulate, at $\lambda=1,2,3,4$ (all $2^{4\lambda}$ settings, exact arithmetic; $65536$ at $\lambda=4$). For $\lambda=2,3,4$ ($h=4,8,12$) no coefficients $\alpha_s$ repair it: the linear system $\sum_s\alpha_sA_s=c\,[x=v][y=u]$ has full column rank, so only $\alpha=0,c=0$. The ingredient that fails is locality (Lemma 9(a),(b),(c) of the paper), already for $a=b=t_1$, and this failure is proved for every pole order (Proposition 2). (ii) is true only for one of the two orders at a time, which is useless without (i).

Sources. Paper Appendix B (text lines 1721–2015 of `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/eth-dl/paper.txt`) and Appendix H (2837–3015), read in full. Verified: yes (read). $p_B$: OEIS A018819, terms $1,1,2,2,4,4,6,6,10,10,14,14,20,20,26,26,36,\dots$ and recurrence $a(2m+1)=a(2m)$, $a(2m)=a(2m-1)+a(m)$. Verified: yes (oeis.org/A018819; agrees with direct enumeration for $n<30$). Asymptotics $\log b_m(n)\sim(\log n)^2/(2\log m)$, K. Mahler, J. London Math. Soc. 15 (1940) 115–123; N. G. de Bruijn, Proc. Kon. Ned. Akad. Wet. 51 (1948) 659–669. Verified: only as quoted in Kala–Zindulka, arXiv:2305.16688, introduction (original papers not opened). For $m=2$ this is $\log_2p_B(E)\sim\tfrac12\log_2^2E$.

All numbers below come from the scripts in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/lemma2/` (run with `python3 -I`, integers and `Fraction` only); the output file is named at each number.

---

## 1. The Appendix B construction and what its proof uses

Ring: $V=\mathbb Q[t_1,t_2,\dots]$, basis $t^\mu$, $V_E$ of dimension $p(E)$. Operators $\nabla_{-k}=t_k\cdot$, $\nabla_k=k\,\partial/\partial t_k$ ($k\ge1$). For a monomial $a=t^\mu$ and $r\in\mathbb Z$, (47):
$$a[r]=\sum_{\sum_ik_i=-r}\ \prod_i\binom{-k_i-1}{\mu_i-1}\cdot\prod_{k_i<0}\nabla_{k_i}\cdot\prod_{k_i>0}\nabla_{k_i},$$
one nonzero integer $k_i$ per part, differentiations first.
For $b\in V_h$ and $a=\sum_{h'\le h}\bar a_{h'}$, $a^{\langle i\rangle}=\sum_{h'}\binom{h'+h}{i}\bar a_{h'}$, (48):
$$Q_s(a,b)=\sum_{i=0}^{2h}(-1)^i\,a^{\langle i\rangle}[s-h+i]\;b[h-s-i].$$
Lemma 9: on $V_E$, (a) $Q_s$ is unchanged when the two factors are exchanged in all products; (b) $Q_s=0$ for $|s|>E+h$; (c) $\sum_{|s|\le E+h}Q_s(a,b)=(a[-h]b)\,\mathrm{Id}$.
Lemma 10: $a_\mu=\prod_i(-1)^{\mu_i-1}y_{\mu_i}$, $y_n=\sum_{j=1}^n\binom njt_j$, $b_\mu=(h!/z_\mu)t^\mu$ satisfy $a_\mu[-h]b_\nu=h![\mu=\nu]$.
Pieces (53): $A_s(x,y,u,v)=[t^{\mu(u)}]\,Q_s(a_{\mu(x)},b_{\mu(v)})\,t^{\mu(y)}$, $s\in I=[-2h,2h]$; $\sum_sA_s=h![x=v][y=u]$ by 9(b),(c) with $E=h$ and Lemma 10.
Factorizations (54), (55): insert a monomial basis of the intermediate space, $V_{2h-s-i}$ in the order of (48) (column-wise) and $V_{s+i}$ in the exchanged order (row-wise, needs 9(a)).

Properties used, in the order of the proof.

- (P1) Grading: $a[r]V_E\subseteq V_{E+r}$, $V_E=0$ for $E<0$, $V_0=\mathbb Q$, $\dim V_E<\infty$ (O1; finiteness of all sums; (b)).
- (P2) Heisenberg relations $[\nabla_k,\nabla_{-l}]=k[k=l]$ (used as "$e^{A^-}$ is the ring homomorphism $t_k\mapsto t_k+kA_k$").
- (P3) Completeness of the modes: the contraction (50) is a sum over **all** $k\ge1$, and $\sum_{k\ge1}k\,\omega_1^{-k-1}\omega_2^{k-1}=\varepsilon_+^2=(\omega_1-\omega_2)^{-2}$ expanded in $L_+$; the same rational function expanded in $L_-$ gives the other order. Hence $\kappa,\kappa'$ are the two expansions of one element of $\mathbb Q[\omega_1^{\pm1},\omega_2^{\pm1},(\omega_1-\omega_2)^{-1}]$ (eqs (49)–(51)).
- (P4) Finite pole order: $(\omega_1-\omega_2)^H$, $H=h'+h$, clears the pole, so $F\in L$ is one Laurent polynomial (this is (a), and its finite support is (b)).
- (P5) Vacuum: $1[r]=[r=0]\mathrm{Id}$, $b[h]1=b$ (the constant in (c)).
- (P6) Duality (Lemma 10): Vandermonde $\vartheta_n(k)=\binom{n-k-1}{n-1}$, which needs all $t_j$, $j\le n$, in $y_n$; and $\prod_i\nabla_{\mu_i}t^\nu=z_\mu[\mu=\nu]$.
- (P7) Counting: intermediate dimension $p(\cdot)$, monotone; (46) for (56).
- (P8) Definition 7(c): integrality (O1), sizes, $2^{O(\lambda)}$ operations.

Implementation check in $V$ (`validate_V.out`): Lemma 10 at $h=3,4,5$; Lemma 9(b),(c) at $h\le3$, $E\le3$; the identity of Theorem B at all $256$ settings for $\lambda=2$ ($h=4$) and all $4096$ for $\lambda=3$ ($h=6$): no failure.

## 2. The construction over $\mathcal B$: property by property

**What "in $\mathcal B$" means.** Let $\pi:V\to\mathcal B$ be the projection killing every monomial containing a $t_j$, $j$ not a power of $2$. For $f\in\mathcal B$, a term of (47) with a positive non-binary $k_i$ kills $f$, and a term with a negative non-binary $k_i$ leaves $\mathcal B$ for good (multiplications are applied last). So $\pi\,a[r]|_{\mathcal B}$ is (47) with all $k_i\in\pm\{1,2,4,\dots\}$. This is the only way to make the intermediate spaces $\mathcal B_E$, and it is what the scripts implement (`fock.py`, `Fock(pow2)`). The other reading, the paper's own operators with only the names restricted to binary partitions, is a restriction of Theorem B's identity and is true, but its intermediate spaces are $V_{s+i}$, of dimension $p$, with fewer names; it is strictly worse than the paper.

Three choices of the left factor were run: (A) Lemma 10 with $y_n$ truncated to binary $j$; (B) Lemma 10 verbatim ($a_\mu\in V$) with binary modes; (C) the dual basis of $\mathcal B_h$ for the pairing $(\kappa,\nu)\mapsto t^\kappa[-h]t^\nu$.

| property | in $\mathcal B$ | evidence |
|---|---|---|
| P1 grading | holds | by definition |
| P2 Heisenberg, binary $k$ | holds | by definition |
| P5 vacuum | holds | $l_i\ge\nu_i$, $\sum l_i=h$ force $l_i=\nu_i$, binary |
| P6 duality | holds for (B), (C); fails for (A) | Lemma 1 below; (A): 1 of 16 pairs wrong at $h=4$, 5 of 64 at $h=8$ (`variants_small.out`, `variants_h8.out`) |
| P3 completeness | **fails** | Proposition 2 |
| P4, Lemma 9(a),(b),(c) | **fail**, smallest case $h=1$ | §3 |
| (i) | **fails** at $\lambda=1,2,3,4$ | §3, §4 |
| P7 counting with $p_B$ | holds for each order separately | (O1) only |
| P8 | not reached | |

**Lemma 1 (duality survives).** For binary partitions $\mu,\nu$ of $h$ and binary modes, $a_\mu[-h]b_\nu=h![\mu=\nu]$ with the paper's $a_\mu$.
Proof. By (O3) only terms with all $k_i\ge1$ contribute, and $\prod_i\nabla_{k_i}b$ vanishes on $b\in\mathcal B_h$ unless every $k_i$ is binary. So (52) holds unchanged, and the rest of the proof of Lemma 10 applies. $\square$
Computed: the Gram matrix of the pairing on $\mathcal B_h$ equals the restriction of that of $V_h$ and has nonzero determinant for $h=4,8,12,16$ (`binary_B.out`; $h=4$: $\det=6773760$).

**Proposition 2 (locality fails at every order).** With binary modes, $t_1[r]=\nabla_{-r}$ if $|r|$ is a power of $2$ and $0$ otherwise. For every finitely supported $(c_i)_{i\in\mathbb Z}\ne0$ there is $s$ with
$$\sum_ic_i\big(t_1[s+i]\,t_1[-s-i]-t_1[-s-i]\,t_1[s+i]\big)\ne0 .$$
Proof. $[\nabla_{-n},\nabla_n]=-g(n)\,\mathrm{Id}$ with $g(n)=n\,[\,|n|\in\{1,2,4,\dots\}]$. Let $i_0$ be the largest index with $c_{i_0}\ne0$ and $w$ the width of the support. Choose $2^j>2w$ and $s=2^j-i_0$. Then $s+i\in(2^{j-1},2^j)$ for the other indices of the support, so the sum is $-c_{i_0}2^j\,\mathrm{Id}\ne0$. $\square$
In $V$ the same sum is $-\sum_ic_i(s+i)$, which vanishes for all $s$ when $c_i=(-1)^i\binom2i$; this is Lemma 9(a) for $a=b=t_1$. The reason is P3: $\sum_jk\,\omega_1^{-k-1}\omega_2^{k-1}$ over $k=2^j$ is lacunary and is not the expansion of a rational function with poles on $\omega_1=\omega_2$ only, so no $(\omega_1-\omega_2)^H$ clears it.

## 3. Smallest failures (exact)

All with binary modes.

- **Lemma 9(b), $h=1$, $E=0$, $a=b=t_1$.** $Q_s(t_1,t_1)\,1=\sum_{i=0}^2(-1)^i\binom2i\,g(1-s-i)$. At $s=-2$ this is $g(3)-2g(2)+g(1)=-3$, while $|s|>E+h=1$. For $s=-9,\dots,2$ the values are $8,-16,8,0,4,-8,6,-3,0,1,0,0$ (in $V$: $0,\dots,0,1,0,0$) (`binary_B.out`). The support is unbounded: the value is $2^j$ at $s=1-2^j$ and at $s=-1-2^j$ and $-2^{j+1}$ at $s=-2^j$ for $j\ge3$, directly from the formula.
- **Lemma 9(c)** first fails at $h=1$, $E=1$; (b) and (c) fail in every tested case $h\le4$, $E\le4$ except (c) at $h=1,E=0$ (`binary_B.out`).
- **Lemma 9(a) on $\mathcal B_h$.** The two orders differ in 32 of 144 entries at $h=2$, about 1370 of 4352 at $h=4$, about 59000 of 135168 at $h=8$ (`variants_*.out`); at $h=12$, 19580 of the 19600 operator triples $(\kappa,\nu,s)$ differ (`pieces_B_h12.out`). For $s<-2h$ the pieces in the order of (48) are nonzero (all 16 values $s\in[-32,-17]$ at $h=8$) and those in the exchanged order vanish (`pieces_B_h8_s32.out`); so in the order of (48) the index set is not even finite.
- **(i), $\lambda=1$, $h=2$** (names $t_1^2,t_2$; `lam1.py`). Over the 16 settings $\sum_{s=-4}^4A_s=(-144,0,0,0,0,0,136,0,0,156,0,0,0,0,0,156)$; the paper's operators on the same space give $(2,0,0,0,0,0,2,0,0,2,0,0,0,0,0,2)=2[x=v][y=u]$.

## 4. Can coefficients repair it? Linear system in exact rationals

Unknowns $\alpha_s$ ($s\in I$) and $c$; equations $\sum_s\alpha_sA_s(x,y,u,v)=c\,[x=v][y=u]$ at all $2^{4\lambda}$ settings. "Both" takes the pieces of the two orders as $2|I|$ separate unknowns.

| $\lambda$ | $h$ | variant | failures of (i) with $\alpha\equiv1$ | unknowns | rank | solutions with $c\ne0$ | both orders: unknowns / rank / $c\ne0$ |
|---|---|---|---|---|---|---|---|
| 1 | 2 | A, B | 4 of 16 | 10 | 8 | yes (nullity 2) | 19 / 8 / yes |
| 1 | 2 | C | 4 of 16 | 10 | 7 | yes (nullity 3) | 19 / 7 / yes |
| 2 | 4 | A, B, C | 82 of 256 | 18 | 18 | **none** | 35 / 35 / **none** |
| 3 | 8 | A, B | 1790 of 4096 | 34 | 34 | **none** | 67 / 67 / **none** |
| 3 | 8 | C | 1775 of 4096 | 34 | 34 | **none** | 67 / 67 / **none** |
| 4 | 12 | C | 28280 of 65536 | 50 | 50 | **none** | 99 / 99 / **none** |

(`variants_small.out`, `variants_h8.out`, `pieces_B_h12.out`; same counts in both orders. The $\lambda=4$ row took 1263 s and was run for variant C only; there $\sum_sA_s(0,0,0,0)=-5130415889065199243427840000$ against $12!=479001600$.) At $\lambda=3$ the window $s\in[-4h,2h]$ was also tried (variant C): rank 50 of 50 in the order of (48); in the exchanged order the kernel is spanned by the 16 identically zero pieces and has $c=0$ (`pieces_B_h8_s32.out`). Two stronger tests (`pieces_B_h8.out`, `pieces_B_h12.out`): no $\alpha\ne0$ makes $\sum_s\alpha_sQ_s(t^\kappa,t^\nu)$ scalar on the named block for all $\kappa\in\mathcal B_h$ and named $\nu$, nor on all of $\mathcal B_h$ (rank 33 of 33 at $h=8$, 49 of 49 at $h=12$, both tests).

The $\lambda=1$ solution is $\alpha=(\tfrac{189}{3224},\tfrac{35}{372},-\tfrac1{468},-\tfrac{2225}{9672},-\tfrac{1901}{3224},-\tfrac{4813}{6448},-\tfrac{13549}{19344},-\tfrac{14}{31},0)$, $c=1$, plus multiples of a kernel vector. It is a dimension accident (9 pieces, 16 settings of which the pieces are supported on 8) and carries no information: at $\lambda=1$ every function factors through $2=2\lambda$ bits.

## 5. Counterfactual costs (what (ii) would have given)

If pieces with the bit counts of (ii) existed, then with $\lambda=\lfloor\log_2p_B(h)\rfloor$ and $\rho(h)=\max_s(c^{\rm row}_s+c^{\rm col}_s)/(4\lambda)$ (`rho_counts.out`, `rho_asym.out`):

| $h$ | $p_B(h)$ | $\lambda$ | $\max_s(c^{\rm row}_s+c^{\rm col}_s)$ | $\rho(h)$ | $\rho_{\rm eff}$ (minimax, costs capped at $2\lambda$) | $\theta$ |
|---|---|---|---|---|---|---|
| 8 | 10 | 3 | 17 | 17/12 | 1 | 0.420 |
| 12 | 20 | 4 | 20 | 5/4 | 1 | 0.351 |
| 16 | 36 | 5 | 23 | 23/20 | 1 | 0.301 |
| 24 | 94 | 6 | 28 | 7/6 | 1 | 0.275 |
| 32 | 202 | 7 | 31 | 31/28 | 1 | 0.250 |

So at the five requested sizes even the counterfactual gives no gain ($\rho_{\rm eff}=1$). Larger $h$: $\rho=1.000$ at $h=64$, $0.911$ at $128$, $0.842$ at $256$ ($\lambda=19$), $0.758$ at $1024$, $0.712$ at $4096$ ($\lambda=46$), $0.704$ at $8192$ ($\lambda=54$), $0.648$ at $2^{17}$ ($\lambda=98$). The counterfactual would first beat the paper's $1/\sqrt2$ near $\lambda\approx50$. Asymptotically, with $\phi=\log_2p_B\sim\tfrac12\log_2^2E$, CSB Prop. 3.2 gives $\rho\to\phi(2h)/(2\phi(h))=\tfrac12(1+1/\log_2h)^2(1+o(1))$, so $\rho-\tfrac12\approx1/\log_2h\approx(2\lambda)^{-1/2}$; computed ratios $\phi(2h)/(2\phi(h))$: $0.778,0.741,0.708,0.680,0.658,0.646$ at $h=8,16,32,64,128,200$.

## 6. Theorem A recurrence (conditional on the refuted (i); recorded only to close the question)

Definition 7(b) asks $c^{\rm row}+c^{\rm col}\le4\rho\lambda+c\log2\lambda$ with $\rho$ fixed. The counterfactual excess over $2\lambda$ is $4\lambda(\rho(h)-\tfrac12)=\Theta(\sqrt\lambda)$, so Definition 7 could hold only with parameters $(\tfrac12+\varepsilon,c_\varepsilon)$ for each $\varepsilon>0$, never with $\rho=\tfrac12$. Definition 7(c) asks $|I|\le(2\lambda)^c$, and $|I|=4h+1=2^{\Theta(\sqrt\lambda)}$ violates it for every $c$. So Theorem A could not be applied as stated; only the broader scheme $\mathcal S$ with an explicit enumeration term would apply. There SSEL Theorem 3 reads $e'\ge\theta+\rho_{\rm eff}e(1-4/K)$ with $\theta\approx\log_2(4h)/(4\lambda)\approx0.35/\sqrt\lambda$. A level would gain only if $\theta\ll e$, i.e. $\lambda\gg\log^2K$ at that level, and then $e_{\ell+1}=(\tfrac12+O(\lambda_\ell^{-1/2})+3\zeta_\ell)e_\ell+O(1/K_\ell)+\theta_\ell$ would give $e(K)=\Theta(1/\log K)$, the audited floor $e'\ge\theta+(\tfrac12-\theta)e(1-4/K)$ up to a constant. This paragraph is an unverified sketch of a consequence of a false hypothesis; nothing is claimed from it.

## 7. Verdict

- (i) for the binary-mode construction on $\mathcal B$, variants A, B, C, both orders: **COUNTEREXAMPLE**, smallest at $\lambda=1$, $h=2$; the failing ingredient is Lemma 9 (locality, P3/P4), smallest instance $Q_{-2}(t_1,t_1)1=-3$ at $h=1$, $E=0$.
- Failure of the exchange identity for $t_1$ at every finite order (Proposition 2): **PROVED** (three-line argument; the displayed values are computed).
- Non-repairability by scalars $\alpha_s$ at $\lambda=2,3,4$, including both orders mixed and the wider window at $\lambda=3$: **PROVED with computation** (exact rank).
- Duality on $\mathcal B_h$ (Lemma 1): **PROVED**; nondegeneracy checked for $h\le16$.
- (ii) with $p_B$ counts: holds for each order separately by (O1), but the two orders are different functions, so it is not a statement about one piece: **COUNTEREXAMPLE** to (ii) as posed (needs 9(a)).
- "$\rho_{\rm eff}\to\tfrac12$ is attainable in $\mathcal S$ with $2^{o(\lambda)}$ pieces": **UNPROVED DEPENDENCY**, unchanged; this note removes one candidate and proves no impossibility.

Remaining risk. (1) "Run Appendix B in $\mathcal B$" was read as compression of the paper's operators to $\mathcal B$ (shown in §2 to be the binary-mode definition) with three choices of $a$; a construction on $\mathcal B$ that is not of the form (47)–(48) is not excluded. (2) Non-repairability is computed only for $\lambda\le4$ (variant C only at $\lambda=4$) and only for scalar recombination of the given $A_s$; for general $\lambda$ it is not proved. (3) Proposition 2 concerns $a=b=t_1$; it shows that no locality argument can exist, not that every identity fails. (4) The scripts were validated against the paper only in $V$ at $\lambda\le3$. (5) Mahler/de Bruijn are cited through a secondary source.

Consequence. The Fock-space construction of Appendix B does not survive dropping generators, because its exchange identity uses all Heisenberg modes at once; the question whether some graded structure with $\log\dim V_E=o(\sqrt E)$ and a two-order identity exists stays exactly as open as before, and nothing here changes the scheme's $c/\log K$ floor or says anything about P vs NP.
