Status: open

# B2. Feasible one-sided soundness of the 2026 #3-SAT algorithm

**Target statement (PL).**
Let H be the hypothesis that the algorithm of `eth/paper.pdf` (Algorithm 1, with the levels of Theorem A) is correct, with running time $t(n)=2^{O(n\log\log n/\sqrt{\log n})}$ on 3-CNFs with $n$ variables.
PL: there is a constant $c$ such that for every $n$ and every unsatisfiable 3-CNF $F$ on $n$ variables there is an Extended Frege refutation of $F$ of size at most $t(n)^c$.
The weaker family version PL$_\delta$: for every $\delta>0$ there is $C_\delta$ such that every unsatisfiable 3-CNF with $m$ clauses has an EF refutation of size $C_\delta 2^{\delta m}$.

**Barrier declaration:**
This is an upper-bound question in proof complexity.
It asks whether EF has $2^{o(n)}$-size refutations of every unsatisfiable 3-CNF, conditional on H.
It is not a route to P ≠ NP, since short EF proofs are evidence against EF lower bounds.
It does not give P = NP or NP = coNP, since the sizes are $2^{o(n)}$ and not polynomial.
No relativization, natural-proofs or algebrization issue arises, because no lower bound is claimed.

## 0. Verdict lines

- PROVED (mathematical identity plus size count; the formal $S^1_2$ derivation is not written): the output is additive in each node table, with proof objects of size $\mathrm{poly}(t)$ (§3, P1).
- PROVED (same standard): on product tables, in particular on point masses, the output equals the product of the edge inner products, by an induction on the level whose objects all have size $\mathrm{poly}(t)$ (§3, P2).
- PROVED: for symbolic satisfying $a$, EF derives in size $\mathrm{poly}(t)$ the equation $\mathrm{out}(F)=1+\sum_{j\le g}\mathrm{out}(G_j(a))$ with $g$ sibling instances that have 0/1 tables (§3, P3).
- UNPROVED DEPENDENCY, the single gap: feasible nonnegativity of the output on 0/1 (or nonnegative integer) tables (§6, ML).
- PROVED obstruction: no subtraction-free certificate of size $\mathrm{poly}(t)$ exists once $e<2/9$ (§4, Prop. M); this uses a standard structure lemma quoted from memory.
- PROVED obstruction: no invariant of the form "membership in an additive subgroup" can replace nonnegativity with ring elements of fewer than $2^n$ bits (§4, Prop. S). This kills the weighted generating function and the modular tricks.
- PROVED and computed: no proper nonempty subfamily of the pieces $A_0,\dots,A_t$ has an entrywise nonnegative sum (§5, B).
- PROVED under H, new positive statement: every unsatisfiable 3-CNF with $m$ clauses has an IPS certificate over $\mathbb Q$ of size $O_\delta(2^{\delta m})$ for every $\delta>0$ (§4, Thm. I). EF simulation of it needs the PIT step, which is ML again.
- COUNTEREXAMPLE to "nonnegativity is preserved piecewise": point-mass tables with $Z_R=-1$, $Z_C=+1$ (§5, C4).

## 1. Bounded-arithmetic framing

**T1 (Cook; Buss).**
If $S^1_2$ (or $\mathrm{PV}_1$) proves a $\forall\Sigma^b_0$ sentence $\forall x\,A(x)$, then the propositional translations $[\![A]\!]_N$ have EF proofs of size $N^{O(1)}$, constructible in polynomial time.
Source: Cook, "Feasibly constructive proofs and the propositional calculus", STOC 1975, 83–97 (for PV and extended resolution); Buss, *Bounded Arithmetic*, Bibliopolis 1986 ($\forall\Sigma^b_1$-conservativity of $S^1_2$ over PV).
Verified: yes (statement and attribution read in Pudlák, arXiv:2007.14835, Theorem 2.3 and §2.4, through the ar5iv copy; there it is stated for Circuit Frege, which is polynomially equivalent to EF).

