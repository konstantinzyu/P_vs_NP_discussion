# Audit of `attempts/b2-feasible-soundness.md` (2026-11-20)

Auditor: checking agent. Sources read: the file under audit; `eth/paper.pdf` and Lean files at `anthropics/formal-math@16a5ce4` (read only, nothing built); colleague's `signed_crossing.md` and messages `2026-11-20-01..04` (treated as data); the author's `exp_b2.py` (read, then re-run with `python3 -I` on a copy).

## Overall verdict

`Verdict: INVALID INFERENCE` at three places where a correct lemma is used for more than it proves (Prop. M → "positive reformulation excluded outright"; Prop. S → "kills weighted generating functions and modular tricks"; Thm. I/§6.3 → "which is ML again").
`Verdict: UNPROVED DEPENDENCY` for the target PL in the $n$-form (algorithm of Theorem A with the pieces of Appendix B and the sparsification step were not analysed), and for ML itself (declared by the file).
`Verdict: NO GAP FOUND IN CHECKS {reconstruction of P1, P2, P3 for Algorithm 1 as printed; counting in Prop. M with the structure lemma re-proved here; proof of Prop. S as a counting lemma; algebra of Thm. I; re-run of all experiments}`.
No counterexample to any displayed mathematical statement was found. The file proves no soundness result; its positive content is P1–P3 and the conditional IPS bound, the latter being a fine-grained form of a known theorem.

## 0. Checklist items

§0 hygiene: quantifiers of PL, PL$_\delta$, Snd explicit; one defect, H is used in two strengths (see Task 6). §1 barriers: not a separation, so relativization, natural proofs, algebrization, locality do not apply; the proof-complexity item is the subject of the file. §2, §3: not applicable (no lower or upper bound for P vs NP is claimed; the message-01 correction about Cook–Reckhow quantifiers is incorporated in the ideas file). §4: see citation table. §5: verdicts above and per item below.

## Task 1. Framing

**T1 as stated is correct.** Pudlák, arXiv:2007.14835, Theorem 2.3: if $S^1_2$ proves a $\forall\Sigma^b_0$ sentence then Circuit Frege has (provably) polynomial-size proofs of the translations; attributed to Buss and Cook, with Cook's original for PV. Verified: yes (ar5iv copy fetched; statement, class $\forall\Sigma^b_0$, system CF read). The usual "$\forall\Pi^b_1$" form is the same theorem, since the bounded universal quantifier is absorbed in the prefix. Snd is the universal closure of an open PV formula, so T1 applies with size parameter $N=|w|$.

**Consequence "$S^1_2\vdash\mathrm{Snd}\Rightarrow$ PL" is valid** given H (the concrete record $w_0$ of an unsatisfiable $F_0$ is rejecting) and given that the algorithm formalised in Comp is the one of H. Two qualifications.

1. The file replaces the integer division of line 19 by exact dyadic arithmetic. Then Comp describes a modified algorithm $\mathcal A'$; H must be read for $\mathcal A'$. This is harmless in truth, but it is essential: with floor division P1 is false as a syntactic statement.
2. PL (bound in $n$) needs the sparsification step of line 2 (Lemma 4, and for $t(n)=2^{O(n\log\log n/\sqrt{\log n})}$ the $n$-dependent choice of $\varepsilon$ and the count-preserving sparsification of Appendix C, a proof sketch in the paper). One-sided soundness "if $a$ satisfies $\varphi$ then $a$ satisfies some listed $\Phi$" is not mentioned in the file. It is probably feasible (follow the branching tree along $a$), but it is an omitted step. PL$_\delta$ in $m$ does not need it.

**"Fixed $\delta$ is vacuous".** Correct in this sense: for fixed $\delta$, $2^n$ and even $2^{3m}$ are $N^{O_\delta(1)}$, so $S^1_2$ with parameter $N$ can speak about the full sum, and the resulting EF size $N^{O(1/\delta)}=2^{O(n)}$ is no better than truth tables. PL$_\delta$ itself (size $C_\delta2^{\delta m}$ for every $\delta$) is not vacuous. The non-vacuous target is: EF refutations of size $C_\delta\,2^{c\,\delta' m}$ with $c$ an absolute constant, where $2^{\delta' m}$ is the operation count; that is, proofs of size $t_\ell^{\,c}$ with $c$ independent of the level $\ell$.
The parenthesis "equivalently, the level $\ell$ is a variable of the theory" is wrong as an equivalence. A single $S^1_2$ proof with $\ell$ as a variable is sufficient, not necessary (non-uniform EF proofs, or one proof per $\ell$ with bounded translation degree, also suffice). Same remark for "equivalently" in ML.

