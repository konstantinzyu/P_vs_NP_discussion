# Audit: `attempts/sat-scheme-exponent-limit.md` (exponent floor $e(K)\ge c/\log K$ for the scheme $\mathcal S$)

Auditor: Claude (checking agent), 2026-11-01. Adversarial audit against `audit/CHECKLIST.md`.

Sources read in full: the attempt file; `audit/reports/eth-manuscript-audit.md`; `eth/paper.pdf` from github.com/anthropics/formal-math at `16a5ce41304fcdaea4e0be7c132e1c361dc26da5` (re-cloned into an empty scratchpad directory, `pdftotext`, md5 identical to the copy used by the manuscript audit; §§3–5 pp. 14–19, Appendix A pp. 26–29, Appendix B pp. 30–33, Appendix H pp. 46–49). The author's `check_pieces.py` was re-run with `python3 -I`; two small independent checks of my own are in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit2/chain.py`. Page numbers below are the PDF's printed page numbers.

Checklist §0 (statement hygiene): the claim is an *upper-bound-side* statement about what a fixed recursive scheme can certify, not a statement about P vs NP; the model (Def. 2–4 of the paper, operations with query access) is fixed throughout; no barrier item of §1 applies. Checklist §4 (dependencies): HWY11, Hrubeš 2024 and Naslund are cited by the attempt as fetched; I did not re-fetch them and treat those three citations as unverified by me.

---

## 1. Does $\mathcal S$ contain the paper's algorithm? (task 1)

Each structural assumption of $\mathcal S$ (§2 of the attempt) against the paper:

| Assumption of $\mathcal S$ | Paper | Verified |
|---|---|---|
| (i) product grid, one node per cell | Prop. 3, p. 18: "Identify the nodes with grid points $(a,j)\in[g]^2$"; Thm A(b), p. 28: "Follow the proof of Proposition 3 ... up to (36)" with $g=g_\ell$ | yes |
| (ii) perfect pairing of diagonal edges into rectangles | p. 18: "Every edge whose endpoints differ in both row and column is a diagonal of exactly one rectangle" | yes |
| (iii) pieces $\sum_i A_i=d[x=v][y=u]$ with row/column factorizations | Def. 5 + Lemma 2 (p. 17), Def. 7 (p. 27), Thm B (p. 30, $I=\{-2h,\dots,2h\}$, $d=h!$) | yes |
| (iv) enumeration of all $\iota:R\to I$, one term at a time | eq. (34) p. 18 and "There are $(t+1)^{|R|}$ functions $\iota$ ... Adding the $Z_\iota$" p. 19; (44) p. 29 has the factor $|I|^{|R|}$ | yes |
| (iv) global row-or-column choice by the smaller total | p. 18: "Rows or columns are chosen once per $\iota$, for the whole grid; nothing is chosen rectangle by rectangle"; (36), (41) | yes |
| (iv) balancing into $K$ groups with group size $\le 2g/K$ | Lemma 1 (G1)–(G2) p. 15 (Chebyshev, $g=3K^8$); Lemma 8(ii) p. 27 (Hoeffding, groups of exactly $g/K$) | yes |
| squaring of $K$ | Prop. 3: $K'=g^2=9K^{16}$; (40) p. 27: $K_{\ell+1}=g_\ell^2$, $g_\ell=2^{3\ell+x_0}K_\ell$, so $K_\ell<\sqrt{K_{\ell+1}}$ | yes |
| worst-case-over-$\iota$ accounting | (43) p. 28: "The number $L$ depends on $\iota$; the bound holds for every $\iota$" | yes |

So the paper's algorithm (Prop. 3, Thm A with Def. 7 pieces, Thm B pieces) is an instance of $\mathcal S$: **NO GAP FOUND** for the containment. The attempt's §3.5 correctly lists what is outside $\mathcal S$. One caveat matters for the rest of this audit: $\mathcal S$ as written in §2 is *broader* than the paper (arbitrary $r\times s$ grids, arbitrary occupancy $n_{\alpha\beta}$, no bound on the bits held by one node), and several proofs below silently use the paper's special case (square grid, occupancy $\equiv1$).