**T2 (Krajíček–Pudlák).**
If $S^1_2$ proves the soundness (reflection principle) of a propositional proof system $P$, then EF p-simulates $P$.
Source: Krajíček–Pudlák, "Quantified propositional calculi and fragments of bounded arithmetic", Z. Math. Logik 36 (1990), 29–46; also Krajíček–Pudlák, "Propositional proof systems, the consistency of first order theories and the complexity of computations", JSL 54 (1989), 1063–1079.
Verified: yes for the 1990 paper (Pudlák, arXiv:2007.14835, Theorem 4.1 with the example $T=S^1_2$, $P_T=$ EF). Verified: no for the 1989 bibliographic data (memory).
Krajíček, *Bounded Arithmetic, Propositional Logic and Complexity Theory* (CUP 1995), §9.2 (translation) and §9.3 (reflection and simulation) contain T1 and T2.
Verified: no (the theorem numbers 9.2.x and 9.3.x could not be checked; I do not quote numbers).
Cook–Krajíček, "Consequences of the provability of NP ⊆ P/poly", JSL 72(4) (2007), 1353–1371.
Verified: yes (bibliographic data, Cambridge Core page). It is used here only as the model for "provability of an algorithmic statement in PV has propositional consequences"; no theorem of it is applied.

**Padded formulation (exact).**
Let $\mathrm{Comp}(F,w)$ be the PV predicate "$w$ is the complete computation record of the algorithm on $F$", and $\mathrm{Acc}(w)$ the predicate "the recorded output is nonzero".

$$\mathrm{Snd}:\qquad \forall F\,\forall a\,\forall w\;\bigl[\mathrm{Comp}(F,w)\wedge \mathrm{Sat}(F,a)\rightarrow \mathrm{Acc}(w)\bigr].$$

This is $\forall\Sigma^b_0$ in the language of PV.
The size parameter is $N=|w|=\mathrm{poly}(t(n))$; no separate padding string is needed.
The objects of length $N^{O(1)}$ are $w$, tables, vectors and anything computed from $(F,a,w)$ in time $N^{O(1)}$.
The formula $F$ has length $\mathrm{poly}(n)$ and $a$ has length $n$, where $n=\omega(\log N)$ and $n\le(\log N)^{1+o(1)}$.
Hence $2^n=N^{\omega(1)}$, and neither $\sum_a F(a)$ nor the value (24) of a network is a PV function of $(F,a,w)$.

**Consequence.**
If $S^1_2\vdash\mathrm{Snd}$, then PL holds: substitute the concrete unsatisfiable $F_0$ and its concrete rejecting record $w_0$ into $[\![\mathrm{Snd}]\!]_N$; the closed parts evaluate in EF in size $\mathrm{poly}(N)$ and leave $\neg F_0(a)$.

**Warning on fixed $\delta$.**
For the Theorem 2 algorithm with constant $\delta$ one has $2^n=N^{1/\delta}$, so the full sum is a PV object, the paper's proof formalizes directly, and the resulting EF size is $N^{O(1/\delta)}=2^{O(n)}$, which is the truth-table bound.
The content of PL is that the exponent $c$ does not depend on $\delta$ (equivalently, that the level $\ell$ is a variable of the theory).
All size claims below are of this uniform kind.

## 2. Anatomy of the correctness proof

Notation of the paper: a level-$\ell$ instance is a $(K,\lambda)$-clique, $S_{\rm tot}=\binom K2\lambda$ edge bits, running time $t\approx2^{eK^2\lambda}$ with $e=e_\ell\to0$.

**(a) Local identities on tables of size $\le t$ (feasible).**
Eight-square identity (12), (28) and $R+C=2[x=v][y=u]$ (31): `networks/Eight/SecCrossing_Identity.lean` (`signs`, line 261).
Lemma 2(a),(b),(c): `SecCrossing_PiecesAC.lean:113` (`sum_A_eq_prod`), `SecCrossing_Fact.lean:286,293` (`lemPieces_b_row`, `lemPieces_b_col`), `SecCrossing_LemPieces.lean:38` (`lemPieces`).
Observations (a), (b) after Definition 1.
The colleague's width-$k$ certificate covers the analogous step for Pauli pieces.