**Mismatch in H.** H is stated for "Algorithm 1 with the levels of Theorem A" and $t(n)=2^{O(n\log\log n/\sqrt{\log n})}$. In the paper this bound for fixed $k$ is Theorem A(c) with the pieces of Appendix B ($\alpha'=\tfrac12$); with the pieces of Lemma 2 one gets $(\log n)^{0.125}$. The file does not say which pieces. With Appendix B the constant $d$ of Definition 7 is not a power of 2 (the paper has $\sum_sA_s=h!\,[x=v][y=u]$), so "$\mathbb Z[\tfrac12]$" must be $\mathbb Z[\tfrac1d]$ or $\mathbb Q$.

## Task 2. P1 against the paper

Checked in the paper text, for Algorithm 1 as printed.

- Line 10: "Being good depends only on the numbers $c_{a,b}$" (proof of Lemma 1); first good grouping in a fixed enumeration. Table-independent.
- Line 11: $L=\max\{1,\lfloor(U+gP/K)/K^2\rfloor\}$, blocks in any fixed order. Table-independent. Each term of (26) contains exactly one entry of each $W_a$, $a\in G_\gamma$.
- Line 16–18: $\iota$ ranges over all functions $R\to\{0,\dots,t\}$; row or column is chosen by comparing $U_{\rm row},U_{\rm col}$, functions of $(\iota,\lambda,g)$. No pruning, no early exit, no dependence on values. The tie rule is unspecified but table-independent.
- A row-network table is a product of $g$ node-table entries, one per node of the row, times indicators. So every grouped table is multilinear, one entry per original node table. P1 follows by induction on $\ell$.
- Line 14: full enumeration.
- The bound $B$ is an input, but it affects word lengths only, not the circuit.
- Division: once per call of `Clique`, in line 19, after the sum over $\iota$, by the constant $2^{t|R|}$ (in Theorem A by $d^{|R|}$). It is a linear map over $\mathbb Z[\tfrac1d]$, so additivity is preserved provided the arithmetic is exact rational arithmetic (qualification 1 of Task 1).

So the output of `Clique`$_\ell$ and of `Network` is a set-multilinear polynomial over $\mathbb Z[\tfrac12]$ in the table entries, computed by a circuit of size at most the operation count. `Verdict P1: NO GAP FOUND IN CHECKS {Algorithm 1, Lemma 1, Prop. 3 read line by line}`.

Theorem A: Lemma 8 again selects "the first such grouping among all $K^g$" by $c_{a,b}$ and $P$ only, and the pieces depend on $\lambda$ only; I found no table dependence in Lemma 8 and Theorem A(b). Not checked: Theorem A(c),(d) assembly. **Appendix D is adaptive**: "while $X(\Lambda)>0$, replace $\Lambda$ by the list with the smallest $\Upsilon$", where $X(\Lambda)$ is a computed network value, and it works modulo $2^{n+1}$ with signed inclusion–exclusion tables. P1–P3 do not apply to Theorem D. This does not affect 3-CNF with fixed $k$ via Theorem A(c), but the file should say that Theorem D is excluded for a reason, not merely "not analysed".

The claim "$\Pi^b_1$-LIND of length $\ell$ in $S^1_2$" is acceptable. The formal derivation is not written (the file says so).

## Task 3. P2 and P3

**P2 reconstructed.** For product tables, in the row network of $\iota$ every string $z_w(w')$ occurs in exactly one factor. After grouping, pairs of rows inside a group contribute scalars (straight inner products and $a_{q,\iota(q)}$), pairs leaving the group contribute functions of disjoint blocks of $\Theta(\gamma')$. Hence $\widetilde W^\iota_\gamma$ is a product table, and $\langle H_{\gamma,\gamma'},H_{\gamma',\gamma}\rangle$ factorises block by block by the factorisation property (23). Distributivity over $\iota$ and Lemma 2(a) finish. Correct. Objects have size $\le\mathrm{poly}(t)$.

**"(α) settled" is too strong.** P2 proves that the signed pieces sum to the delta on product tables only. On general tables the same statement is the lift through a boundary table, which §4(i) of the file itself declares infeasible. Correct wording: (α) settled on product tables.

**P3 reconstructed.** The decomposition is of the $g$ node tables of the cluster network of $\Phi$ (§6 of the paper), not of the variables: $W_j=\delta_j+(W_j-\delta_j)$, telescoped by P1 in $g$ steps. $W_j-\delta_j$ is 0/1 exactly when $a$ satisfies the clauses of cluster $j$ (in-cluster tests hold automatically for the restriction of an assignment). The siblings $G_j(a)$ have the same $S_a$, $\Psi_{a,b}$, $c_{a,b}$, hence the same grouping, the same $L$ and the same circuit; they are instances of the same shape. They are not networks of formulas, which P1 does not require. One bridging step is implicit: the point masses $\delta_1,\dots,\delta_g$ give, after Lemma 1 grouping, a product (indeed point-mass) clique table, so P2 yields $\mathrm{out}=1$. Correct. `Verdict P2, P3: NO GAP FOUND IN CHECKS {reconstruction}`; remaining risk: the $S^1_2$ formalisation is unwritten; P3 is not tested by the script (the script tests one rectangle, $K=4$, without the grouping of Lemma 1).

## Task 4. Prop. M

**The lower bound.** The structure lemma in the degree-balanced form was not located at a primary source. What I verified: Srinivasan, arXiv:1903.01630, Lemma 5, quoting Raz–Yehudayoff (JCSS 2011, Lemma 3.3), gives $P=\sum_{i\le s+1}g_ih_i$ with a balance condition on the number of *variables* ($n/3\le|Y|,|Z|\le 2n/3$). Verified: yes (fetched). That form does **not** suffice here: a variable-balanced pair may have $|A|=1$, which loses only $2^{\lambda(K-1)}$.
I therefore re-proved the degree form. In a monotone circuit for a homogeneous $f$ of degree $d$ all gates are homogeneous; descending along the larger-degree child gives a gate $v$ with $d/3<\deg v\le 2d/3$; $f=f_v\cdot(h_1+h_2f_v)+f|_{v=0}$ with monotone homogeneous factors, and $f|_{v=0}$ has a circuit with one gate fewer. Induction gives the lemma as the file states it. The counting (fixed node set $A$, constant cross strings, $|A|(K-|A|)\ge 2K^2/9$) is correct. `Verdict: NO GAP FOUND IN CHECKS {lemma re-proved, counting}`; the attribution "Hyafil, Valiant, Jerrum–Snir, Raz–Yehudayoff" stays unverified.

Komarath–Pandey–Rahul, arXiv:2011.04778 (arXiv title "Graph Homomorphism Polynomials: Algorithms and Complexity"): monotone circuit complexity of the homomorphism polynomial of a pattern $H$ is $\Theta(n^{\mathrm{tw}(H)+1})$. Verified: yes (abstract page fetched). The clique polynomial of the paper has variables indexed by a node and the strings on all its incident edges; it is not a homomorphism polynomial in their sense, and the file rightly does not use it. The paper itself cites Austrin–Kaski–Kubjas for a lower bound in the one-contraction-tree model and says the algorithm lies outside it "because it expands the sum into a signed sum"; this is consistent with Prop. M. Not verified: [AKK22].

**The use is an INVALID INFERENCE.**
(a) A lower bound for monotone circuits *computing* $Z$ is not a lower bound on EF proofs of $Z\ge0$. The file does not state the latter, but it writes "A positive reformulation is excluded outright" and "no subtraction-free certificate of size poly($t$) exists". Only this is proved: there is no monotone $\{+,\times\}$ circuit $M$ of size $<2^{(2/9)K^2\lambda}$ with $M\equiv Z$. Not excluded: subtraction-free circuits with division (identities $Z\cdot Q=P$ with $P,Q$ monotone), certificates of Positivstellensatz type, inequalities $Z\ge M\ge0$, or a monotone $M$ agreeing with $Z$ only on the relevant inputs.
(b) "once $e<2/9$" should read "once $c\,e<2/9$" for certificates of size $t^c$.

## Task 5. Prop. S

The proof is correct and trivial: if two subset sums agree, some $\omega(a)$ is an integer combination of the others. So it is a theorem. As an obstruction it is a heuristic, for three reasons.

1. **Encoding.** The conclusion is $|R|\ge2^{2^n}$. "Some element needs $2^n$ bits" holds for a fixed binary encoding, not for succinct representations. Example satisfying every hypothesis with small objects: $R=$ functions $\{0,1\}^n\to\mathbb F_3$ (or $\mathbb Q[x]$), $\omega(a')=[\,\cdot=a']$, $J_a=\ker(\mathrm{ev}_a)$, an ideal. Each element used is a circuit in the symbolic $a$ of size poly($t$), and pointwise the values lie in $\mathbb F_3$. This is exactly the weighting of Thm. I. It does isolate $F(a)$ in a "small" ring pointwise. What fails is different: the concrete run no longer certifies $\mathrm{out}=0$ in $R$; that is a PIT/tautology statement. The honest dichotomy is "explicit elements, then $\ge2^n$ bits; succinct elements, then equality to zero is the hard step". Prop. S proves only the first horn.
2. **Hypothesis.** The need is an additively closed set containing the $g$ sibling *values* and not $-\omega(a)$. Prop. S assumes membership of every individual $\omega(a')$. This is forced only if $J_a$ is independent of $\Phi$ (argument not in the file). $\Phi$-dependent invariants are not covered.
3. Monoids (cones) escape, as the file says.

`Verdict: NO GAP` in the lemma; `INVALID INFERENCE` at "kills the weighted generating function and the modular tricks" and at "PROVED obstruction … fewer than $2^n$ bits". No counterexample to the lemma exists; the function-ring example is a counterexample to its intended reading.

## Task 6. Thm. I

Grochow–Pitassi Definition 1.1 ($C(x,\vec0)=0$, $C(x,F_1,\dots,F_m)=1$) and Theorem 1.4 (PIT axioms with short EF proofs imply EF p-simulates IPS). Verified: yes (author copy of the journal version, `cs.toronto.edu/~toni/Papers/jacm-gp.pdf`). Volume and issue: not verified (the copy carries a placeholder). Definition 5.1: not seen.

**Algebra re-derived.** With $T^\Phi_j+D'_j|_{y=\bar C,\,w=x^2-x}=U^{\bar C}_j$ entrywise, multilinearity gives the telescoping sum $A(U^{\bar C})-A(T^\Phi)$; $A(U^0)=\prod_i(x_i^{d_i}+(1-x_i)^{d_i})$; hence $C(x,\bar C,x^2-x)=1-Z(T^\Phi)(x)$, and $C(x,0,0)=0$ since $D'_j$ is a multiple of the $w_i$. $Z(T^\Phi)\equiv0$ iff $\Phi$ is unsatisfiable. The certificate is over $\mathbb Q$ (needs $\tfrac1d$), the $F_i$ are the clause polynomials and $x_i^2-x_i$. Correct. Defects:

- The hypothesis is not H. Thm. I needs $A\equiv Z$ as polynomials in the table entries (correctness for all integer tables, which is what Lemma 1 and Prop. 3 state). Correctness of the counts on formulas does not give this. Call it H$_{\rm arith}$.
- $U^y_j$ and $U^0_j$ must carry the in-cluster test indicator; the text omits it (the script enforces consistency inside $Z$).
- Size is $O(g\,s\cdot\mathrm{poly}(m))$, not $O(gs)+\mathrm{poly}(m)$, since each of up to $s$ table entries is its own subcircuit. Immaterial for $2^{\delta m}$.
- Toy check E uses a brute-force $Z$, not the algorithm's circuit; it tests the algebra only.

**Triviality and novelty.** Every unsatisfiable CNF has an IPS certificate of size $2^n\mathrm{poly}(n)$ (Grochow–Pitassi, Lemma 3.2 of the arXiv version, verified by fetch: the Hilbert-like certificate $\sum_ic_i\sum_e[e\text{ falsifies }\kappa_i,\text{ satisfies earlier}]\prod b(e_j,x_j)$). So only the exponent is at stake. A Boolean $2^{\delta m}$-time decision algorithm does not give anything; what is used is an arithmetic circuit for the weighted sum with formal weights. That such circuits give IPS certificates is the content of Grochow–Pitassi Theorem 1.2 (journal numbering; Theorem 3.1 in arXiv v1), "IPS lower bounds imply VNP $\ne$ VP", proved through that same sum over assignments. Thm. I is its fine-grained form with the exponent preserved. "New positive statement" should be "exponent-preserving version of Grochow–Pitassi Theorem 1.2"; the file cites the paper but not this theorem. `Verdict: NO GAP FOUND IN CHECKS {algebra, toy run}`; MISQUOTED as to novelty and hypothesis.
- "EF simulation needs the PIT step, which is ML again" and §6.3 "ML is a special case of EF simulating a PIT step": no implication between ML and the PIT axioms is proved in either direction. INVALID INFERENCE (unsupported identification).
- "PC and Nullstellensatz excluded by $2^{\Omega(n)}$ bounds on random 3-CNF": cited from memory in the ideas file; not verified here.

## Task 7. Experiment

Re-run of a copy with `python3 -I`, 72 s; output identical to `exp_b2.out`.
A: identity at all 4096 settings; pairs $\{(0,0),(1,1),(1,-1),(-1,1)\}$; ranks $8,64,64$ and $64,8,64$. Confirmed.
B: only $\emptyset$ and the full set for $t=1,\dots,4$. Confirmed; the general argument (span of $(1-T)^j(1+T)^{t-j}$, $j\ge1$, is the kernel of evaluation at $T=1$; both signs occur for $j\ge1$) is correct.
C: 20 trials; additivity; **37 of 300** with a negative piece, minimum $-2$; negative merged-row entries in 300 of 300; point-mass cases as stated; product formula. Confirmed. The count 37 is seed-specific (seed 1, two mixed distributions).
D: sum $=2Z$; set-multilinear; $ZZ$, $-YY$ have coefficient $-1$; the eight nonnegative partial sums are the unions of $II$, $XX$, $II+ZZ$, $XX-YY$. Confirmed.
E: as stated.

## Citations

| Item | Verified |
|---|---|
| Pudlák arXiv:2007.14835 Thm 2.3 | yes (ar5iv) |
| Pudlák Thm 4.1 / Krajíček–Pudlák 1990 as source of T2 | no (page truncated); T2 is not used |
| Cook STOC 1975; Krajíček–Pudlák 1990 | bibliographic records exist (dblp search hits), pages not opened |
| Buss 1986; KP 1989; Krajíček 1995; Cook–Krajíček 2007 | not re-verified; not used in an inference |
| Grochow–Pitassi Def. 1.1, Thm 1.2, Thm 1.4, Lemma 3.2 | yes (author copy and arXiv) |
| Atserias–Tzameret arXiv:2411.07966 | yes (abstract: Schwartz–Zippel in $S^1_2$; hitting sets in $S^1_2+\mathrm{dWPHP(PV)}$) |
| Komarath–Pandey–Rahul arXiv:2011.04778 | yes (abstract) |
| Degree-balanced structure lemma | no primary source found; re-proved above |
| Lean names and lines in §2 | yes (grep at 16a5ce4) |

## The missing lemma, restated

Let $\mathcal A'$ be Algorithm 1 with exact arithmetic in $\mathbb Z[\tfrac1d]$, and $t_\ell(\lambda,B)$ its operation count for `Clique`$_\ell$.

**ML.** There is an absolute constant $c$ such that for all $\ell\ge0$, $\lambda,B\ge1$, the propositional formula
$$\Bigl[\textstyle\bigwedge_{w,z}0\le W_w(z)<2^B\Bigr]\ \rightarrow\ \mathrm{Clique}_\ell(\lambda,W)\ge0,$$
in the bits of the explicit tables $W_w:(\{0,1\}^\lambda)^{K_\ell-1}\to\mathbb Z$, with `Clique`$_\ell$ the Boolean circuit of $\mathcal A'$, has an EF proof of size $t_\ell(\lambda,B)^c$.

Sufficient: $S^1_2$ proves the corresponding $\forall\Sigma^b_0$ sentence with $\ell$ as a variable and all tables given explicitly.
Used form, weaker: for the tables $\widetilde W_\gamma$ produced by Lemma 1 from $G_j(a)$, EF proves $\sum_{j\le g}\mathrm{out}(G_j(a))\ne-1$.
ML implies PL$_\delta$ (bound in $m$, exponent $c\delta'$) through P1–P3. It implies PL in $n$ only together with (i) feasible one-sided soundness of the sparsification step, (ii) P1–P3 for the algorithm of Theorem A(c) with the pieces of Appendix B over $\mathbb Z[\tfrac1d]$; neither is in the file. ML is true under H$_{\rm arith}$; nothing in the file bears on whether it has short EF proofs.

## Corrections requested

1. State H$_{\rm arith}$ separately from H; state the pieces and the ring; restrict PL to what P1–P3 cover, or add the sparsification step.
2. Replace "(α) settled" by "settled on product tables".
3. Prop. M: delete "excluded outright"; state exactly the excluded certificate class; $ce<2/9$.
4. Prop. S: downgrade to a lemma with the dichotomy of Task 5; remove "kills".
5. Thm. I: attribute to Grochow–Pitassi Theorem 1.2 as a fine-grained variant; fix the size and the test indicator; remove "which is ML again" or prove an implication.
6. Remove both "equivalently".