## 2. Lemma 1, rank floor (task 2)

Definitions reconstructed from Def. 1 (p. 14) and Def. 7(b): $A_i$ factors row-wise through $c^{\rm row}_i$ bits iff the matrix with row index $(x,y)$ and column index $(u,v)$ is $f\cdot f'^{\top}$ with inner dimension $2^{c^{\rm row}_i}$ (so rank $\le 2^{c^{\rm row}_i}$ over $\mathbb Q$, as the paper notes after (23)); column-wise with indices $(x,u)$, $(y,v)$. The matrix of $[x=v][y=u]$ in the row arrangement sends $(x,y)\mapsto(u,v)=(y,x)$, a bijection, hence a permutation matrix of rank $2^{2\lambda}$ over every field; in the column arrangement $(x,u)\mapsto(y,v)=(u,x)$, again a permutation (paper, App. H p. 46, same statement). With $d\ne0$ in the field, $2^{2\lambda}=\operatorname{rank}(d\,\mathrm{cr})\le\sum_i\operatorname{rank}A_i\le|I|2^{\max_i c_i^{\rm row}}$. Correct.

Remark (c), border rank: the direction used is rank$(\lim M_\varepsilon)\le\liminf\operatorname{rank}M_\varepsilon$ (the set $\{\operatorname{rank}\le r\}$ is closed), applied with $\lim M_\varepsilon=d\,\mathrm{cr}$ of full rank. This is the correct direction (and trivial: a limit of full rank forces full rank for small $\varepsilon$ by continuity of $\det$). Field remark correct provided $d\neq0$ *in that field* (for $d=2^t$ the argument runs over $\mathbb Q$, which is what the paper's integer factorizations give).

**Lemma 1: NO GAP FOUND IN CHECKS** {permutation structure in both arrangements; subadditivity; semicontinuity direction; eight-square instance $c^{\rm row}_t=2\lambda$ (Lemma 2(b), p. 17); App. B instance $c^{\rm row}_{2h}\approx\log p(4h)\approx2\lambda$ by (46), (56)}.

## 3. Lemma 2 and Theorem 3 (task 3)

**Lemma 2(i),(ii).** Verified line by line. (i): for $\alpha\ge\frac12$ use $i_1$, otherwise $i_2$; gives $\lambda-\frac12\log|I|$. (ii): $\alpha=\frac12$. For the paper's costs I recomputed the minimax *with* the truncation $\min\{2\lambda,\cdot\}$ that Def. 5 imposes (the author's script omits it): still exactly $11t/2$ for $t=10,100$, so $\rho_{\rm eff}=11/12$. For the App. B pieces, symmetry $s\leftrightarrow-s$ makes $\alpha=\frac12$ optimal, $\rho_{\rm eff}=1/\sqrt2$ (not stated in the attempt, but consistent).

**Lemma 2(iii), adversarial term.** The minimax step is correct (von Neumann on simplex $\times[0,1]$, bilinear payoff). Two omissions, both repairable. (a) The rounding loss is $O(\lambda)$ only if the optimal $\pi$ has bounded support; it does (the dual LP has one non-trivial constraint, so an optimal $\pi$ has support $\le2$), but the attempt does not say so; with $|I|$ exponential in $\lambda$ and a full-support $\pi$ the loss would be $O(|I|\lambda)$. (b) Theorem 3 needs the adversarial $\iota$ to have composition $\pi$ *on every row pair and every column pair* ("its costs are uniform over row pairs" is asserted, not constructed). It is achievable exactly for occupancy $\equiv1$: index row pairs and column pairs by $[M]$, $M=\binom g2$, and set $\iota(p,c)=f((p+c)\bmod M)$ with $f$ of composition $\pi$. Should be written in.