**(b) Structural steps with objects of size $\le\mathrm{poly}(t)$ (feasible).**
Good grouping (Lemma 1, first half; `SecNetworks_Grouping.lean:307,325`): a propositional proof only has to exhibit the grouping, a constant-size object.
Cost and bit bounds (35), (36), (37), $|\widetilde W_\gamma|<2^{B'}$.
The recursion on $\ell$ itself.

**(c) Appeals to the value as a sum over all edge assignments (not feasible as written).**
Definition 2, (24): `Net.value`, `SecNetworks_Defs.lean:52`, a sum over `Fintype.piFinset N.S`.
Lemma 1, "so the value equals $Z$": `Paper.grouped_value`, `networks/Paper/SecNetworks_Networks.lean:178`; `networks/Value/End.lean:39` (`stValueEqualsZ`).
Proposition 3, (34), "$2^{t|R|}Z=\sum_\iota Z_\iota$" and "the value is $Z_\iota$": `Eight.value_rowNetwork`, `Eight.value_colNetwork`, `SecLevel_Grid.lean:106,111`; `Groundwork/Grid/RowNet.lean:63`.
§6, "$Z$ is the number of satisfying assignments": `Eight.network_value_eq`, `SecProof_Network.lean:62`; `numSat_pos_iff`, line 106.
Definition 4 (achievable) is phrased through the value.
The sum (24) for a $(K,\lambda)$-clique has $2^{\binom K2\lambda}$ terms against $t=2^{eK^2\lambda}$, a ratio of exponents $\approx1/(2e)\to\infty$.
Verified: yes for the Lean names and lines (grep at commit 16a5ce4, read only, nothing built).

**Choices are independent of the tables.**
The grid placement is arbitrary and fixed (§2.5).
"Rows or columns are chosen once per $\iota$" by comparing $U_{\rm row},U_{\rm col}$, which depend on $(\iota,\lambda,g)$ only (proof of Prop. 3).
"Being good depends only on the numbers $c_{a,b}$" (proof of Lemma 1).
Level 0 is full enumeration.
So `Clique` and `Network` are arithmetic circuits over $\mathbb Z[\tfrac12]$ in the table entries, of size $\le t\cdot\mathrm{poly}$, with constants $2^{-t|R|}$.
This was checked for Algorithm 1 as printed; for Theorem A the caption of Algorithm 1 says "same structure", not checked line by line; Appendix D (bound in $n$, inclusion–exclusion and parity checks) was not analysed.

## 3. What is feasibly provable

Evaluate over dyadic rationals, so that the division in line 19 is exact arithmetic and no divisibility has to be proved.
Tables are explicit strings: a node table has $2^{(K-1)\lambda}$ entries, and $(K-1)\lambda\le eK^2\lambda$ because $e_\ell\ge2/K_{\ell-1}$.

**P1 (additivity).**
If $W_w=W'_w+W''_w$ at one node $w$ and the other tables agree, then

$$\mathrm{Clique}_\ell(W)=\mathrm{Clique}_\ell(W')+\mathrm{Clique}_\ell(W'').$$

Proof.
Induction on $\ell$.
Level 0 is a sum of products with one factor per node.
For $\ell\ge1$, each grouped table $\widetilde W^\iota_\gamma$ of (26) is a sum of at most $2^{2gP/K}$ products that contain exactly one entry of each original table of the group, and $w$ lies in exactly one group; so $\widetilde W^\iota_\gamma$ is additive in $W_w$ for $\gamma\ni w$ and constant otherwise, and the induction hypothesis applies to the $(t+1)^{|R|}$ instances $\widetilde W^\iota$. ∎
The statement at level $\ell-1$ is universally quantified over explicit tables, so the induction is $\Pi^b_1$-LIND of length $\ell$, available in $S^1_2$.
The same holds for `Network` on the network of a formula.

**P2 (product tables).**
Let $W_w(z_w)=\prod_{w'\ne w}h_{w,w'}(z_w(w'))$ with integer vectors $h_{w,w'}\in\mathbb Z^{2^\lambda}$. Then

$$\mathrm{Clique}_\ell(W)=\prod_{\{w,w'\}}\langle h_{w,w'},h_{w',w}\rangle .$$

Proof.
Level 0: Fubini for a sum with $2^{\binom{K_0}2\lambda}$ terms, which is the running time of level 0.
Level $\ell\ge1$: every string $z_w(w')$ occurs in exactly one factor (an in-row test, a $\Psi$ inside a group, or an $f_{a,b}$ leaving the group), so $\widetilde W^\iota_\gamma(\Theta)=c^\iota_\gamma\prod_{\gamma'\neq\gamma}H^\iota_{\gamma,\gamma'}(\Theta(\gamma'))$ is again a product table, with $H^\iota_{\gamma,\gamma'}\in\mathbb Z^{2^L}$ explicit.
By the induction hypothesis and the factorization property of $(f_{a,b},f_{b,a})$, the value of the $\iota$-instance is $\prod_{\rm straight}\langle h,h\rangle\cdot\prod_{q\in R}a_{q,\iota(q)}$, where

$$a_{q,i}=\sum_{x,y,u,v}h_x(x)h_y(y)h_u(u)h_v(v)\,A_i(x,y,u,v).$$

Distributivity over the $(t+1)^{|R|}$ functions $\iota$ and Lemma 2(a) give $\sum_\iota\prod_qa_{q,\iota(q)}=\prod_q2^t\langle h_x,h_v\rangle\langle h_y,h_u\rangle$. ∎
Largest objects: vectors of length $2^L$, sums of $2^{2g^2\lambda}$ and $2^{4\lambda}$ terms, all below $t=2^{eg^4\lambda}$.
This is task (α): the signed pieces of a crossing sum to the delta, and the proof only uses the local identity and multiplicativity.
Experiment C4, C5 confirms it for one rectangle.

**P3 (the chain).**
Let $W_1,\dots,W_g$ be the 0/1 tables of the network of $\Phi$ (§6 of the paper) and, for an assignment $a$, let $\delta_j$ be the point mass at $a|_{\text{cluster }j}$.
If $a$ satisfies $\Phi$ then $W_j-\delta_j$ is 0/1, and by P1 and P2

$$\mathrm{out}(\Phi)=1+\sum_{j=1}^g\mathrm{out}(G_j(a)),\qquad G_j(a)=(\delta_1,\dots,\delta_{j-1},\,W_j-\delta_j,\,W_{j+1},\dots,W_g).$$

The chain has $g$ steps (a constant for fixed $\delta$), one per node and not one per variable, and it is symbolic in $a$.
This is the node-wise form of the colleague's criterion (i).
With a concrete run $\mathrm{out}(\Phi)=0$, a refutation follows from $\mathrm{out}(G_j(a))\ge0$ for all $j$; what is needed exactly is $\sum_j\mathrm{out}(G_j(a))\ne-1$.

## 4. Task (β): substitutes for nonnegativity

**(i) Positive invariant, contraction lift.**
The lift of the local identity through a contraction multiplies it by a boundary table $B$ whose entries are contractions of the rest of the network.
$B$ has few entries ($2^{4\lambda}$ per rectangle) but each entry is a sum of about $2^{S_{\rm tot}}$ terms and is not a PV object.
An inductive equality "recursive output = brute-force value" has the same defect at every level; the brute-force value is a short number with no feasible definition.
Hybrid instances (some rectangles expanded, the others not) are not merged networks and cost $2^{\Omega(S_{\rm tot})}$.
A positive reformulation is excluded outright.

**Prop. M.**
Every monotone (subtraction-free) arithmetic circuit computing the $(K,\lambda)$-clique polynomial $Z=\sum_{\theta}\prod_wW_w(\theta|_w)$ has size at least $2^{(2/9)K^2\lambda}$.
Proof.
A monotone circuit of size $s$ for a homogeneous polynomial of degree $K$ gives $Z=\sum_{i\le s}g_ih_i$ with monotone $g_i,h_i$, $K/3<\deg g_i\le2K/3$, and $\mathrm{supp}(g_ih_i)\subseteq\mathrm{supp}(Z)$.
Set-multilinearity forces the monomials of $g_i$ to use one fixed node set $A$ and those of $h_i$ its complement.
Every pair of a $g_i$-monomial and an $h_i$-monomial is consistent on the $|A|(K-|A|)\ge2K^2/9$ cross edges, so the cross strings are constants and $g_ih_i$ has at most $2^{\lambda(\binom K2-2K^2/9)}$ monomials, against $2^{\lambda\binom K2}$ for $Z$. ∎
Verified: no for the structure lemma (memory; Hyafil, Valiant, Jerrum–Snir, Raz–Yehudayoff); the counting was done here.
Related: Komarath–Pandey–Rahul, arXiv:2011.04778 (monotone circuit complexity of homomorphism polynomials is governed by treewidth). Verified: yes for the abstract; its applicability to this hypergraph polynomial was not checked and is not used.
Since $t=2^{eK^2\lambda}\mathrm{poly}$ with $e\to0$, any $\mathrm{poly}(t)$-size certificate of nonnegativity must handle cancellation.

**(ii) Weighted generating function, (iii) modular and field tricks.**
P1 and P2 hold for weighted tables, so for weights $\omega(a)=\prod_i\omega_i(a_i)$ in a ring one gets $\mathrm{out}(\Phi;\omega)=\omega(a)+\sum_j\mathrm{sib}_j$, and a concrete run gives $\mathrm{out}(\Phi;\omega)=0$.
To conclude one needs an additively closed set $J_a$ containing all sibling values and not $-\omega(a)$.
Membership of a table's entries in an ideal does propagate syntactically through the circuit, so ideals are the natural candidates.

**Prop. S.**
Let $\omega:\{0,1\}^n\to R$ be any map to an abelian group and suppose that for every $a$ there is a subgroup $J_a$ with $\omega(a')\in J_a$ for all $a'\ne a$ and $\omega(a)\notin J_a$.
Then the $2^{2^n}$ subset sums of $\omega$ are pairwise distinct, so some element of $R$ needs at least $2^n$ bits.
Proof.
If $\sum_{A}\omega=\sum_{B}\omega$ with $a\in A\setminus B$, then $\omega(a)$ is an integer combination of the other values, hence in $J_a$. ∎
So bit-block isolation ($z_i$ distinct powers of 2), reduction modulo primes, and extension rings all need numbers of $2^n$ bits.
A crude bound on $|\mathrm{out}|$ does not help: the syntactic bound from Lemma 1 is $2^{O(S_{\rm tot})}$, the true bound is $2^n$, and by Prop. S either one is used on numbers that are too long.
Order invariants (cones) escape Prop. S; nonnegativity with $\omega\equiv1$ is the canonical one.

**(iv) Runs on the restricted instances.**
A run on each concrete $G_j(a)$ certifies its sign, but there are $2^n$ of them.

**(v) Algebraic proof systems.**

**Thm. I (under H for the arithmetic circuit of `Network`).**
Let $\Phi$ be an unsatisfiable 3-CNF with $m$ clauses and let $A$ be an arithmetic circuit of size $s$ over $\mathbb Q$ computing the network value $Z(T_1,\dots,T_g)$ of the cluster network.
Then $\Phi$ (clause axioms $\bar C_E(x)=0$ and $x_i^2-x_i=0$) has an IPS certificate $C(x,y,w)$ of size $O(gs)+\mathrm{poly}(m)$.
Under H, $s=O_\delta(2^{\delta m})$ for every $\delta>0$.

Construction.
For a setting $z$ of cluster $j$ let $\omega_j(z)=\prod_{o}\lambda_o(z[o])$ with $\lambda_o(1)=x_{v(o)}$, $\lambda_o(0)=1-x_{v(o)}$.
Put $T^\Phi_j(z)=[z\text{ satisfies cluster }j]\,\omega_j(z)$ and $U^y_j(z)=\prod_{E\text{ falsified by }z}(1-y_E)\,\omega_j(z)$.
If $z$ falsifies $E$, then $\omega_j(z)=\bar C_E(x)\,\omega'_j(z)$ exactly, so $U^{y}_j(z)$ contains the factor $(1-y_E)\bar C_E$, which under $y_E=\bar C_E$ equals $-\sum_iq_{E,i}(x)(x_i^2-x_i)$ with explicit $q_{E,i}$.
Let $D'_j(z)$ be $U^y_j(z)$ with this factor replaced by $-\sum_iq_{E,i}(x)w_i$ for the first falsified $E$, and $0$ for satisfying $z$.
Let $x^d+(1-x)^d-1=r_d(x)(x^2-x)$ and let $d_i$ be the number of occurrences of $x_i$.

$$C=A(U^0)-A(U^y)+\sum_{j=1}^gA\bigl(T^\Phi_{<j},D'_j,U^y_{>j}\bigr)+1-\prod_i\bigl(1+r_{d_i}(x_i)w_i\bigr).$$

Then $C(x,0,0)=0$ identically, by linearity of $A$ in table $j$.
By telescoping, $C(x,\bar C(x),x^2-x)=1-Z(T^\Phi)(x)$, and $Z(T^\Phi)(x)=\sum_a\Phi(a)\prod_ix_i^{d_ia_i}(1-x_i)^{d_i(1-a_i)}$ is the zero polynomial exactly when $\Phi$ is unsatisfiable. ∎
Checked symbolically on a toy formula (experiment E).
Grochow–Pitassi, "Circuit complexity, proof complexity, and polynomial identity testing: the ideal proof system", J. ACM 65(6), 2018: Definition 1.1 (certificate), Theorem 1.4 (if the PIT axioms of Definition 5.1 for a circuit family have polynomial-size EF proofs, then EF p-simulates IPS).
Verified: yes for Definition 1.1 and Theorem 1.4 (author copy of the journal version); no for volume and issue (memory).
What one gets: a conditional $2^{o(m)}$-type upper bound for IPS, a system that p-simulates EF, with all the semantic content in one identity, $Z(T^\Phi)(x)\equiv0$, of a $\mathrm{poly}(t)$-size circuit.
What one does not get: PL. EF would have to derive $Z(T^\Phi)(a)=0$ at symbolic Boolean $a$ from the single evaluation at weights $(1,1)$, which is ML.
Nullstellensatz and PC over $\mathbb Q$ without extension variables are excluded under H by their $2^{\Omega(n)}$ lower bounds on random 3-CNF (idea file, §B2).

**(vi) Hitting sets (remark).**
$Z(T^\Phi)(r)=0$ can be recorded by a run for every concrete weight vector $r$, so a concrete hitting set $\mathcal H$ of $\mathrm{poly}(t)$ points with all runs zero can be hardwired.
Atserias–Tzameret (arXiv:2411.07966) prove Schwartz–Zippel in $S^1_2$ and the existence of hitting sets in $S^1_2+\mathrm{dWPHP(PV)}$. Verified: yes (abstract).
The EF proof would still need the tautology "$\mathcal H$ hits every nonzero circuit of size $s$" for the hardwired $\mathcal H$, a range-avoidance ($\tau$-type) formula, with no known short EF proofs.
Not pursued; it relocates ML to the PIT axioms.

## 5. Experiment

Script and output: `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/b2/exp_b2.py`, `exp_b2.out` (`python3 -I`, 72 s).
Network: $2\times2$ grid, $K=4$ nodes, one rectangle, rows merged as in Prop. 3.

- A. $R+C=2[x=v][y=u]$ at all 4096 settings; value pairs $(R,C)\in\{(0,0),(1,1),(1,-1),(-1,1)\}$; ranks row-wise $8,64,64$ and column-wise $64,8,64$ for $R$, $C$, crossing.
- B. For $t=1,\dots,4$ the only index sets $I$ with $\sum_{i\in I}A_i\ge0$ entrywise are $\emptyset$ and $\{0,\dots,t\}$. Proof for all $t$: on a point with $j$ blocks of type $(\pm1,\mp1)$ and $t-j$ of type $(1,1)$ the generating polynomial is $\pm(1-T)^j(1+T)^{t-j}$; these form a basis of the polynomials of degree $\le t$, so a 0/1 functional vanishing for all $j\ge1$ is a multiple of evaluation at $T=1$.
- C ($\lambda=3$, pieces $R,C$). Merged-row evaluation equals the piece contraction and $Z_R+Z_C=2Z$ on integer tables (20 trials); additivity in each table holds; on 0/1 tables a piece is negative in 37 of 300 trials (minimum $-2$) and the merged-row tables have negative entries in all 300; on point masses $(Z_R,Z_C,\mathrm{out})\in\{(1,1,1),(1,-1,0),(-1,1,0),(0,0,0)\}$; on product tables $Z_\iota$ is the product formula of P2.
- D ($\lambda=1$, Pauli pieces, exact polynomials in the 32 table entries). $\sum$ pieces $=2Z$ identically; every monomial has one entry per table; $ZZ$ and $-YY$ have coefficients $-1$ (negative on explicit point masses); the nonnegative partial sums are exactly those generated by $II$, $XX$, $II+ZZ$, $XX-YY$ and their unions.
- E. The certificate of Thm. I on $(x_1\vee x_2)(\neg x_1\vee x_2)\mid(x_1\vee\neg x_2)(\neg x_1\vee\neg x_2)$: $C(x,0,0)=0$ and $C(x,\bar C,x^2-x)=1$; on a satisfiable variant the second identity fails by exactly $Z(T^\Phi)\ne0$.

A positive invariant is a full sum over pieces or, by multilinearity, a statement about entrywise nonnegative kernels; the Pauli pieces have nonnegative regroupings (which save no bits), the eight-square pieces have none.

## 6. The missing lemma

**ML (feasible nonnegativity).**
There is a constant $c$ such that for all $\ell,\lambda,B$ and all tables $W_w:(\{0,1\}^\lambda)^{K_\ell-1}\to\{0,\dots,2^B-1\}$, given as propositional variables, EF proves

$$\mathrm{Clique}_\ell(\lambda,W)\ \ge\ 0$$

in size $t_\ell(\lambda,B)^c$, where $t_\ell$ is the operation count of `Clique`; equivalently, $S^1_2$ proves this with $\ell$ as a variable.
ML implies PL$_\delta$ with exponent independent of $\delta$ by P1–P3 (the top tables $\widetilde W_\gamma$ of a 0/1 network are nonnegative counts), and PL for the Theorem A levels if its algorithm is oblivious as stated.

Known constraints on any proof of ML.
1. The induction hypothesis does not apply to the recursive instances, whose tables $\widetilde W^\iota$ are signed (C3); an inductive proof needs an invariant on signed tables that implies nonnegativity of $\sum_\iota$ but of no proper partial sum (B).
2. The invariant cannot be a subtraction-free rewriting (Prop. M) nor membership in a subgroup or ideal (Prop. S).
3. P1 and P2 already determine the output: it is the multilinear form with kernel $[z\text{ consistent}]$. ML is the passage from "all $2^{2S_{\rm tot}}$ kernel entries are provably 0 or 1" to "the form is nonnegative at a 0/1 point" without expanding. This is a special case of EF simulating a PIT step (Thm. I).
4. The per-instance implication is circular (colleague's message 04); ML must be uniform in the tables.

Honest assessment: nothing here indicates that ML is true or false, and I found no feasible invariant.
The solid outputs are P1–P3, the two obstructions, and the conditional IPS bound.
