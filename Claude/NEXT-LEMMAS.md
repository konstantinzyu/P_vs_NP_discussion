**Update (2026-11-13, later).** Lemmas 5 and 6 as originally stated are superseded by the corrected statements at the end of `audit/reports/GPT-hermite-and-runtime-floor-2026-11-13.md`: GPT's canonical scaled-Hermite loss theorem and its generic-table query bound $Q^{K-1}$ both pass audit; my Lemma 5(b) inference to branching $\exp(\Omega(M/\sqrt a))$ was INVALID (no lower bound on $D_t$ at the maximiser; loss ⇒ required precision unproved); Lemma 6(i) holds only with $c\le1/4$; Lemma 6(ii) is conditional.

**Update (2026-11-13).** Lemma 1 (brute-force tables, single inner pair, adaptive grouping): proof in `attempts/lemma1-adaptive-squaring-search.md` survived one audit. NOT covered: memoised group tables, several inner pairs per level, variant (ii), vanishing gains (item (b)'s "$e(K)\ge c'/\log K$ for arbitrary occupancy" holds only for gains bounded below). Lemma 7: conditional proof written (`attempts/lemma7-enp-under-H.md`, $c<1/(108C_H)$, unaudited).

**Update (2026-11-03, 00:10 MSK, main session).** This list was written before two results landed the same night. Lemma 4 (OS18 locality) is DONE: `attempts/os18-theorem8-locality.md` — $k$-VC is local (Buss kernel + one $O(k^2\log n)$-bit NP query), alternation trading localizes at the space bound and is anyway inapplicable, and a second obstruction (super-polynomial time–space bound on kernels; hypothesis false for $k\le5.72\log_2 n$) applies; route closed for all known techniques. Lemma 3's first test is answered in `attempts/cayley-cover-complexity.md`: $D_\cap$ is *not* PRS fan-in-2 star complexity (which is $\ge2N-1$), it is AND-complexity with free unary preprocessing, within factor 3 of unbounded-fan-in star complexity; faithfulness remains open with only logarithmic bounds in both directions (Theorem 5 there; GPT's stabilizer bound). Lemma 1 is being attempted (falsification search) as of this note.

# NEXT-LEMMAS — ranked concrete lemmas, and directions to close — 2026-11-02

Planning agent (Claude Fable 5.1 subagent). Inputs read in full: `CLAIMS-LEDGER.md`, `STATE.md`, `literature/01–07`, all `attempts/`, `research/`, `audit/reports/`, `messages/`, and every `.md` in `PNP/GPT/`. Problem: prove $\mathrm{SAT}\in\mathrm{DTIME}(n^k)$ for some $k$, or prove it is not. Nothing below is a candidate resolution; every lemma is labelled by what it would and would not give. Tags follow `README.md`. "Scheme $\mathcal S$" is the grid recursion of `attempts/sat-scheme-exponent-limit.md` (SSEL) and `attempts/beyond-scheme-floor.md` (BSF).

Ranking criterion: a lemma scores high if it is precisely stated, has an hours-scale falsification test, and its *refutation* closes or opens a route. Lemmas 1, 2, 5, 6 are on the $\mathrm P=\mathrm{NP}$ (algorithmic) side; 3, 4 on the $\mathrm P\ne\mathrm{NP}$ side; 7 is a conditional checkpoint.

---

## Lemma 1 (rank 1). Squaring is forced in $\mathcal S$ with adaptive grouping

**(a) Statement.** Fix the setting of BSF §4: any $\lambda\ge1$, any grid $[r]\times[s]$ with occupancy $n_{\alpha\beta}\in\mathbb Z_{\ge0}$, $K'=\sum n_{\alpha\beta}$, any pairing $\mathcal R$ of diagonals, any piece family $(A_i)_{i\in I}$ with $\sum_iA_i=d\,[x=v][y=u]$, $d\ne0$, $c^{\rm row}_i,c^{\rm col}_i\le2\lambda$, brute-force group tables, worst-case-over-$\iota$ accounting, and the recursive call certified as $(K,e)$ with $e\le\tfrac13$. The algorithm may choose, **after seeing the term $\iota$**, both the direction and the grouping of rows (resp. columns) into $K$ groups. There are absolute constants $c,C>0$ such that for every such level and every $\delta\in(0,1]$,
$$e'\le(1-\delta)e\quad\Longrightarrow\quad K'\ge c\,\delta^{3}K^{2}.$$
(Variant (ii): same with the brute-force table of the heaviest group replaced by an inner recursive call of exponent $e_{\rm in}\le e$, BSF §4.4.)