**Quantifier order.** No "adversarial instance" is needed: the algorithm enumerates *all* $\iota$ on every input (eq. (34)), so the term $\iota_{\rm adv}$ is processed for every $(K',\lambda)$-clique, and its certified cost $2^{eK^2L(\iota_{\rm adv})}$ is a lower bound on the certified cost of the level. $\iota_{\rm adv}$ depends on the instantiation only through $(I_\lambda,c^{\rm row},c^{\rm col},g)$, which $\mathcal S$ fixes for each $\lambda$. Order of quantifiers is correct for the stated object (the certified exponent); the attempt's risk (ii) correctly notes this is not a bound on the true running time.

**Theorem 3, algebra.** $e'N\ge|R|\log|I|+eK^2L$: the sum of the two exponents is legitimate only under $\mathcal S$'s definition of certified exponent ($|I|^{|R|}\cdot\max_\iota$), which is also the paper's accounting ((43)–(44)). Under the natural refinement $\sum_\iota 2^{eK^2L(\iota)}$ grouped by composition (same algorithm, sharper analysis), the floor becomes $e'\ge\max(\theta,\rho_{\rm eff}e)(1-O(1/K))\ge \tfrac{e}{2(1+e)}(1-O(1/K))$; this still gives $e(K)=\Omega(1/\log K)$ but not the constant $\frac12$. $K^2L\ge\sum_{\gamma\ne\gamma'}Y_{\gamma\gamma'}$: correct ($L\ge\max Y\ge$ average over $K(K-1)$ ordered pairs). Inside-group bits $\le\sum_\gamma|G_\gamma|^2\max c_{a,b}$ with (G1) and uniform costs: correct for occupancy $\equiv1$ (and $\sum_\gamma|G_\gamma|^2\le 2g^2/K$ gives $2U/K$, better than the stated $4U/K$). The error factors: $4\lambda|R|=N(1-1/g)^2$ and $\max c_{a,b}=U/(g(g-1))$, so the honest form is $e'\ge\theta(1-2/g)+\rho_{\rm eff}e(1-2/g)(1-4/K)$; writing $(1-4/K)$ is cosmetic but the statement should say $(1-O(1/K))$. For $K\le4$ the bound is vacuous (factor $\le0$); see §5.

**Theorem 3 for the general $\mathcal S$ of §2 (non-uniform occupancy).** Here the proof fails and the remark "Theorem 3 holds with [the table cost] set to zero" (§3.3) is false. Counterexample within §2's $\mathcal S$: occupancy $n_{\alpha\beta}=a_\alpha b_\beta$ with $a=(M,M,1,\dots,1)$ ($r$ rows), $b=(1,\dots,1)$ ($s$ columns), $M\gg rK$, rows $1,2$ in the same group (allowed by (G1), two nodes). The row-network costs are $c_{\alpha\alpha'}\propto a_\alpha a_{\alpha'}$, so the bits inside that group are $\approx 2M^2/(2M^2+4Mr)\to1$ of $U$, hence $K^2L\le U\cdot O(rK/M)\to0$ and the recursive exponent is negligible: the inequality $K^2L\ge U(1-4/K)$ and the step "$\max c_{a,b}\le U/g^2(1+o(1))$" both fail. (The level is useless only because the group's table costs $2^{\Theta(N)}$, which the paper charges through $P$ in Def. 2(i) and Lemma 1 but $\mathcal S$ does not track.) Likewise Lemma 2(iii)'s "$\ge N\rho_{\rm eff}(1-O(1/g))$" uses $4\lambda|R|\approx N$, false for elongated grids ($4\lambda|R|=N\frac{(r-1)(s-1)}{rs-1}$) and for concentrated occupancy ($|R|=e_2(a)e_2(b)$ can be $o(K'^2)$). I believe the conclusion survives once table cost and straight edges are charged (sketch: with $x=\max_\gamma v_\gamma/K'$ the node fraction of the largest group, $e'\ge\max(x,\,e(\rho_{\rm eff}-x))\ge e\rho_{\rm eff}/(1+e)$), but this is not in the file.

