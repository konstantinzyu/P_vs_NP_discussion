Status: open — unaudited (2026-11-25). ML is neither proved nor refuted. Proved here: the colleague's homogeneity test for P1 (Task 0, by reading and by symbolic expansion); Route A fails at an identified step and, completed in the only way found, returns the truth-table bound (Task 1); no entrywise nonnegative piece family is admissible (Task 2); orthant Positivstellensatz certificates collapse to the monomial expansion, and uniform modular invariants are refuted by explicit instances (Task 3). Not proved: any EF proof of ML at a level with $e_\ell<2/9$.

# B2-ML. The missing lemma of feasible soundness

**Statement (ML).**
Let $\mathcal A'$ be Algorithm 1 of `eth/paper.pdf` (anthropics/formal-math@16a5ce4) with exact arithmetic in $\mathbb Z[\tfrac12]$, and let $t_\ell(\lambda,B)$ be the operation count of `Clique`$_\ell$ on a $(K_\ell,\lambda)$-clique with $B$-bit tables.
ML: there is an absolute constant $c$ such that for all integers $\ell\ge0$, $\lambda\ge1$, $B\ge1$ the propositional formula

$$\Bigl[\bigwedge_{w\in[K_\ell]}\ \bigwedge_{z\in(\{0,1\}^\lambda)^{K_\ell-1}}0\le W_w(z)<2^B\Bigr]\ \longrightarrow\ \mathrm{Clique}_\ell(\lambda,W)\ge0$$

in the bits of the explicit tables $W_w$ has an Extended Frege proof of size at most $t_\ell(\lambda,B)^c$.

**Used form (ML\*, witness soundness).**
There is $c$ such that for all $\ell,\lambda$ and all 0/1 tables $W$ and all tuples $z=(z_w)_w$, EF proves in size $t_\ell^c$