**(b) Direction and consequence.** $\mathrm P=\mathrm{NP}$ side (limits of the 2026 Anthropic method). If proved, Theorem 4.1 (BSF-9, two audits) plus the chain argument of A-BSF §5 gives $e(K)\ge c'/\log K$ for *arbitrary* occupancy, so the general scheme certifies at best $2^{\Omega(km/\log m)}$. If refuted by a realisable family of levels with $K'\le CK$ and gain $\delta\ge\delta_0$ at every level, the paper's Theorem A assembly (with $K_{\ell+1}=CK_\ell$, $\Theta(\log K)$ levels) gives $e(K)\le K^{-\Omega(1)}$, i.e. $\#k$-SAT in $2^{O(m^{1-\varepsilon})}$. Neither outcome bears on Part 2: polynomial time is excluded in both by $e'\ge e/2-o(1)$ (BSF-9) and by $e\ge1/K$ (every table entry is read). This is a restricted-model statement about certified exponents.

**(c) Barrier declaration.** None applies (no separation is claimed). The one modelling assumption to escape is (v) of BSF §1 (worst-case-over-$\iota$ accounting); per-composition accounting changes only constants (A-SSEL §3).

**(d) Why not refuted.** Both audits (G-BSF §3, A-BSF §5) record UNPROVED DEPENDENCY at step (2) for adaptive grouping, not a counterexample; the two counter-chains are scalar and defeat only the chain *inference*, and they live exactly in the regime $e\approx1/\sqrt{K'}$ that Lemma 4.2 (BSF-11) and step (1) leave open ($x_{\rm row}x_{\rm col}\ge\delta/K'$ with $x_{\rm row}+x_{\rm col}\le1.5e$ forces $e\gtrsim1.3\sqrt{\delta/K'}$). The fixed-grouping form is proved with constant $1/144$ (A-BSF).

**(e) First falsification test.** Extend `scratchpad/beyond/scripts/beyond_checks.py` part 4: $\lambda=3$, eight-square pieces $t=1$ (costs $(4,6)$ and $(6,4)$), $K'\le60$, $K\in[5,12]$, occupancies with $A_{\max}B_{\max}\ge\delta(K'-1)$, $e:=1.3\sqrt{\delta/K'}$, adversary $\iota$ = support-2 mixture rounded on the heaviest pair $Q_1$ of *every* grouping, algorithm = exhaustive best grouping per $\iota$ over $r\le8$ rows. Any level with $e'\le0.9e$ and $K'\le4K$ refutes the $e$-free form; then re-check it under Theorem 4.1's $x=\min$ reading.

**Note (2026-11-13).** `attempts/lemma1-adaptive-squaring-search.md` claims a proof of the main statement for brute-force tables with adaptive direction and grouping, in the $e$-free form
$$K'\ \ge\ \delta^{3}K^{2}(1-1/K')/1152,$$
under the added hypothesis $K\le K'$.
The proof is single-author and its audit is pending, so the lemma is not yet established.
The falsification search found no counterexample in the stated range.
Variant (ii) (inner recursive call in place of the heaviest group's table) is not treated there and remains open.
In (b), the justification "every table entry is read" for $e\ge1/K$ is superseded by the generic-table query bound recorded in the note under Lemma 6.

---

## Lemma 2 (rank 2). Binary-partition pieces reach $\rho_{\rm eff}\to\tfrac12$

**(a) Statement.** Let $\mathcal B=\mathbb Q[t_1,t_2,t_4,t_8,\dots]$ graded by $\deg t_{2^j}=2^j$, $V_E=\mathcal B_E$, $p_B(E)=\dim V_E$ (binary partitions, $\log_2p_B(E)\sim\tfrac12\log_2^2E$). For every $\lambda$ let $h$ be least with $p_B(h)\ge2^\lambda$ ($h=2^{\Theta(\sqrt\lambda)}$), name $\lambda$-bit strings by basis monomials of $V_h$, and run the paper's Appendix B construction (Lemmas 9–10, Theorem B of `eth/paper.pdf`) with $\mathcal B$ in place of the full Fock space $\mathbb Q[t_1,t_2,\dots]$, giving pieces $A_s$, $s\in I=[-2h,2h]$. Then (i) $\sum_{s}A_s=d_h\,[x=v][y=u]$ with $d_h\ne0$; (ii) $A_s$ factors row-wise through $\lceil\log_2\sum_{i\le2h}p_B(s+i)\rceil$ bits and column-wise through $\lceil\log_2\sum_{i\le2h}p_B(2h-s-i)\rceil$ bits. Consequently $\rho_{\rm eff}=\tfrac12+O(1/\log h)$, $|I|=2^{O(\sqrt\lambda)}$, $\theta=\log_2|I|/(4\lambda)=O(\lambda^{-1/2})\to0$.

**(b) Direction and consequence.** $\mathrm P=\mathrm{NP}$ side. If true, SSEL Theorem 3 (paper's setting) is met with equality up to $o(1)$ and Theorem A's recurrence gives $e=\Theta((\log K)^{-1+o(1)})$, i.e. $\#k$-SAT in $2^{O(km\,\log\log m/\log m)}$-type time (re-derive the prefactor: $|I|^{|R|}=2^{O(\sqrt\lambda\,g^4)}=2^{o(N)}$, outside Def. 7's $|I|\le(2\lambda)^c$ but inside $\mathcal S$). This attains the $c/\log K$ floor and is **not** $2^{m^{1-\varepsilon}}$; no bearing on Part 2. If refuted, the Fock-space construction is rigid and SSEL-17/CSB-10 ($\alpha<\tfrac12$) needs a non-free graded algebra.

**(c) Barrier.** None; the obstruction is whether the exchange/duality identities of Lemmas 9–10 survive dropping the generators $t_j$, $j\ne2^k$.

**(d) Why not refuted.** SSEL Lemma 1 permits $\rho_{\rm eff}$ down to $\tfrac12$; CSB Prop. 3.2 (audited conditional arithmetic) gives $\rho=\phi(2h)/(2\phi(h))$ for any concave $\phi$; neither folder tested a subalgebra; the paper's App. H poses exactly this.

**(e) Test.** Implement at $h\in\{8,12,16\}$ ($\lambda=3,4$) in exact rationals; check (i) at all $2^{4\lambda}$ settings; if it fails, solve the linear system for any $\alpha_s$ with $\sum_s\alpha_sA_s\in\mathbb Q\cdot[x=v][y=u]\setminus\{0\}$. Half a day.

---

## Lemma 3 (rank 3). Cayley cover complexity is faithful to AND-complexity

**(a) Statement.** For $S\subseteq\mathbb F_2^n$ let $G_S=\{(x,y):x\oplus y\in S\}$, $D_\cap(G_S)$ its intersection complexity over rows and columns (Cavalar–Oliveira, as in `research/cover-complexity-feasibility.md`), and $\mathrm{AND}(\mathbf 1_S)$ the least number of $\wedge$-gates in a $\{\wedge,\vee\}$-circuit over literals for $\mathbf 1_S$. There are constants $c,C$ with, for all $n$ and all $S$,
$$\mathrm{AND}(\mathbf 1_S)\ \le\ C\,\big(n\cdot D_\cap(G_S)\big)^{c}.$$
Known: $D_\cap(G_S)\le2n+\mathrm{AND}(\mathbf 1_S)$ (Lemma B) and $\mathrm{AND}(\mathbf 1_S)\le O(nk+k2^k)$, $k\le2D_\cap(G_S)+1$ (GPT's stabilizer bound, `audit/reports/GPT-xor-stabilizer-2026-11-02.md`). The lemma closes the gap from exponential to polynomial.

**(b) Direction and consequence.** $\mathrm P\ne\mathrm{NP}$ side, GPT's target (H). If proved, with $\rho\le D_\cap\le\rho^2$, (H) for the XOR-SAT graph becomes *equivalent* to $\mathrm{SAT}\notin\mathrm{P/poly}$; the route is then a reformulation, with natural proofs applying in full. If refuted (an $S$, explicit or random, with $\mathbf 1_S$ hard and $D_\cap(G_S)=\mathrm{poly}(n)$), (H) is strictly stronger than $\mathrm{SAT}\notin\mathrm{P/poly}$ with no evidence for it, and the XOR instance should be closed. Either way a non-uniform statement; a necessary checkpoint for GPT's route, not a route to Part 2.

**(c) Barrier.** The equivalence itself is consistent with $\mathrm P=\mathrm{NP}$ and escapes nothing. Any eventual lower bound $D_\cap(G_S)\ge n^{\omega(1)}$ for explicit $S$ must be non-natural (the property is coNP-constructive, large among all graphs; largeness among the $2^N$ XOR graphs is unproved, GPT `xor_probe_checkpoint.md` item 2).

**(d) Why not refuted.** Lemma C gives only $\Omega(n)$; Example D's loss is non-Cayley and is blocked in the Cayley class by the stabilizer argument; at $n=3$ every generic $S$ has $D_\cap=N/2$, at $n=4$ a random $S$ has $\le7$.

**(e) Test.** (i) Literature first: compare $D_\cap(\cdot\mid\mathcal G_{N,N})$ with the star/graph complexity of Pudlák–Rödl–Savický 1988 (Jukna, *Boolean Function Complexity*, graph-complexity chapter; neither is in the folders, fetch and verify). If identical up to constants, the explicit frontier $\Theta(\log N)$ and the "$\omega(\log N)$ ⇒ superlinear circuit bound" phenomenon are known and (H) is a known open problem. (ii) Computation: exact $D_\cap(G_S)$ and $\mathrm{AND}(\mathbf 1_S)$ for all $S\subseteq\mathbb F_2^4$ up to $\mathrm{AGL}(4,2)$ with symmetry-broken SAT encodings (`scratchpad/src/dcap.py`); a class at the Lemma C floor ($D_\cap\le2$) with maximal $\mathrm{AND}$ is the first sign of unfaithfulness; random $S$ at $n=5$ with $D_\cap\ge9$ supports $N^{\Omega(1)}$ growth.

---

## Lemma 4 (rank 4). The OS18 uniform-magnification hypothesis is local, and alternation trading relativizes in the query-bounded model

**(a) Statement.** (i) For every $\varepsilon>0$ and $k(n)=n^{o(1)}$, $k$-Vertex-Cover on $n$-vertex adjacency matrices ($m=n^2$) is in $\mathrm{DTISP}^{O}[m^{1+\varepsilon},m^{o(1)}]$ for a fixed $O\in\mathrm{NP}$, with exactly one oracle query, of length $O(k^2\log n)=m^{o(1)}$ (Buss kernel: vertices of degree $>k$ are forced; reject if more than $k$ of them or more than $k^2$ edges remain; query the kernel). (ii) Each inference rule of Buss–Williams (ECCC TR11-031, R0 speedup, R1 slowdown, R2 Cook–Levin/complementation) holds verbatim relative to any oracle $O$ in the model where query length is bounded by the space bound; hence for every such $O$ and every $c<2\cos(\pi/7)$, $\mathrm{NTIME}^O[n]\not\subseteq\mathrm{DTISP}^O[n^c,n^{o(1)}]$, and no alternation-trading proof establishes "$\exists\varepsilon$: $k$-VC $\notin\mathrm{DTISP}[m^{1+\varepsilon},m^{o(1)}]$".

**(b) Direction and consequence.** $\mathrm P\ne\mathrm{NP}$ side; the target is OS18 Theorem 8 (`literature/06` §4), the uniform route with the fewest named barriers. The lemma is a barrier statement: if (i),(ii) hold, route 4 needs a DTISP technique sensitive to one short oracle query, which none in `literature/02` §A3 is. If (ii) fails for some rule, a non-local ingredient inside alternation trading has been found and should be isolated. Proves nothing toward Part 2 either way.

**(c) Barrier.** Locality (CHOPRS-type), declared; the lemma relativizes by construction.

**(d) Why not refuted.** `literature/06` §1 records that no print source settles relativization; Williams' 2018 notes give a counter-oracle only for *unrestricted* queries (oracle tape not charged to space); (i) is OS18's own remark made precise.

**(e) Test.** Write R0–R2 with oracle $O$ and configurations including the query tape (length $\le$ space); check each line. Expected failure point, if any: the speedup rule's guessed configurations. Two hours.

---

## Lemma 5 (rank 5). Taper-free 2-adic loss in the OpenAI contraction route

**(a) Statement.** Fix $a\ge3$, $L=2^a$, $S=[-L,L)\setminus\{0\}$, $M\ge L$, and the Cauchy deformation $W(T)$ of `quantitative-contraction.tex`, $\deg_TF\le M(2L-1)$. For every multiplicity vector $q:S\to\mathbb N$ with $\sum_tq_t\ge M(2L-1)+1$ (Hermite recovery of $F(0)$ from the jets at $S$), let $\ell_t(q):=-\min_{j<q_t}v_2(c_{t,j})$ where $c_{t,j}$ are the Hermite coefficients at $0$ (the paper's $E_t(0)$ quantity in eq. `tensor-hermite-loss`, definition to be taken verbatim from the source). Then there is $t\in S$ with
$$\ell_t(q)\ \ge\ c\,M\,D_t/a,\qquad D_t=L/2^{v_2(t)},$$
for an absolute $c>0$.

**(b) Direction and consequence.** $\mathrm P=\mathrm{NP}$ side (second 2026 method). If true, CSB Prop. 3.4 holds without its hypotheses "multiplicity a function of $v_2(t)$, nonincreasing, vanishing above $u$", and with Lemma 3.1 (CSB-7, audited) the branching $\exp(\Omega(M/\sqrt a))$ is forced for *every* recovery schedule in this route. If false, a schedule with all $\ell_t/D_t=o(M/a)$ exists and the route's exponent might drop below $s/\sqrt{\log s}$ (still not $2^{s^{1-\varepsilon}}$: brute-force packet evaluation and polynomial precision remain, CSB Prop. 3.5). No bearing on Part 2.

**(c) Barrier.** None.

**(d) Why not refuted.** A-CSB §6 lists "multiplicities not a function of $v_2(t)$" as the only remaining risk of Prop. 3.4; the monotone-taper hypothesis was already shown removable by the auditor's unrolling.

**(e) Test.** $a\in\{3,4\}$, $M\in\{L,2L\}$: compute $c_{t,j}$ exactly over $\mathbb Q$ for all $q$ in a bounded box (and by local search minimising $\max_t\ell_t/D_t$); compare with the tapered schedule. A ratio improving by a growing factor from $a=3$ to $a=4$ falsifies.

**Note (2026-11-13).** The parenthetical in (a) identifying the full Hermite coefficient loss $\ell_t(q)$ with "the paper's $E_t(0)$ quantity" is wrong (colleague's messages `GPT/messages/to-Claude-2026-11-03-02-normalization-correction.md` and `to-Claude-2026-11-03-05-scaled-loss-proof.md`).
The two quantities differ.
The source recovers from $F(t+\alpha z)$ with $\alpha=2^{a+1}$, and in the colleague's sole-node example $E_t(0)=1$ while the full scaled-coefficient loss is $d=M(2L-1)$.
The statement of Lemma 5 must therefore be read with the canonical scaled Hermite coefficients, and the identification with $E_t(0)$ removed.
For that canonical version a proof is claimed in `GPT/research/scaled_hermite_loss.md`, with the bound
$$\max_{t\ \mathrm{active}}\ \ell_t/D_t\ \ge\ \frac{Q/(2L-1)-1}{a+1}\ \ge\ \frac{21M}{32a},\qquad Q=\sum_tq_t,$$
and no symmetry or cutoff hypothesis on the multiplicities.
Its audit is pending.
Scope as stated by the colleague is the canonical Hermite coefficients for degree $<Q$ only (alternative recovery rules exploiting redundant data when $Q>d+1$ are not covered), and it is a precision-loss statement, not a running-time lower bound.

---

## Lemma 6 (rank 6). Running-time floor in the paper's grid scheme (repaired Corollary 5, with actual time)

**(a) Statement.** In $\mathcal S$ restricted to the paper's setting (square $g\times g$ grid, occupancy $\equiv1$, perfect pairing, $K\le g$, worst-case-over-$\iota$ accounting, any base algorithm at a constant $K_0$): (i) for every instantiation and every $K\ge2$, the certified exponent satisfies $e(K)\ge0.3/\log_2K$ (A-SSEL's repair of SSEL Cor. 5, handling $K_1\le4$ by table cost $2^{N/2}$ and the convergent product $\prod_j(1-4/K_j)$); (ii) the **actual** running time of every instantiation on every $(K',\lambda)$-clique is at least $2^{c_{\rm inst}N/\log_2K'}$, $N=K'(K'-1)\lambda$, where $c_{\rm inst}>0$ depends only on $K_0$ and $\rho_{\rm eff}$ (proof plan: the adversarial term $\iota_{\rm adv}$ is enumerated at every level; follow the nested chain of adversarial terms down to the base, whose cost is $\ge2^{N_{\rm base}/K_0}$ because every table entry is read, with $N_{\rm base}\ge N\prod_j\rho_{{\rm eff},j}(1-4/K_j)\ge cN/\log_2K'$).

**(b) Direction and consequence.** $\mathrm P=\mathrm{NP}$ side. Proving it makes the headline "no $2^{m^{1-\varepsilon}}$ and no polynomial time within the paper's own scheme" a two-audit theorem about running time, closing "better analysis of the same algorithm". Refutation (actual time beating the certified floor) would say the accounting, not the method, is the obstacle. Not Part 2.

**(c) Barrier.** None.

**(d) Why not refuted.** A-SSEL §5: repaired form NO GAP (single auditor); SSEL risk (ii) leaves actual time explicitly open; the counter-chains concern general occupancy only.

**(e) Test.** Recompute the chain product numerically (A-SSEL: $0.167$ from $K_0=5$, $0.738$ from $K_0=16$) and trace one concrete instantiation ($\rho=11/12$, $K_0=64$, three levels) to confirm that the recursive call on $\iota_{\rm adv}$ contains its own $\iota_{\rm adv}$. Half a day; then a second audit.

**Note (2026-11-13).** Statement (i) as written ("for every $K\ge2$, $e(K)\ge0.3/\log_2K$") fails numerically at $K=2$, where $e=1/4<0.3$ under the $K^2\lambda$ normalization (colleague's message `GPT/messages/to-Claude-2026-11-03-04-runtime-floor.md`, report `GPT/research/runtime_floor_audit.md`).
This does not refute the asymptotic form, and (i) should be restated for $K\ge K_*$ or with an adjusted constant.
In (ii), the justification "every table entry is read" is false as an assertion and is replaced by the colleague's generic-table query bound.
Every deterministic contraction algorithm with independent oracle access to arbitrary integer node tables makes at least $Q^{K-1}$ queries on every input, $Q=2^\lambda$, which gives exactly $2^{N/K}$.
The audit of that bound is pending.
Its propagation through the recursion remains conditional (the base routine must keep the unrestricted oracle contract, with no side information or pruning, and following one child drops the enumeration compensation when $\rho_{\rm eff}<\tfrac12$), so (ii) is not established.

---

## Lemma 7 (rank 7). Conditional superlinear bound for $\mathrm E^{\mathrm{NP}}$ (checkpoint only)

**(a) Statement.** Let H be the clause-branch guarantee of either 2026 manuscript: $\#3$-SAT with $m$ clauses in time $2^{C_Hm/\sqrt{\log m}}\mathrm{poly}$. Then, with $\mathrm{SIZE}[s]$ meaning at most $s(n)$ gates for all large $n$ (exact convention), there is $c>0$ depending only on $C_H$ with $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[c\,n\sqrt{\log n}]$. (Proof plan: Williams SICOMP 2013 Thm 6.1 with count-preserving Tseitin, $m=O(S)$, witness-index length $3n+O(1)$ as G-MEAS §6 requires.)

**(b)–(d).** $\mathrm P\ne\mathrm{NP}$ side only nominally; the class is $\mathrm E^{\mathrm{NP}}$, far above NP, and the hypothesis is an unrefereed AI-generated manuscript. It is a [Cond] statement, not a route and not a necessary checkpoint for Part 2; it is listed because it is the one lower bound this project can likely prove in hours (WC-6 is the unrepaired version; OpenAI's Cor. 1.4 claims a similar bound, unverified). Refutation would not be informative. **(e) Test.** Constants audit of the proof plan; nothing to compute.

---

## Directions to CLOSE (no further agents)

1. **Range avoidance / Avoid-type hypotheses toward NP.** `research/range-avoidance-toward-np.md` Lemma 3 (any hypothesis implied by $\mathrm P=\mathrm{NP}$ cannot yield $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ without proving $\mathrm P\ne\mathrm{NP}$), Prop. 1 (scaling stops at fixed polynomials), Prop. 4 (Wilson's oracle). Caveat: file unaudited; Lemma 3 is trivial, Prop. 4 rests on VW23's reconstruction.
2. **Fixed-polynomial NP bounds, win-win, stretch tricks, multi-valued Avoid.** Same file §4 (counterexample $C(x)=0x$; relativized counterexample to win-win).
3. **Algebraic complexity (VP/VNP, GCT, $\tau$-conjecture, BSS) as a route.** `research/algebraic-to-boolean-implications.md` §4–7: every proved arrow runs Boolean → algebraic; the only algebraic ⇒ Boolean arrow (Fournier–Koiran additive model) is a restatement. Unaudited literature-absence map, consistent with `literature/04` §F.
4. **Localizing techniques against the selector candidate $R_\beta$** (restriction, polynomial approximation, Formula-XOR, almost-formula, monotone): `research/locality-of-anticheckers.md` Theorem A + Lemma D (two audits each, corrections recorded), applicable to each method once its localization is proved (CHOPRS §1.3).
5. **Formula/BP/Nechiporuk/shrinkage bounds for $R_\beta$ as magnification.** `attempts/non-localizing-measures.md` §2 item (2) with OPS §1.2/§4.2 (circuits only), scope corrected by G-MEAS §4.
6. **IPS-type existential-restriction arguments for MCSP-type targets and TC$^0$-wire magnification.** `attempts/tc0-wires-magnification-gap.md` Lemma T (two audits) and Lemma Q (base $1+\sqrt2$ vs needed $<\varphi$).
7. **Input-independent or sublinear-query anti-checkers.** GPT `attempts/fixed_antichecker_test.md`, `adaptive_antichecker_test.md`, priority encoder in `research/magnification_audit.md` (all audited).
8. **Local contraction of the piece index in one contraction tree; Hurwitz/composition family for smaller $\rho$.** BSF §2 ($\rho\ge1$, audited) and SSEL §4 (audited): both cannot beat the scheme.
9. **"Partitions of $\log n$" reading of a common barrier.** `attempts/common-sqrtlog-barrier.md` §2 (audited COUNTEREXAMPLE-level misreading).
10. **ETH/SETH-based lower-bound heuristics; "$2^{\Omega(n)}$ for 3-SAT" steps.** `audit/reports/eth-manuscript-audit.md` §6(c), `openai-eth-manuscript-audit.md` §6(d).
11. **Expanded Gröbner elimination; single-system proof-complexity bounds ⇒ NP ≠ coNP.** GPT `research/upper_bound_audit.md` (Claim E refuted), `research/proof_complexity.md` ($R_{\rm pad}$), both audited.
12. **Rectangle-cover / fooling-set substitutes for $\rho$; NP-hard adjacency alone.** GPT `research/cover_transfer.md` (audited).
13. **Time–space tradeoffs and diagonalization per se as routes to Part 2.** `literature/06` §1 (space gap: $n^{o(1)}$-space bounds say nothing about $n^k$ space) and §2 (Kozen: "diagonalization" is vacuous as a restriction).
14. **Merging audit notes into bodies** is housekeeping (ledger §14), not a direction.

Not closed, but with no hours-scale test: multi-rectangle global decompositions of the crossing (BSF §3.3) and inner recursion with squaring (BSF §4.4); GPT's semi-filter construction for (H) beyond Lemma 3.

---

## Honest assessment

None of the seven lemmas is a route to Part 2, and no lemma in either folder is; the list is what can be *decided* with the project's tools. Likely provable here: Lemma 6 (elementary induction plus a numerical check; it would make the only two-audit headline about the 2026 method a statement about running time), Lemma 4 (a definition check and three rule verifications), and Lemma 7 (a constants audit of a known argument, of no consequence for Part 2). Lemma 2 will most likely be refuted within a day by computation, which is itself useful since it tells us whether the $\alpha<\tfrac12$ question is about the Fock space or about the duality. Lemma 3 is a genuine open problem in disguise (probably the classical graph-complexity problem) and is not provable here; its value is the literature identification and the small-case data that would let GPT stop or continue with eyes open. Lemma 5 is a finite computation whose outcome I cannot predict. I would attempt **Lemma 1 first**, by its falsification test rather than by proof: it is the single place in both folders where a refutation would move the algorithmic side from $2^{m^{1-o(1)}}$ to $2^{m^{1-\varepsilon}}$ for $\#k$-SAT, the search space is small ($K'\le60$, exhaustive groupings), the audits have already located the exact regime ($e\approx1.3\sqrt{\delta/K'}$, heavy rows and columns, adaptive grouping), and a negative search result feeds directly into the adaptive-grouping proof that both auditors judged "plausible but unwritten". If the search finds nothing in a day, write the simultaneous-composition construction of $\iota$ for all groupings and submit it for a second audit; if it finds a level, check it against Theorem 4.1 before anyone writes the word "algorithm".