**Lemma 2: NO GAP FOUND IN CHECKS** {(i), (ii), minimax with and without truncation, support-2 remark supplied here}.
**Theorem 3: NO GAP FOUND IN CHECKS** for square grids with occupancy $\equiv1$ and $K\ge5$ {rank floor; minimax; cyclic uniform assignment; $K^2L\ge U-{}$inside; inside $\le 2U/K$}; **INVALID INFERENCE** at "max $c_{a,b}\le U/g^2$" / "$4\lambda|R|=N(1-O(1/g))$" for the general occupancy and grid shape that §2 admits; **COUNTEREXAMPLE** to the remark "holds with the table cost set to zero" (heavy-rows occupancy above).

## 4. Lemma 4 and perfect pairings (task 4)

The paper uses only perfect pairings with occupancy $\equiv1$: Prop. 3 p. 18 (quoted in §1 above) and "apply Lemma 2(a) to every rectangle"; Thm A(b) follows the same construction. So the sketch for imperfect pairings is not needed for the paper, and for the paper Lemma 4 is the triviality $K\le g=\sqrt{K'}$.

The proof of Lemma 4 for general occupancy is correct as far as it goes: perfect pairing forces $n_{\alpha\beta}n_{\alpha'\beta'}=n_{\alpha\beta'}n_{\alpha'\beta}$ (the two edge classes of a rectangle quadruple are matched bijectively), hence rank $\le1$, hence $K'\ge rs$ after deleting empty rows/columns. The inference "$K\le\min(r,s)$" is justified only if $\mathcal S$ requires the merge factor to be $\ge1$ in *both* directions, which §2(iv) ("merge factor $r/K$ resp. $s/K$") can be read as requiring; a padded $(K,L)$-clique with $K>s$ is not excluded by the text. Padding inflates $K^2L$ by $(K/s)^2$ and is self-defeating (I checked the $2\times g$ grid: no gain for any $K$), so the conclusion holds, but the proof should state the assumption. **Lemma 4: NO GAP FOUND IN CHECKS** {bijection argument; rank-1 occupancy; paper uses perfect pairing}; the $K\le\min(r,s)$ step is an UNPROVED DEPENDENCY on a reading of $\mathcal S$(iv).

## 5. Corollary 5 and the headline (task 5)

**The constant and the $(1-o(1))$ are not established.** The attempt unrolls $E(x)\ge\frac12E(x/2)(1-4/K)$ with base $E(x)=\frac12$ for $x<2$, $j=\lceil\log_2(x/2)\rceil$ times. Along this chain the lowest level has $K=2^{x/2^j}=4$ (checked numerically for $x=4,8,64,1024$), where Theorem 3's factor $(1-4/K)$ is $0$, so the unrolled inequality is $E(x)\ge0$: vacuous. Also the base is wrong: brute force gives $e=\frac12(1-1/K)$, i.e. $e(2)=\frac14$, $e(3)=\frac13$ (and $e(3)\le\omega/9<0.27$ by fast matrix multiplication, outside $\mathcal S$ but relevant to "every instantiation"). "$K_{\min}$" in the displayed recurrence is undefined; a level may use $K_1\le4$ groups at *any* depth, where Theorem 3 says nothing.

**What the file's inequalities do give, with one repair.** For $K_1\le4$ the table cost in $\mathcal S$'s own definition of certified exponent is $2^{2gP/K_1}\ge2^{N/2}$, so $e'\ge\frac12$ (no gain). For $K_1\ge5$ the factor is $\frac12(1-4/K_1)$ and $K_1\le\sqrt{K}$. The products $\prod_j(1-4/K_j)$ along a squaring chain converge ($\sum4/K_j$ is doubly-exponentially summable): $0.167$ from $K_0=5$, $0.738$ from $K_0=16$ (computed). Hence $E(\log_2K)\ge c/\log_2K$ with an absolute $c>0$ (about $0.3$ using base $K\le16$), and the number of levels is $\le\log_2\log_2K$ as claimed. So **$e(K)=\Omega(1/\log K)$ within $\mathcal S$ (square grid, occupancy $\equiv1$, table cost charged) stands; $e(K)\ge\frac1{2\log_2K}(1-o(1))$ does not.**

Consequences: "never $2^{m^{1-\varepsilon}}$" (time $\ge2^{\Omega(km/\log m)}$ with $K\le m$) and "no polynomial route" ($e'>0$ whenever $e>0$, by Theorem 3 for $K\ge5$ and by the table cost for $K\le4$) follow from the repaired bound. The paper's $e=\Theta(1/\sqrt{\log K})$ remains a factor $\Theta(\sqrt{\log K})$ above the floor.

**Corollary 5: INVALID INFERENCE** at the unrolling (vacuous factor at $K=4$; wrong base); the qualitative form $\Omega(1/\log K)$ is **NO GAP FOUND** after the repair above, for the paper's setting of $\mathcal S$.

## 6. Section 8 (Hurwitz, tensor ranks) (task 6)

- $\rho=(\log M+2\log N+2)/(4\log N)$ with $M=N^c$ gives $(2+c)/4+1/(2\log N)$: correct. Slip: with $M=N$ the formula gives $5/4$ at $N=2$, not "$1$"; the paper's $4$ of $4$ for $N=2$ (App. H p. 47) uses the column rank $2$ of $R$, not $N^2=4$.
- "The composition family can never go below $3/4$": true for the paper's *simple count* (since $M\ge N$, HWY11 §1.2 as quoted on p. 47). By exact ranks the paper itself says "the count is not tight" (p. 47: $10.81/12$ for $N=8$; the author's script gets $0.897$ at $t=200$); no $3/4$ floor by exact rank is proved anywhere. The sentence should be qualified.
- Hurwitz not binding: App. B pieces have $\rho=1/\sqrt2<3/4$ (Thm B, (56) p. 32) and pass through spaces of dimensions $\approx p(2h+s)$ and $p(2h-s)$, so they are outside the two-guess family. Correct.
- Tensor rank of $T=\sum_{x,y}e_x\otimes e_y\otimes e_y\otimes e_x$: flattening $(12|34)$ is the permutation matrix above, rank $N^2$, so rank and border rank $\ge N^2$ (flattening rank is lower semicontinuous); the displayed sum has $N^2$ terms, so both equal $N^2$. Partition rank $1$ via $\delta(x,v)\delta(y,u)$ for $\{1,4\}|\{2,3\}$. Correct.
- HWY11 Thm 1.1/1.2/Fact 1.3, Hrubeš Thm 1/Thm 12/§5.2, Naslund Problem 12: not re-fetched by me (UNVERIFIED here; the attempt marks them fetched).

**Section 8: NO GAP FOUND IN CHECKS** {formula for $\rho$; App. B outside the composition family; tensor/border/partition rank}; two precision slips noted.

## 7. The Python checks (task 7)

`check_pieces.py` re-run (`python3 -I`): identity (28)/(31) holds at all $4096$ settings; the single-bit identity at all $16$; for $t=1$: $\sum_iA_i=2\,\mathrm{cr}$, ranks $(8,64)$ and $(64,8)$ match the eigenvalue formula; subadditivity floor $64/2\le64$; minimax $=55=11t/2$ for $t=10$ (untruncated costs; I confirmed with truncation); exact-rank $\rho=0.8814,0.8973$ for $t=20,200$; rank-1 occupancy sum $\ge rs$ on $2000$ random cases. The docstring promises $t=1,2$ but the loop runs only $t=1$.

Not verified by the script: Lemma 1 beyond $t=1$ (it is a proof, not a computation, so this is fine); anything about App. B pieces; Lemma 2(iii)'s uniform adversarial assignment; Theorem 3's grouping inequality; Corollary 5's chain (my check shows the chain as written bottoms out at $K=4$ with factor $0$); anything about non-square grids or non-uniform occupancy.

## 8. Verdicts

- Scheme containment (paper $\subset\mathcal S$): **NO GAP FOUND IN CHECKS** {Prop. 3 p. 18–19; Lemma 1 p. 15–16; Def. 7, Lemma 8, Thm A (40)–(44) pp. 27–29; Thm B p. 32}. Conversely $\mathcal S$ is broader than the paper; the proofs cover only the paper's sub-case (square grid, occupancy $\equiv1$).
- Lemma 1: **NO GAP FOUND IN CHECKS** {rank, both arrangements, field, border rank}.
- Lemma 2: **NO GAP FOUND IN CHECKS** {(i), (ii), minimax, truncated costs}; two omitted details (support-2 optimum; cyclic uniform assignment) supplied above.
- Theorem 3: **NO GAP FOUND IN CHECKS** for square grid, occupancy $\equiv1$, $K\ge5$; **INVALID INFERENCE** at the inside-group step for the general occupancy of §2; **COUNTEREXAMPLE** to "holds with the table cost set to zero" (heavy-rows occupancy). Constant $\frac12$ depends on worst-case-over-$\iota$ accounting (per-composition accounting gives $e/(2(1+e))$).
- Lemma 4: **NO GAP FOUND IN CHECKS** {bijection, rank 1, $K'\ge rs$}; "$K\le\min(r,s)$" is an UNPROVED DEPENDENCY on reading $\mathcal S$(iv) as forbidding padding; moot for the paper, which uses only perfect pairings with one node per cell.
- Corollary 5: **INVALID INFERENCE** at the unrolling (factor $(1-4/4)=0$ at the bottom of the chain; base $e(2)=\frac14$, not $\frac12$). Repaired form $e(K)\ge c/\log_2K$, $c\approx0.3$: NO GAP FOUND in the paper's setting. "Never $2^{m^{1-\varepsilon}}$" and "no polynomial route": hold under the repaired bound.
- Section 8: **NO GAP FOUND IN CHECKS**; slips: "$1$ for $N=2$"; "$3/4$ floor" is for the simple count only.

**Overall verdict on the headline.** The qualitative claim, "within $\mathcal S$ (as the paper instantiates it) no choice of pieces or balancing can certify $e(K)=o(1/\log K)$, hence neither $2^{m^{1-\varepsilon}}$ nor polynomial time", **survives**, with the proof repaired at Corollary 5 (handle $K_1\le4$ by the table cost; correct base) and restricted to square grids with occupancy $\equiv1$ and $K\le\min(r,s)$. The quantitative headline $e(K)\ge\frac1{2\log_2K}(1-o(1))$ is **not proved** (vacuous as unrolled; constant depends on the accounting and on the base), and the claim that Theorem 3 covers every occupancy admitted by §2 with the table cost ignored is **false**.

**Remaining risk.** (i) Extension of Theorem 3 to non-uniform occupancy with table cost charged: sketched here, not proved. (ii) The three external citations in §4 of the attempt were not re-verified. (iii) Everything outside $\mathcal S$ (§3.5 of the attempt) remains unexamined, as the attempt says.

**Recommended status line:** `Status: open — audit 1 (2026-11-01): Lemmas 1, 2, 4 and Thm 3 survived for the paper's setting (square grid, occupancy 1, K≥5); Cor. 5 as stated refuted (vacuous unrolling at K=4, wrong base), Ω(1/log K) form repairable; general-occupancy claims unproved.`