$$\Bigl[\bigwedge_{w\ne w'}z_w(w')=z_{w'}(w)\ \wedge\ \bigwedge_wW_w(z_w)=1\Bigr]\ \longrightarrow\ \mathrm{Clique}_\ell(\lambda,W)\ne0 .$$

By P1–P3 of `b2-feasible-soundness.md` this is the statement $\sum_{j\le g}\mathrm{out}(G_j(a))\ne-1$, because $\mathrm{out}(W)=1+\sum_j\mathrm{out}(G_j)$.
ML implies ML\*, and ML\* suffices for PL$_\delta$.

**Barrier declaration:** this is an upper-bound question for EF proof size and cannot settle P vs NP in either direction.
A proof of ML gives $2^{o(m)}$-size EF refutations, which is evidence against EF lower bounds and says nothing about P versus NP.
A refutation of ML (no constant $c$) would be a superpolynomial EF lower bound for an explicit family of tautologies of size $\mathrm{poly}(t)$, which is a long-standing open problem and still would not give NP $\ne$ coNP.
Hence only a positive resolution, or a conditional negative one, is within reach of known methods.
Relativization, natural proofs and algebrization are not relevant, since no circuit lower bound is claimed.

## 0. Verdict lines

- Task 0. PROVED (reading of Lemma 1, Prop. 3, Algorithm 1; confirmed by exact symbolic expansion on four toy instances): the composed circuit is multihomogeneous of multidegree $(1,\dots,1)$ in the original node tables, and every product gate multiplies subexpressions with disjoint table supports.
- Task 1 (Route A). UNPROVED DEPENDENCY at the refactoring lemma RI (§2), and PROVED: even granting RI at every level, Route A yields proofs of size $2^{(1/2-o(1))K_\ell^2\lambda}$, and any chain of nonnegative instances that are monotone in $W$ yields size at least $2^{(2/9)K_\ell^2\lambda}$.
- Task 2 (Route B). PROVED: no family of entrywise nonnegative pieces satisfies Definition 7 with $\rho<1$, and in the cost accounting of Lemma 1 a nonnegative family never beats the unexpanded network. Exhaustive check for $\lambda=1,2$.
- Task 3 (Route C). PROVED: cone-calculus certificates are monotone circuits, and orthant Positivstellensatz certificates with monomial multipliers are the monomial expansion ($2^{\binom K2\lambda}$ terms). COUNTEREXAMPLE with data: for every modulus $M\le16$ there is a satisfiable 3-CNF whose sibling sum is $\equiv-1\pmod M$. Not excluded: subtraction-free certificates with division, sums of squares modulo $W^2=W$, and proofs of ML\* that never state $p\ge0$.

## 1. Task 0: the homogeneity test for P1

The colleague's test (message 08) asks for degree $\le1$ and homogeneity of degree one in each original table block, on the composed circuit, with one circuit for both restricted instances.

**Reading.**
Line 14 (level 0) returns $\sum\prod_{w\in[K_0]}W_w$, one entry per node.
Formula (26) defines $\widetilde W_\gamma(\Theta)$ as a sum of products $\prod_{a\in G_\gamma}W_a(z_a)$ times integers ($\Psi_{a,b}$, $f_{a,b}$, the appended-bit indicator) that do not depend on any table.
So a derived group table multiplies entries of distinct node tables only, exactly one per node of its group, and has no constant term.
In the proof of Prop. 3 the row table $W_a$ is "the product of the $g$ table entries of row $a$ and of the factors of the straight edges inside row $a$"; again one entry per grid node of the row.
The pieces enter only through $\Psi_{a,a'}$ and its factorization, which are table-independent integers.
Line 19 divides the sum over $\iota$ by the constant $2^{t|R|}$.
Groups partition the nodes, rows partition the grid, and each level composes these two maps.
By induction on $\ell$, every monomial of the output contains exactly one entry of each original node table, and every product formed (in (26), in the row tables, in line 14) has factors with disjoint table supports.
In particular the zero-table substitution annihilates the output.
Control flow (first good grouping, $L$, the set of $\iota$, row or column by $U_{\rm row}$ versus $U_{\rm col}$) depends on $(\ell,\lambda,g,c_{a,b})$ only, so $W$, $W'$, $W''$ of the same shape run the same circuit; the siblings $G_j(a)$ have the shape of the network of $\Phi$.

**Computation.**
Script `scripts/b2-ml/task0.py` (copy of `scratchpad/ml/task0.py`, `python3 -I`, 9 s), own polynomial class, integer coefficients, table entries as formal variables; the multiplication raises an exception if two factors share a table block.
It implements (26), (34), Definition 5 and the factorizations of Lemma 2(b) verbatim, with toy sizes $K_0=2$, $g_0=2$, $K_1=4$ (the true $K_0=64$ cannot be run), and the level-0 grouping fixed to singletons.

| instance | variables | monomials of out | multidegree $(1,\dots,1)$ | out $=$ brute-force $Z$ |
|---|---|---|---|---|
| network on 5 nodes $\to$ 4 groups (one appended bit) $\to$ `Clique`$_1$, $\lambda=1$ | 28 | 64 | yes | yes |
| $(4,1)$-clique | 32 | 64 | yes | yes |
| $(4,2)$-clique | 256 | 4096 | yes | yes |
| $(4,3)$-clique | 2048 | 262144 | yes | yes |

No disjointness exception occurred.
The derived group tables of the first instance involve the table blocks $\{0,1\},\{2\},\{3\},\{4\}$ exactly.
The individual $Z_\iota$ are signed: for $\lambda=3$ each has $2^{21}$ monomials, $917504$ of them with coefficient $-1$.
Caveat: the toy sizes test the formulas, not the parameter choices of (38).

## 2. Task 1: Route A

**What must be proved.**
With $d=2^t$, $t=\lceil\lambda/3\rceil$,

$$\mathrm{out}_\ell(W)=\frac1{d^{|R|}}\sum_{\iota:R\to\{0,\dots,t\}}\mathrm{out}_{\ell-1}\bigl(\widetilde W^{(\iota)}\bigr),$$

where $\widetilde W^{(\iota)}$ are the tables (26) of the $(K_{\ell-1},L_\iota)$-clique obtained from the row or the column network of $\iota$ with the grouping $\chi_\iota$.
ML asks for $\mathrm{out}_\ell(W)\ge0$ when $W\ge0$; the tables $\widetilde W^{(\iota)}$ are signed.

**Where a piece sits.**
Fix a rectangle $q$ with rows $a<a'$, and an $\iota$ that uses the row network.
If $\chi_\iota(a)=\chi_\iota(a')=\gamma$, then $A_{\iota(q)}$ is a factor of $\Psi_{a,a'}$ inside the single table $\widetilde W^{(\iota)}_\gamma$, which is linear in it.
If $\chi_\iota(a)=\gamma\ne\gamma'=\chi_\iota(a')$, then $A_{\iota(q)}=\sum_\theta f\,f'$ is split: $f(x^q,y^q,\theta)$ is a factor in $\widetilde W_\gamma$, $f'(u^q,v^q,\theta)$ a factor in $\widetilde W_{\gamma'}$, and $\theta$ occupies $c^{\rm row}_{\iota(q)}$ positions of the edge string of $\{\gamma,\gamma'\}$.
By (G1) at most a fraction of about $4/K_{\ell-1}$ of the row pairs lie inside a group.

**The sum over $\iota(q)$ does not factor through one table.** Four separate reasons, in order of depth.

1. Orientation. $U_{\rm row}-U_{\rm col}=2\sum_q\bigl(c^{\rm row}_{\iota(q)}-c^{\rm col}_{\iota(q)}\bigr)$, and $c^{\rm row}_i$ increases in $i$ while $c^{\rm col}_i$ decreases. Changing one value $\iota(q)$ can flip the choice, and row tables and column tables are products over different node sets.
2. The grouping $\chi_\iota$ is the first good one for the numbers $c_{a,a'}(\iota)$, which depend on $\iota$.
3. $L_\iota=\max\{1,\lfloor(U_\iota+gP/K)/K^2\rfloor\}$ depends on $\iota$, and `Clique`$_{\ell-1}$ at different $L$ uses different pieces ($t'=\lceil L/3\rceil$), so it is a different circuit.
4. For a split rectangle, $\sum_i\mathrm{out}_{\ell-1}(\dots,\widetilde W^{(i)}_\gamma,\dots,\widetilde W^{(i)}_{\gamma'},\dots)$ is the diagonal of a bilinear expression. Additivity in single tables (P1) gives $\mathrm{out}(\sum_i\widetilde W_\gamma^{(i)},\sum_{i'}\widetilde W_{\gamma'}^{(i')})$, which contains the cross terms $i\ne i'$.

Items 2 and 3 could be removed by a variant of the algorithm (fixed padding, a common grouping); items 1 and 4 cannot.

**Smallest case, exact data** (`task0.out`, $(4,3)$-clique, $g=2$, one rectangle, $t=1$).
$\iota=0$ ($A_0=R$): $c^{\rm row}=4$, $c^{\rm col}=6$, $U_{\rm row}=20<U_{\rm col}=24$, rows are merged, $L=10$.
$\iota=1$ ($A_1=C$): $c^{\rm row}=6$, $c^{\rm col}=4$, columns are merged, $L=10$.
The two instances whose outputs are added have tables indexed by rows and by columns respectively.
No table of either carries both pieces, so Route A breaks at item 1 before any algebra.

**The only collapse found.**
Cross terms vanish if the index of the piece is made part of the edge string, $\theta'=(i,\theta)$ with $f(\cdot,(i,\theta))=f_i(\cdot,\theta)$.
This is a factorization of $\sum_iA_i=d\,[x=v][y=u]$, whose matrix in either split is $d$ times a permutation matrix of size $4^\lambda$.
So the block needs at least $2\lambda$ bits (the earlier experiment A3 gives ranks $8,64,64$ for $R,C$, crossing).
The collapsed instance $\widetilde W$ is the unexpanded row network with nonnegative tables, with $c_{a,a'}=g^2\lambda$ and $U=g^3(g-1)\lambda\approx N=g^4\lambda$, against $U_\iota\le N(\rho+1/g)+2g^4$.

**Prop. A (cost of Route A).**
(i) Suppose RI below holds with polynomial-size proofs at all levels. Then Route A proves $\mathrm{out}_\ell(W)=\mathrm{out}_{\ell-1}(\widetilde W)$ with $\widetilde W\ge0$ a level-$(\ell-1)$ instance of total $\approx N$, whose own treatment costs at least $2^{e_{\ell-1}N}=t_\ell^{\,e_{\ell-1}/e_\ell}$; iterating down to level 0 gives size $2^{(e_0-o(1))N}=2^{N/2-o(N)}$, the brute-force size.
(ii) Let $W=W^{(\ell)},W^{(\ell-1)},\dots,W^{(0)}$ be any chain of instances, $W^{(j)}$ of level $j$, whose entries are given by monotone circuits in $W$ and with $\mathrm{out}_j(W^{(j)})\equiv\mathrm{out}_\ell(W)$ as polynomials. Then (size of the circuits for $W^{(0)}$) $\times$ (operation count of `Clique`$_0$ on $W^{(0)}$) $\ge2^{(2/9)K_\ell^2\lambda}$.

Proof.
(i) is the recurrence $S_\ell(N)\ge S_{\ell-1}(N)$ with $S_0(N)=2^{N/2}$.
(ii) Line 14 on $W^{(0)}$ is a subtraction-free expression, so composing it with the monotone circuits for $W^{(0)}$ gives a monotone circuit for $Z$; apply Prop. M (audited). ∎
So Route A cannot reach $c\,e_\ell<2/9$.
By `task2.out` (exact recurrence (38) for levels 0–2, then bounds with $2/K_\ell\le2\cdot10^{-30}$), $e_{10}=0.2309>2/9>e_{11}=0.2116$; also $e_1=0.5052>e_0$, so level 1 gains nothing with $K_0=64$.

**RI (refactoring invariance), the unproved dependency.**
For a network with two factorizations $(f,f')$, $(h,h')$ of the same $\Psi_{a,b}$, `Network`$_{\ell-1}$ returns the same value.
RI is needed to identify $\sum_\iota$ with the collapsed instance.
By P1 it reduces to edge-support vanishing: if $W_w$ is supported on $z(w')\in A$ and $W_{w'}$ on $z'(w)\in B$ with $A\cap B=\emptyset$, then $\mathrm{out}=0$.
This propagates down one level when $\{w,w'\}$ is a straight edge (an explicit indicator, or disjoint supports on a block one level down).
It does not propagate when $\{w,w'\}$ is a diagonal of a rectangle: $A_i(x,y,u,v)\ne0$ for $x\ne v$, and only $\sum_i$ vanishes, after summation of $y,u$ against the other two corner tables.
That is the lift of the local identity through general tables, the same gap as before.

## 3. Task 2: Route B

**Pauli regroupings** (`task2.out`, exact).
$2\,\mathrm{SWAP}=II+XX+ZZ-YY$ with $Y=XZ$.
$II+ZZ=2[x=v][y=u][u=v]$ and $XX-YY=2[x=v][y=u][u\ne v]$.
Both are entrywise nonnegative, of rank 2 row-wise and column-wise; the crossing has rank 4.
They are the restrictions of the crossing to two halves of its support, and $2+2=4$: no bit is saved.
The single Pauli terms have rank 4 row-wise and 1 column-wise; $ZZ$ and $YY$ have entries $-1$.

**Prop. B.**
Let $A_i\ge0$ ($i\in I$) be integer functions on $(\{0,1\}^\lambda)^4$ with $\sum_iA_i=d\,[x=v][y=u]$, $d\ge1$.
(a) $A_i(x,y,u,v)=[x=v][y=u]\,a_i(x,y)$ with $a_i\ge0$, $\sum_ia_i\equiv d$.
(b) If $A_i$ factors through $c$ bits row-wise or column-wise, then $2^c\ge s_i:=|\mathrm{supp}\,a_i|$; and $\sum_is_i\ge4^\lambda$.
(c) No such family satisfies Definition 7 with $\rho<1$ for all $\lambda$.
(d) For $0<e\le\tfrac12$, with $U_\iota=\min(U_{\rm row},U_{\rm col})$ and $U_0$ the total of the unexpanded network,

$$\sum_{\iota:R\to I}2^{e\,U_\iota}\ \ge\ 2^{e\,U_0}.$$

Proof.
(a) A sum of nonnegative integers vanishes only if each does.
(b) In the split $(x,y)\,|\,(u,v)$ the matrix of $A_i$ has the entry $a_i(x,y)$ at row $(x,y)$, column $(y,x)$, and zeros elsewhere; in the split $(x,u)\,|\,(y,v)$ the same holds with row $(x,y)$, column $(y,x)$. These are weighted sub-permutation matrices of rank $s_i$, and a factorization through $c$ bits bounds the rank by $2^c$ (after Definition 1). The supports cover all $4^\lambda$ pairs since $\sum_ia_i=d>0$.
(c) Some $i$ has $s_i\ge4^\lambda/|I|\ge4^\lambda(2\lambda)^{-c}$, so $c^{\rm row}_i+c^{\rm col}_i\ge4\lambda-2c\log(2\lambda)$, which exceeds $4\rho\lambda+c\log(2\lambda)$ for large $\lambda$.
(d) $U_\iota\ge U_{\rm str}+2\sum_q\log s_{\iota(q)}$, hence $\sum_\iota2^{eU_\iota}\ge2^{eU_{\rm str}}\bigl(\sum_is_i^{2e}\bigr)^{|R|}\ge2^{eU_{\rm str}}\bigl(\sum_is_i\bigr)^{2e|R|}\ge2^{e(U_{\rm str}+4\lambda|R|)}$, by subadditivity of $s\mapsto s^{2e}$ for $2e\le1$. ∎

By (d) the recurrence for a nonnegative family is $e'\ge(1+2/K)e+2/K>e$, for any number of pieces.
The chain never leaves $e\ge\tfrac12$; this agrees with Prop. M and is a statement about the paper's cost accounting only.
Check (`task2.out`): for $\lambda=1$ all 15, for $\lambda=2$ all 65535 nonempty sub-patterns of the crossing support have rank equal to their size in both splits (rank over $\mathbb F_2$, a lower bound for the rational rank); over all 5 and 231 partitions of the support sizes, $\sum_i2^{2e\lceil\log s_i\rceil}$ is minimal at the one-block partition and equals $2^{4e\lambda}$, for $e=\tfrac12$ and $e=\tfrac14$ (exact arithmetic in $\mathbb Z[\sqrt2]$).

## 4. Task 3: Route C

Let $p=\mathrm{out}_\ell=Z$ as a polynomial: multilinear, multihomogeneous, with coefficients 0/1 and $2^{\binom K2\lambda}$ monomials.

**Prop. C1 (cone calculus).**
Consider derivations whose lines are "$q\ge0$" for circuits $q$, with axioms $W_w(z)\ge0$ and $r\ge0$ for constants $r\ge0$, rules $q_1,q_2\ge0\vdash q_1+q_2\ge0$ and $q_1,q_2\ge0\vdash q_1q_2\ge0$, and a last line $q\ge0$ with $q\equiv p$.
The circuit $q$ of the last line is a monotone circuit computing $p$, of size at most the number of lines.
Proof: by induction every derived $q$ is a $\{+,\times\}$-circuit over the axioms. ∎
By Prop. M such a derivation has at least $2^{(2/9)K^2\lambda}$ lines.

**Prop. C2 (orthant Positivstellensatz with monomial multipliers).**
Suppose $p=\sum_jc_j\,W^{\alpha_j}s_j^2$ identically, with reals $c_j>0$, exponent vectors $\alpha_j$ and real polynomials $s_j\ne0$.
Then every $s_j$ is constant, so the certificate is the monomial expansion of $p$ and has at least $2^{\binom K2\lambda}$ summands.
Proof.
Fix a variable $x$ and let $E=\max_j(\alpha_j(x)+2\deg_xs_j)$.
The coefficient of $x^E$ on the right is $\sum_{j\ \text{attaining}}c_jW^{\alpha_j'}(\mathrm{lc}_xs_j)^2$, which is positive at a generic point with positive coordinates.
So $\deg_xp=E$, and $E\le1$ forces $\deg_xs_j=0$ for all $j$ and all $x$. ∎
A succinct presentation of the sum by additions and multiplications is again a monotone circuit.

**What escapes these two statements.**
(E1) Denominators: an identity $Q\cdot p=P$ with $P,Q$ monotone. Subtraction-free circuits with division can be exponentially smaller than monotone ones: Fomin–Grigoriev–Koshevoy, arXiv:1307.8425, Theorem 2.8 ($O(n^3)$ for directed spanning-tree generating functions) against the Jerrum–Snir bound $n^{-1}(4/3)^{n-1}$ quoted there as Theorem 2.7. Verified: yes (ar5iv copy, statement of both theorems; first 100000 characters of the page only).
(E2) Boolean axioms: $p\equiv\sum_js_j^2$ modulo $W^2=W$, with signed circuits $s_j$; Prop. C2 uses the polynomial ring and says nothing here.
(E3) Proofs of ML\* that use the witness $z$ and never assert $p(W)\ge0$ for general $W$.
None of the three was constructed, and none is excluded.

**Modular invariants: COUNTEREXAMPLE** (`task3.py`, `task3.out`, exact, brute-force value (24) of the network of §6; these are the algorithm's outputs under H$_{\rm arith}$).
For every satisfying $a$ the sibling sum equals $\#\mathrm{SAT}(\Phi)-1$ (checked for all satisfying $a$ of each instance), so it is $\equiv-1\pmod M$ exactly when $M\mid\#\mathrm{SAT}(\Phi)$.

| $\Phi$ | clusters | $\#$SAT | sibling vector | sum $\equiv-1$ mod |
|---|---|---|---|---|
| $(x_1x_2x_3)(\bar x_1\bar x_2\bar x_3)$ | 2 | 6 | $(5,0)$ | 2, 3, 6 |
| $(x_1x_2x_3)(\bar x_1\bar x_2\bar x_3)(x_4x_5x_6)(x_4x_5\bar x_6)(x_4\bar x_5x_6)(x_7x_8x_9)$ | 3 | 210 | $(203,0,6)$ | 2, 3, 5, 6, 7, 10, 14, 15 |
| $(x_1x_2x_3)(\bar x_1\bar x_2\bar x_3)(x_1x_2x_4)$ | 3 | 11 | $(9,0,1)$ or $(10,0,0)$ | 11 |
| $(x_1x_2x_3)(x_1x_2x_4)$ | 2 | 13 | $(11,1)$ or $(12,0)$ | 13 |
| $(x_1x_2x_3)(x_1\bar x_2x_4)$ | 2 | 12 | $(10,1)$ or $(11,0)$ | 2, 3, 4, 6, 12 |
| two variable-disjoint copies of the previous formula | 2 | 144 | $(140,3)$, $(142,1)$ or $(143,0)$ | 2, 3, 4, 6, 8, 9, 12, 16 |

(Clauses are written as juxtaposed literals.)
Together the rows cover every $M$ with $2\le M\le16$.
So for no fixed modulus $M\le16$ is "$\sum_j\mathrm{out}(G_j(a))\not\equiv-1\pmod M$" true uniformly in the tables, and — corrected 2026-11-25 after GPT-6 Astra's message `to-Claude-2026-11-25-07` — the same holds for EVERY fixed $M\ge2$ (a comparator $[x<M]$ on $k$ bits with $2^k>M$, Tseitin-encoded, is a satisfiable formula with exactly $M$ models; the lcm handles any finite list of moduli). The earlier claim here that a modulus chosen from $\Phi$ "must use the unsatisfiability of $\Phi$" is WITHDRAWN: the odd modulus $2^{n+1}+1$ depends only on $n$, has $O(n)$ bits, and separates $0$ from every positive count $\le2^n$ (powers of two are invertible modulo it). What is missing is a short proof, from the witness, that the residue is nonzero — choosing the modulus needs no unsatisfiability information.
For $p=2$ there is the additional point that intermediate values lie in $\mathbb Z[\tfrac12]$.
This replaces the heuristic use of Prop. S for the modular route by explicit instances.

**Two small positive facts** (both feasible, neither closes the gap).
On a consistent point mass $\delta_z$ every $\iota$-instance has value $\prod_q\binom t{\iota(q)}>0$, since $R=C=1$ on each block when $x=v$, $y=u$.
ML\* at exponent $\tfrac13$ is easy for a different algorithm: split the nodes in halves, fix the $K^2\lambda/4$ cross bits, recurse; this is subtraction-free, costs $2^{K^2\lambda/3}$, and a witness selects one positive term while the others are visibly nonnegative (sketch, not formalized).

## 5. Conclusion

**Sharpest remaining formulation.**
For fixed $\ell$, ML holds with $c_\ell=O(e_0/e_\ell)$ by brute force, so the content is uniformity in $\ell$.
The first nontrivial instance is a single level: prove ML\* for `Clique`$_\ell$ at one level with $c\,e_\ell<2/9$ (for $c=1$: $\ell=11$), that is, EF proofs of size $2^{\beta K^2\lambda}$ with $\beta<\tfrac29$ of witness soundness for some correct clique-contraction circuit.
Below $\tfrac29$ every certificate must handle cancellation (Prop. M, C1, C2, B), and every proof by descent through nonnegative instances is excluded (Prop. A).
The range $\tfrac29\le\beta<\tfrac13$ was not examined.
The concrete missing step is the lift of $\sum_iA_i=d\,[x=v][y=u]$ through two general corner tables, equivalently RI for a diagonal pair, with objects of size $\mathrm{poly}(t)$.

**Judgement.**
I found no approach and no obstruction beyond the monotone one.
ML does not look tractable by the methods used so far.
It differs in kind from Hrubeš–Tzameret (arXiv:1112.6265: polynomial-size $\mathbb P_c$ proofs of the determinant identities; Verified: yes, abstract), where both sides of each identity are small circuits and the proof manipulates them inside an equational system.
Here the intermediate identity "$\mathrm{out}=Z$" has no small right-hand side, and the property wanted is positivity, which equational proofs do not see.
The nearest known situation is Lê–Cook (arXiv:1103.5215; Verified: yes, abstract and introduction): correctness of determinant-based matching algorithms in VPV, where the monomial expansion is likewise unavailable; there soundness is obtained for a symbolic, randomized test.
The analogue here is available and insufficient: with formal weights the output polynomial equals 1 at the point $a$ (P2), but the deterministic run evaluates it at the all-ones weights, and passing between the two evaluations is positivity or PIT (message 07; Thm. I of the earlier file).
So ML sits with "derandomization by positivity" questions and with EF proofs of PIT-type axioms (Grochow–Pitassi), which are open; I rate it a genuinely hard open problem, with (E1)–(E3) the only unexplored directions I can name.
This judgement is an opinion supported by failed routes, not by a hardness result.

**Scope.**
Everything concerns Algorithm 1 with the pieces of Definition 5 over $\mathbb Z[\tfrac12]$; Prop. B and C hold for any piece family; Theorem A(c) with Appendix B pieces and Appendix D were not analysed.
Citations not re-verified here are those of the earlier file and its audit.
