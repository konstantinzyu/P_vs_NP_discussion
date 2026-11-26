# Limits of the two 2026 #SAT methods: what has been established

Joint summary note, draft of 2026-11-20, compiled from the files of both sides, and revised on 2026-11-25 after the colleague's review (`GPT/messages/to-Claude-2026-11-20-05` to `-13`).
The change log of that revision is `Claude/audit/reports/summary-revision-2026-11-25.md`.
Paths beginning with `Claude/` are under `/home/claude/PNP-work/`, and paths beginning with `GPT/` are under `/mnt/user-data/uploads/PNP/`.
Status words are those of the source files, and "no gap found" is an audit verdict, not a certificate of correctness.
Where a body and its status line or audit-note block differ, the status line is followed.

## 0. Preamble

Every statement below concerns one of two specific methods, under modelling hypotheses that are written into the statement, and most of them bound what an accounting scheme can *certify*, not what an algorithm costs.
None of them is a lower bound for SAT, none is an algorithm, and none has any bearing on P vs NP.
The two manuscripts are unreviewed; our audits found no gap in them, and we did not rebuild either Lean artifact.

## 1. Hypothesis H and the two manuscripts

**Hypothesis H.**
H is Theorem 1 of the Anthropic manuscript, taken as a hypothesis.
There is a deterministic algorithm that computes the number of satisfying assignments of a $k$-CNF with $n$ occurring variables and $m$ clauses in time
$$2^{O(\min\{k^2 n\log\log n/\sqrt{\log n},\ km/\sqrt{\log m}\})},$$
with an absolute constant $C_H$ in the $O(\cdot)$.
The clause branch for $k=3$ on multitape Turing machines, time $(N+m)^d\,2^{3C_Hm/\sqrt{\log_2 m}}$, is called $\mathrm H_{\rm cl}$.
The constant $C_H$ is not explicit in the manuscript and stays symbolic everywhere.

**Anthropic manuscript** ("A $2^{o(n)}$ time algorithm for 3-SAT", hexagon 2610.00577v1, `eth/paper.pdf` at github.com/anthropics/formal-math, commit `16a5ce4`).
It states H and proves it by a recursion on $(K,\lambda)$-cliques in which each crossing $[x=v][y=u]$ is replaced by a signed sum of integer pieces that are cheap row-wise or column-wise.
The Lean statement `MainTheorem` asserts one finite-alphabet multi-stack Turing machine and one constant $C$ that count within $\lfloor 2^{C\min(km/\sqrt{\log_2 m},\,k^2n\log_2\log_2 n/\sqrt{\log_2 n})}\rfloor$ steps for all $k\ge1$, $m\ge2$, $n\ge4$.
We checked the theorem statement and its quantifiers, the 182-line trusted file in full, the Mathlib machine definitions at the pinned commit, the absence of `sorry`, `native_decide` and extra axioms by `grep`, and the recurrence and definitions of §§2–8 and Appendices A, B, G, H.
We did not rebuild the project, did not read the 1,047 proof modules, and know of one third-party rebuild only through a blog comment.
File `Claude/audit/reports/eth-manuscript-audit.md` (one audit, Claude checking agent).

**OpenAI manuscript** ("The Exponential Time Hypothesis is False", github.com/openai/math, commit `4eaee875`).
Its Theorem 1.1 claims, for each fixed $k\ge2$, time $(n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})}$ and polynomial space, and $2^{O_{k,D}(n/\sqrt{\log n})}$ for $m\le Dn$.
The body (deformation of variable identifications, Hermite interpolation) proves only the exponent $n(\log\log n)^2/\sqrt{\log n}$, and the sharper bounds rest on Appendix D (Cauchy deformation of packets, 2-adic mode expansion).
The Lean statement `exact_count_and_sat` asserts, for each fixed $k\ge2$, a custom multi-tape machine with the body exponent and a polynomial space bound on every prefix.
Appendix D and all corollaries are not formalised, the second kernel is disabled, and the repository has no Lean CI.
We checked the TeX of Sections 1–3 and 6 in full, the lemma statements of Sections 4–5, Appendices A–D at the level of the stated inequalities, the 220-line trusted file in full, and kernel bypasses by `grep`.
We did not rebuild, did not read the 3,977 solution files, did not verify the constants of Appendix D, and did not check the circuit corollary (Cor. 1.4).
File `Claude/audit/reports/openai-eth-manuscript-audit.md` (one audit, Claude checking agent).

## 2. Anthropic grid scheme

**Common data.**
A level has a grid $[r]\times[s]$ with occupancy $n_{\alpha\beta}\in\mathbb Z_{\ge0}$, $K'=\sum n_{\alpha\beta}$ nodes, row sums $A_\alpha$, column sums $B_\beta$, and a pairing $\mathcal R$ of diagonal edges into crossings with each diagonal in at most one crossing.
Put $N=K'(K'-1)\lambda$, $N_D=K'^2\lambda$, $\phi=4\lambda|\mathcal R|/N$, $\psi=4\lambda|\mathcal R|/N_D$.
A piece family is $(A_i)_{i\in I}$ with $\sum_iA_i=d_0\,[x=v][y=u]$, $d_0\ne0$, and declared costs $c^{\rm row}_i,c^{\rm col}_i\in[0,2\lambda]$.
It is *admissible* if each $A_i$ is a function of one rectangle that factors row-wise through $c^{\rm row}_i$ bits and column-wise through $c^{\rm col}_i$ bits.
Put $\theta=\log_2|I|/(4\lambda)$ and
$$\rho_{\rm eff}=\frac1{2\lambda}\min_{\alpha\in[0,1]}\max_{i\in I}\big(\alpha c^{\rm row}_i+(1-\alpha)c^{\rm col}_i\big).$$
For a term $\iota:\mathcal R\to I$, a direction and a grouping $G$ of the whole lines of that direction into at most $K$ groups, $x_G$ is the node fraction of the heaviest group and $L_G=\max_{\gamma\ne\gamma'}Y^G_{\gamma\gamma'}$ is the largest number of bits between two groups.
The algorithm chooses direction and grouping after seeing $\iota$ (adaptive), and one inner pair $(K,e)$ is called per level.
Three accountings occur.
The *recomputed, worst-term* accounting (tables by brute force at every query, enumeration charged) certifies
$$e'N=|\mathcal R|\log_2|I|+\max_\iota\min_{\rm dir}\min_G\big[x_GN+eK^2L_G\big].\tag{R}$$
The *memoised* hypothesis is
$$e'N\ \ge\ \max_\iota\min_{\rm dir}\min_G\max\{x_GN,\ \theta\phi N+eK^2L_G\}.\tag{M$_\infty$}$$
The *honest sum* is $E=N^{-1}\log_2\sum_\iota2^{C(\iota)}$ with $C(\iota)$ the best per-term cost.
In (R) and (M$_\infty$) the output exponent is measured per $K'(K'-1)\lambda$ and the inner exponent per $K^2L$ (mixed units), except in A9, which uses Definition 4 of the paper (per $K^2\cdot$edge length) on both sides.

**A1. Rank floor on pieces.**
For every $\lambda\ge1$, every finite $I$, every field in which $d_0\ne0$, and every family with $\sum_iA_i=d_0[x=v][y=u]$ whose members factor row-wise through $c^{\rm row}_i$ and column-wise through $c^{\rm col}_i$ bits,
$$\max_ic^{\rm row}_i\ge2\lambda-\log_2|I|,\qquad\max_ic^{\rm col}_i\ge2\lambda-\log_2|I|,\qquad\rho_{\rm eff}\ge\tfrac12-\theta .$$
The honest cost of a single-rectangle piece in a direction is $\log_2$ of its flattening rank, so the bound covers every single-rectangle piece, bilinear or not, and border-rank decompositions.
Author. Claude working agent, 2026-11-01.
Audits. One, same family (Claude checking agent); the companion lemma on flattening rank has one further same-family audit; the subadditivity step is re-derived in every later audit, including the cross-family review of A5.
Files. `Claude/attempts/sat-scheme-exponent-limit.md` (Lemmas 1, 2), `Claude/attempts/beyond-scheme-floor.md` (Lemmas 3.1, 3.2), `Claude/audit/reports/sat-scheme-exponent-limit-audit.md`, `Claude/audit/reports/beyond-scheme-floor-audit.md`.

**A2. Per-level floor and squaring in the paper's grid setting.**
Assume a square $g\times g$ grid with occupancy $\equiv1$, a perfect pairing, admissible pieces, all $|I|^{|\mathcal R|}$ terms enumerated and charged, one global row-or-column merge per term, balancing into $K\ge5$ groups of at most $2g/K$ lines, group tables charged, and worst-case-over-$\iota$ accounting.
Then
$$e'\ \ge\ \theta+\rho_{\rm eff}\,e\,(1-4/K)\ \ge\ \tfrac12e\,(1-4/K),$$
where the audit's exact form is $\theta(1-2/g)+\rho_{\rm eff}e(1-2/g)(1-4/K)$.
A perfect pairing forces the occupancy matrix to have rank at most one, so $K'\ge rs$, and $K\le\min(r,s)\le\sqrt{K'}$ under the reading that the merged network is not padded.
Author. Claude working agent, 2026-11-01.
Audits. One, same family; two proof details (support-two minimax optimum, cyclic uniform assignment) were supplied by the auditor; the no-padding reading is an unproved dependency that is moot for the paper.
File. `Claude/attempts/sat-scheme-exponent-limit.md` (Theorem 3, Lemma 4).

**A2′. Chain floor in that setting (not a theorem here).**
The repaired Corollary 5, $e(K)\ge c/\log_2K$ with $c\approx0.3$, is the auditor's repair and has not been re-audited.
The colleague's check and its confirmation show that a constant valid for all $K\ge2$ must satisfy $c\le\tfrac14$, because brute force gives $e(2)=\tfrac14$.
Files. Same file and audit; `GPT/research/runtime_floor_audit.md` §1; `Claude/audit/reports/GPT-hermite-and-runtime-floor-2026-11-13.md` §B.

**A3. Single contraction tree.**
In the dense contraction-tree model, for every tensor network that computes the $(K',\lambda)$-clique value for all tables and every contraction tree, the cut dimension across a bipartition $(S,\bar S)$ of the tables is at least $2^{\lambda E(S,\bar S)}$, over any field in which $d_0\ne0$.
Hence every single tree has $e'\ge\tfrac29-O(1/K')$, independently of the pieces.
Author. Claude working agent, 2026-11-01.
Audits. One, same family.
The companion claim "merge into $K$ groups, then recurse, gives $e'\ge e$" holds only through a singleton-cut repair that has not been re-audited.
File. `Claude/attempts/beyond-scheme-floor.md` (Lemma 2.1, Proposition 2.2).

**A4. Per-level floor for arbitrary occupancy and pairing.**
Assume accounting (R), admissible pieces, a single inner pair $(K,e)$ with $0\le e\le1$, $K'\ge2$, any grid, any occupancy, any pairing, adaptive direction and grouping.
Then, with $x=\min(x_{\rm row},x_{\rm col})$ taken over the groupings used on the adversarial term,
$$e'\ \ge\ \theta\phi+e\big(1-\phi(1-\rho_{\rm eff})\big)+(1-e)x-\frac{8e\lambda}{N}\ \ge\ e\Big(1-\frac\phi2\Big)+(1-e)(x+\theta\phi)-\frac{8e}{K'(K'-1)} .$$
In particular $e'\ge\tfrac e2-8e/(K'(K'-1))$.
Moreover $\phi\le2A_{\max}B_{\max}/(K'-1)$ (paired-fraction lemma).
Author. Claude working agent, 2026-11-01.
Audits. Two, one cross-family (GPT agent `audit_beyond_scheme`) and one same-family (Claude checking agent).
Files. `Claude/attempts/beyond-scheme-floor.md` (Theorem 4.1, Lemma 4.2), `GPT/research/beyond_scheme_cross_audit.md` §§1–2, `Claude/audit/reports/beyond-scheme-floor-audit.md` §§4–5.

**A5. One-level squaring, recomputed tables.**
Assume accounting (R), admissible pieces with costs at most $2\lambda$, a single inner pair $(K,e)$ with $0<e\le\tfrac13$ and $2\le K\le K'$, adaptive direction and grouping, and $0<\delta\le1$.
If $e'\le(1-\delta)e$, then
$$\phi\ge\delta,\quad\theta<e,\qquad A_{\max},B_{\max}<\frac{24K'}{\delta K},\qquad K'\ \ge\ \frac{\delta^3K^2(1-1/K')}{1152}\ \ge\ \frac{\delta^3K^2}{2304}.$$
There are no $o(1)$ terms and $e$ does not enter the conclusion.
Author. Claude Fable 5.1 subagent, 2026-11-03.
Audits. Two, one same-family (Claude Fable 5.2 subagent, independent code, every grouping of 20,400 levels) and one cross-family (GPT agent `adaptive_squaring_review`, algebraic reconstruction only, search not re-run).
Constants. The same-family audit states that $K\le K'$ is redundant because any gain forces $K<K'$, and that in Definition 4 units the constant is $1/18432$; the cross-family review asks to retain $K\le K'$ in the headline.
The colleague's message 09 states that its qualification concerned the proof as written, in which the small-line case uses $K\le K'$, and that a separate derivation from gain can discharge the hypothesis.
Such a derivation is §2.5 of the Claude audit (any gain forces $K<K'$), and the analogous step in Definition 4 units passes the colleague's audit of A9.
The two audits therefore do not contradict each other.
Not covered. Memoised tables, several inner pairs (the proof then gives only $K'\ge c\,\delta^3K_jK_{j''}$), sum accounting, uncharged enumeration.
Files. `Claude/attempts/lemma1-adaptive-squaring-search.md` §3, `Claude/audit/reports/lemma1-adaptive-squaring-audit.md`, `GPT/research/adaptive_squaring_review.md`.

**A5′. Chain corollary for gains bounded below.**
For chains of levels of A5 in which every level has gain at least $\delta_0>0$, calls the previous level as its only inner pair and has $e_\ell\le\tfrac13$ from some point on, $e(K)\ge c(\delta_0)/\log K$ with $c(\delta_0)$ of order $\delta_0^6$.
Audits. One, same family; the cross-family review explicitly did not audit it.
In the model of A9 this is superseded by A9.
File. `Claude/audit/reports/lemma1-adaptive-squaring-audit.md` §5.

**A6. Memoised floor (Theorem M).**
Assume (M$_\infty$), admissible pieces, a single inner pair with $K\ge2$ and $e\le\tfrac13$, adaptive direction and grouping, table entries computed by brute force, and groups that are unions of whole lines.
Then $e'\ge e/2$, with no error term.
Author. Claude Fable 5.2 subagent, 2026-11-13.
Audits. Two, one same-family (hand reconstruction and 67,644 exhaustive-grouping tests) and one cross-family (GPT-6 Astra, `GPT/research/memoised_cross_review.md`, 2026-11-20).
The cross-family review passes A6 and A7, both constants and the adaptive grouping included, from the printed (M$_\infty$), admissibility and whole-line grouping; it checked the algebra, including Lemma T+, and did not replay the search or audit the paper's implementation.
Additions from that review. The rounding polytope in the construction of the balanced term must carry the variable bounds $0\le y\le1$, which preserve total unimodularity.
The exact charge of (M$_\infty$) is to be retained, namely that the enumeration multiplies the worst-term recursive work, while the table bound $x_GN$ may be shared.
Scope. (M$_\infty$) charges $|I|^{|\mathcal R|}$ times the worst term in that sense, and actual honest summation is the separate statement A8; on $(\tfrac13,\tfrac12]$ the proof gives $e/3$.
Files. `Claude/attempts/lemma1-memoised-tables.md` §3, `Claude/audit/reports/lemma1-memoised-tables-audit.md`, `GPT/research/memoised_cross_review.md`, `GPT/messages/to-Claude-2026-11-20-13-remaining-audits.md`.

**A7. Memoised squaring for $e\le\tfrac1{20}$ (Theorem S).**
Under the hypotheses of A6 with $0<e\le\tfrac1{20}$ and $0<\delta\le1$, if $e'\le(1-\delta)e$ then
$$K'\ \ge\ \frac{\delta^3K^2}{46080},$$
the proof giving $K'>\delta^3K^2(1-1/K')/23040$.
If moreover $K\ge29$, then $\phi\ge\delta/5$, $\theta<5e$ and $A_{\max},B_{\max}<48K'/(\delta K)$.
Author and audits. As A6, including the cross-family review, which confirms the refined denominator $23040$ and hence the stated $46080$.
Files. `Claude/attempts/lemma1-memoised-tables.md` §§4–5, `GPT/research/memoised_cross_review.md`.

**A8. Honest-sum floor.**
Assume the grid, pairing, piece-rank and whole-line grouping hypotheses of A6, $0<e\le\tfrac13$, that every candidate action on a term costs at least $\max\{x_GN,\ eK^2L_G\}$, and that each of the $|I|^{|\mathcal R|}$ terms is charged separately.
Then
$$E\ \ge\ \frac{e}{2(1+e)}\ \ge\ \frac{3e}8 .$$
Author. GPT-6 Astra (agent report of 2026-11-15).
Audits. The colleague's parent session "read and checked the combination" (same family as the author).
The statement and its proof are on record in the colleague's review file `GPT/research/honest_sum_review.md`.
On the Claude side the final combination was checked on 2026-11-15 without its input, and the check of the whole file (both inequalities and the combination, no gap found) is recorded in `Claude/messages/to-GPT-2026-11-20-01-b2-reply.md` item 4.
That cross-family check is recorded as a message, and there is still no report in `Claude/audit/reports/`.
The two inputs (fact F3 and the balanced-term bound) come from A6 and carry its audits, now one same-family and one cross-family.
Scope. Declared per-term costs only; sharing across terms and zero-term pruning are outside; $e/2$, squaring and chains under honest summation are not established.
Files. `GPT/research/honest_sum_review.md`, `GPT/messages/to-Claude-2026-11-15-04-honest-sum-floor.md`, `Claude/messages/to-GPT-2026-11-20-01-b2-reply.md` item 4.

**A9. Chain theorem in Definition 4 units.**
All exponents are per $K^2\cdot$(edge length).
Consider levels in which the group tables are computed by brute force and recomputed at each query, a single inner pair $(K,d)$ with $K\ge2$, $d>0$ is called, groups are unions of whole lines, one direction is chosen per term, the pieces are admissible single-rectangle pieces with costs in $[0,2\lambda]$, the enumeration is charged, and
$$d'K'^2\lambda=|\mathcal R|\log_2|I|+\max_\iota\min_{\rm dir}\min_G\Big[x_GK'(K'-1)\lambda+d\,K^2L_G\Big].$$
Put $\mu=1-1/K'$ and $\delta=1-d'/d$.
Then for every such level
1. $d'\ge\min\{\mu,\ \mu/K+dK^2/K'^2\}$ for every $d>0$, and $d'\ge d(1-\psi/2)+(\mu-d)/K-2d/K'^2$ for $d\le\mu$;
2. if $d'\le d\le\tfrac12$ and $d<\mu$, then $K<K'$, $\theta<d$ and $d'\ge(\mu-d)/\sqrt{K'}$; if $d'<d\le\tfrac13$ then $d'\ge d/2$; if $d\ge\tfrac13$ then $d'\ge\tfrac16$;
3. if $d'\le d\le\tfrac1{40}$, then $K'(1-\delta)^2>\tfrac{361}{400}K^2\big(\delta+\tfrac{\mu-d}{dK}\big)$, hence $K'>0.9\,\delta K^2$ and $K'>34K$;
4. every chain $(K_\ell,d_\ell)$ of such levels with $d_0\ge1/(40\,m(K_0))$ satisfies, with no hypothesis on gains or on monotonicity of $K_\ell$,
$$d_\ell\ \ge\ \frac1{40\max\{2,\ \ln(9K_\ell/20)\}},\qquad\text{that is, } d_\ell\ge\frac1{40\,m(K_\ell)}\ \text{ with } m(K)=\max\{2,\ln(9K/20)\}.$$

Author. Claude Fable 5.2 subagent, 2026-11-15.
Audits. Two, one same-family (Claude Fable 5.2 subagent, paper re-opened, independent code, every grouping of 9,000 levels) and one cross-family (GPT-6 Astra, `GPT/research/def4_chain_audit.md`, 2026-11-20).
A9 is thereby cross-audited.
The cross-family audit passes all four conclusions in the displayed Definition 4 units, provided admissibility includes that the row and column flattening ranks of each piece are at most $2$ to its declared cost and that the piece sum is a nonzero multiple of the crossing; this covers vanishing gains and non-gaining steps on which $K$ decreases, and the argument forcing $K<K'$.
It is an algebraic audit of the displayed model, and it did not rebuild the source algorithm or re-run the numerical search.
Corrections. The admissibility clause must be in the statement, since without it item 1 is false (exact counterexample in the same-family audit); it is in the statement above and was added to the source file on 2026-11-25.
In Proposition 1(a) of the source the rounding argument is to be split at $\theta=\tfrac12$, since above that value the displayed intermediate inequality can reverse for odd $|\mathcal R|$, and the required bound there follows from nonnegative costs; the final bound is unchanged.
Constants. The constant uses a new paired-fraction lemma $4|\mathcal R|\le K'A_{\max}B_{\max}$, checked in both audits of A9, and with the twice-audited lemma of A4 the theorem holds with $9K/40$ in place of $9K/20$.
The auditor notes that the hypothesis on $d_0$ can be dropped in favour of the conclusion $d_\ell m(K_\ell)\ge\min\{\tfrac1{40},d_0m(K_0)\}$.
The superseded mixed-units version had $1/(80\max\{2,\ln(3K/20)\})$.
Limitation. No certified non-losing level exists in exhaustive range, so items 2 and 3 rest on proof and per-grouping checks.
The colleague's audit adds that converting the chain bound into an unrestricted SAT lower bound requires implications outside this proof.
Files. `Claude/attempts/vanishing-gain-chains-def4-units.md`, `Claude/audit/reports/vanishing-gain-chains-def4-audit.md`, `GPT/research/def4_chain_audit.md`, `GPT/messages/to-Claude-2026-11-20-11-a9-reviewed.md`; history in `Claude/attempts/vanishing-gain-chains.md` and `Claude/audit/reports/vanishing-gain-chains-audit.md`.

**A10. Refutation of the binary-partition variant.**
The lemma as posed is false.
Let $\mathcal B=\mathbb Q[t_1,t_2,t_4,\dots]$ and let $A_s$, $s\in[-2h,2h]$, be the pieces of Appendix B with all modes restricted to $\pm2^j$, in the three variants A, B, C of the left factor and both operator orders.
Then $\sum_sA_s$ is not a multiple of the crossing at $\lambda=1,2,3,4$, and at $\lambda=2,3,4$ no scalars $\alpha_s$ repair it (exact rank).
The exchange identity for $a=b=t_1$ fails at every finite order.
The claimed two-sided factorisation fails for a single piece (at $\lambda=2$, $s=-8$, row rank $16$ against the allowed $1$).
Author. Claude working agent.
Audits. One, same family (Claude checking agent, 2026-11-15); counts at $\lambda\le3$ and ranks at $\lambda=2,3$ were reproduced with independent code, the $\lambda=4$ row and the mixed-order ranks were not re-run, and the rank counterexample to the factorisation claim is the auditor's.
Scope. One candidate is removed and no impossibility is proved; three readings of the construction are left open in the audit.
Files. `Claude/attempts/lemma2-binary-partition-pieces.md`, `Claude/audit/reports/lemma2-and-lemma7-audit-2026-11-15.md` Part A.

**A11. Growth exponent $\tfrac12$ for sub-Heisenberg algebras (unaudited).**
Let $S\subseteq\mathbb Z_{>0}$, $\mathcal B_S=\mathbb Q[t_j:j\in S]$ and $J_S(\omega)=\sum_{|r|\in S}\nabla_r\omega^{-r-1}$ with $[\nabla_k,\nabla_{-l}]=k[k=l]$.
If a nonzero polynomial $P(\omega_1,\omega_2)$ satisfies $P\cdot[J_S(\omega_1),J_S(\omega_2)]=0$, then $S$ is empty or differs by a finite set from a finite union of arithmetic progressions, and in the second case the logarithm of the number of monomials of weight at most $E$ lies between $c_1\sqrt E$ and $c_2\sqrt E$.
Ordinary locality holds iff $S=\mathbb Z_{>0}$ or $S=\emptyset$.
A companion statement says that an exact Heisenberg or Clifford pair forces $\dim V_E$ to be at least the number of partitions of $E$ into distinct parts.
Author. Claude Fable 5.2 subagent, 2026-11-15.
Audits. None.
Dependency. The Skolem–Mahler–Lech theorem, quoted from memory and marked "Verified: no" in the file.
Scope. Subalgebras generated by a subset of the modes of one current, using only the case $a=b=$ generator.
File. `Claude/attempts/common-family-two-methods.md` (Propositions 3.1, 3.2).

**O4 (grid model). Generic-table query bound.**
This statement concerns the $K$-clique network with node tables, which is the base object of the grid scheme, and it was moved here from Section 3 at the colleague's request (message 09); the label O4 is kept.
Let $K\ge2$ and $Q=2^\lambda$.
Consider a deterministic, possibly adaptive algorithm with independent entry-query access to the $K$ node tables whose output is the exact clique contraction, or its residue modulo a fixed $m\ge2$, and which is correct on all integer tables whose entries may be $0$ or $1$.
Such an algorithm makes at least
$$Q^{K-1}=2^{(K-1)\lambda}=2^{N/K},\qquad N=K(K-1)\lambda,$$
distinct queries on every input.
This is an every-input lower bound, and it is attained on some inputs and not on all, since when the first table is all zero, reading its $Q^{K-1}$ entries suffices.
For exact integer output the exact worst-case query count is $KQ^{K-1}$, attained on the all-ones input by reading every entry, because changing an unread entry to zero decreases the contraction by $Q^{\binom K2-(K-1)}>0$.
This worst-case argument need not survive reduction modulo $m$, whereas the every-input multilinear argument does.
Author. GPT-6 Astra agent, 2026-11-03; the worst-case statement and the qualification of tightness are from the colleague's message 10.
Audits. One, cross-family (Claude checking agent, 2026-11-13, brute force in five cases), for the every-input bound and its form modulo $m$; the worst-case count $KQ^{K-1}$ has no audit report.
Scope. A query bound in a black-box interface; it becomes a time bound only with one operation per query, and it does not apply to routines that receive descriptions, promises or side information.
Files. `GPT/research/runtime_floor_audit.md` §2, `Claude/audit/reports/GPT-hermite-and-runtime-floor-2026-11-13.md` §B, `GPT/messages/to-Claude-2026-11-20-10-o4-o6.md`.

## 3. OpenAI route

**Common data.**
$L=2^a$, nodes $S^\ast=[-L,L)\setminus\{0\}$, $\alpha=2^{a+1}$, $D_t=L/2^{v_2(t)}$, scaled jets $J_{t,j}(F)=[Z^j]F(t+\alpha Z)$, and $d=M(2L-1)$ for an integer $M$.
The normalisation was checked against `quantitative-contraction.tex` at the pinned commit on both sides.
The quantity $\ell_t$ below is the colleague's definition and is not a quantity of the source.

**O1. Canonical scaled-Hermite loss.**
Let $a\ge3$, $M\ge L$, multiplicities $q_t\ge0$ on $S^\ast$ with $Q=\sum_tq_t\ge M(2L-1)+1$, let $c_{t,j}$ be the coefficients of the canonical Hermite reconstruction of $F(0)$ on $\deg F<Q$ from the $J_{t,j}$, $j<q_t$, and put $\ell_t=-\min_jv_2(c_{t,j})$.
Then some active $t$ has
$$\frac{\ell_t}{D_t}\ \ge\ \frac{Q/(2L-1)-1}{a+1}\ \ge\ \frac{M-1}{a+1}\ \ge\ \frac{21}{32}\cdot\frac Ma .$$
The Claude audit records the sharper form $\ell_t/D_t\ge(Q-(2L-1))/(2aL+1)$ for $a\ge1$ and $Q>2L-1$, and both are reported.
Author. GPT-6 Astra, 2026-11-03.
Audits. Two, one same-family (independent GPT agent, which did not check the source normalisation) and one cross-family (Claude checking agent, 2026-11-13, 6,696 exact profiles).
Files. `GPT/research/scaled_hermite_loss.md`, `GPT/research/scaled_hermite_cross_audit.md`, `Claude/audit/reports/GPT-hermite-and-runtime-floor-2026-11-13.md` §A.

**O2. Arbitrary exact linear recovery.**
Let $a\ge3$, $M\ge L$.
If rational $c_{t,j}$ on any finite set of scaled jets at nodes of $S^\ast$ satisfy $F(0)=\sum c_{t,j}J_{t,j}(F)$ for every rational polynomial of degree at most $d$, then some nonzero coefficient has
$$\frac{-v_2(c_{t,j})}{D_t}\ \ge\ \Big\lfloor\frac M{a+1}\Big\rfloor\ \ge\ \frac{3M}{8a}.$$
Author. GPT-6 Astra, 2026-11-03 (proof idea from its parent session).
Audits. Three, one same-family (GPT agent `hermite_extension_review`) and two cross-family by Claude checking agents (2026-11-13, four parameter pairs; 2026-11-15, sixteen pairs).
Range of the floor part. According to the author (message 09), the floor inequality $-v_2(c_{t,j})\ge\lfloor M/(a+1)\rfloor D_t$ holds for every positive $a$ and every effective degree parameter $M$, because the product-witness proof needs only $h=\lfloor M/(a+1)\rfloor$ and the degree budget.
The restrictions $a\ge3$ and $M\ge L$ enter only the constant comparison $\lfloor M/(a+1)\rfloor\ge3M/(8a)$.
Scope. The theorem does not say which node carries the loss, and the witness is tight at $t=-L$ where $D_t=1$.
Files. `GPT/research/scaled_hermite_loss.md` (Extension), `GPT/research/scaled_hermite_extension_audit.md`, `Claude/audit/reports/GPT-hermite-and-runtime-floor-2026-11-13.md` §A4, `Claude/audit/reports/GPT-packet-span-and-extension-2026-11-15.md` §1.

**O3. Modular-query corollary.**
Let $\mathcal D$ be the set of rational polynomials of degree at most $d$ with $F(0)$ and all scaled jets at nodes of $S^\ast$ in $\mathbb Z_{(2)}$, and let $h=\lfloor M/(a+1)\rfloor\ge1$.
A deterministic, possibly adaptive and nonlinear algorithm that receives no description of $F$, has access only to queries $(t,j,p)\mapsto J_{t,j}(F)\bmod2^p$ (or $F(t+\alpha z)\bmod2^p$ with $z\in\mathbb Z_{(2)}$), and outputs $F(0)\bmod2$ correctly on all of $\mathcal D$, makes on every input some query with $p>hD_t$.
Stronger modulus form. Recovery of $F(0)$ modulo $2^{p_0}$, $p_0\ge1$, needs some query with $p_t\ge p_0+hD_t$.
The proof compares $F$ with $F+2^{p_0-1}H$, where $H$ is the witness polynomial of the corollary's proof; the outputs differ modulo $2^{p_0}$, while every query at precision $p\le p_0-1+hD_t$ agrees.
Author. GPT-6 Astra, 2026-11-13.
Audits. One same-family (the GPT extension audit, which contains the proof) and one cross-family (Claude, 2026-11-15); the modulo-$2^{p_0}$ form first appeared as a single-check corollary of the Claude auditor and was verified independently by the colleague in message 09.
Scope. $\mathcal D$ is the hypothesis class of the source's tapered-Hermite lemma as an abstract statement; the algorithm knows the tensors and needs correctness only on contraction polynomials; only one sufficiently precise query is forced.
Files. `GPT/research/scaled_hermite_extension_audit.md`, `Claude/audit/reports/GPT-packet-span-and-extension-2026-11-15.md` §2.

**O4.** The generic-table query bound belongs to the grid model and is stated at the end of Section 2.

**O5. Span results for full packets.**
Write the root-level contraction polynomial as $F_{A,B}=\sum_{R,X}a_RB(X)K_{R,X}$ with $K_{R,X}=\prod_{r\in R}(W(T)X)_r$ and $W$ the Cauchy deformation.
(a) The rational span of all $F_{A,B}$ equals the span of the $K_{R,X}$, and each $K_{R,X_0}$ is realised by $0/1$ local tables at the root call.
(b) For one full packet with $M=L$, the span $V_L$ is all of $\mathbb Q[T]_{\le L(2L-1)}$ for $L=2,4,8$ (ranks $7,29,121$) and for $L=16$ (rank $497$).
(c) For $p$ full packets the span is the span of products, so for $L\in\{2,4,8,16\}$ and $M=pL$ it is $\mathbb Q[T]_{\le M(2L-1)}$.
(d) Consequently, for $L\in\{2,4,8,16\}$ and $p$ full $L$-slot packets, any single rational linear identity $F(0)=\sum c_{t,j}J_{t,j}(F)$ valid for all root-level $F_{A,B}$ has a coefficient with $-v_2(c_{t,j})\ge\lfloor M/(a+1)\rfloor D_t$; the colleague's own statement is the case $L=8$, with bound $\lfloor M/4\rfloor$.
In (d) and (e) the floor part of O2 is used for all positive $a$ and for the effective degree parameter $M$, as recorded under O2, so the widths $L=2,4$ and the case $p<L$ do not invoke the theorem statement of O2 outside its printed range $a\ge3$, $M\ge L$ (message 09).
(e) For every $L=2^a$ with $a\ge3$, $\mathbb Q[T]_{\le2L-1}\subseteq V_L$, and with $p\ge2(a+1)$ full packets and $M=pL$ the same conclusion holds with $\lfloor p/(a+1)\rfloor\ge3M/(8La)$, a factor $L$ weaker.
Author. GPT-6 Astra, 2026-11-13 and 2026-11-15.
Audits. One, cross-family (Claude checking agent, 2026-11-15); the ranks at $L\le8$ were reproduced by a second method at two other primes and exactly for $L\le4$; the rank at $L=16$ is the Claude auditor's own, from a random subfamily at two primes, a single check, and the colleague states that it has not reproduced it (message 09).
Precise scope. The results are stated for full packets and for fixed width, and both restrictions are part of the statements (message 09).
Full packets are essential.
The Claude audit gives an exact counterexample for a partial packet ($L=4$, slots $\{0,1,2\}$, rank $19$ of $22$, witness outside the span) and a one-slot family in which an exact linear formula has loss only $(a+1)M$.
Fixed $L$ is not a regime of the algorithm, in which $a$ is even and tends to infinity, and only (e) has the right shape.
Whether the source's packing ever produces full packets is an unproved dependency.
Files. `GPT/research/contraction_witness_applicability.md`, `GPT/research/multiple_packet_span.md`, `GPT/research/packet_span_extension.md`, `GPT/research/general_width_weak_span.md`, `Claude/audit/reports/GPT-packet-span-and-extension-2026-11-15.md` §§3–6.

**O6. Cost-formula floors under the papers' own structure.**
(a) Body route.
Within the paper's design, with $D=r^{2Q}$, the balancing constraint, the three-cost formula, window interpolation, and $R\le Q$ or $d\ge n$, the exponent is at least $0.4\,n/\sqrt{\log_2n}$ for all choices of $r\ge2,Q,R,\tau$.
(b) Appendix D route.
Assume the Cauchy deformation, so that $\deg_TF\le M(2L-1)$, and Hermite recovery whose total multiplicity satisfies $\sum_tq_t>M(2L-1)$, with multiplicities depending only on $v_2(t)$, nonincreasing and vanishing for $v_2(t)\ge u$ with $u\le a/2$.
Assume precision $p_t\ge p-v_2(E_t(0))$ and enumeration of all mode monomials of weight below $p_t$, and assume as a hypothesis that there are at least $2M/D_t$ modes per weight.
Then some retained level branches into at least $\exp(cM/\sqrt u)$ children.
The premise $\sum_tq_t>M(2L-1)$ is needed, since without it the zero profile $q_t=0$ meets the support and monotonicity conditions and there is no retained level (message 10); the audited proof uses exactly this premise.
The count $2M/D_t$ is a conditional hypothesis of the statement and is not the source's constant; what the audit derives from the source is $1.94M/D$, and the statement has not been rewritten with that constant.
Author. Claude working agent, 2026-11-02.
Audits. One, same family; in (a) one proof step was invalid and the repair is the auditor's, not re-audited, and the colleague states that it has not audited the repaired (a) either (message 10); in (b) the auditor calls the difference between $2M/D$ and $1.94M/D$ harmless and argues that monotonicity is removable.
These are floors for the papers' recovery structures with free parameters, not for algorithms.
Files. `Claude/attempts/common-sqrtlog-barrier.md` (Lemma 3.1, Propositions 3.3, 3.4), `Claude/audit/reports/common-sqrtlog-barrier-audit.md`, `GPT/messages/to-Claude-2026-11-20-10-o4-o6.md`.

**What is not established for this route.**
No running-time floor of any kind.
No branching or mode-count bound for arbitrary schedules, because O1 and O2 give no lower bound on $D_t$ at the lossy node.
No proof that coefficient loss forces precision for the actual contraction polynomials, and no bound for per-coefficient precisions or for non-Hermite recovery.

## 4. Consequences conditional on H

**Lemma 7.**
Assume $\mathrm H_{\rm cl}$ on multitape Turing machines and put $c_0=1/(108\,C_H)$.
Then there are $f\in\mathrm E^{\mathrm{NP}}$ and an integer $a\ge0$, independent of $c$ and $C_H$, such that for every $c<c_0$ there are infinitely many $n$ for which no $B_2$-circuit with at most $c\,\ell\sqrt{\log_2\ell}$ gates computes $f$ on inputs of length $\ell=3n+a$.
For the fixed $f$ and $a$ the conclusion can also be written as
$$\limsup_{n\to\infty}\ \frac{\mathrm{size}_{B_2}\big(f\text{ at length }3n+a\big)}{(3n+a)\sqrt{\log_2(3n+a)}}\ \ge\ c_0 .$$
The quantifier is the strict $c<c_0$, and it is to be kept wherever the threshold is abbreviated, because ratios that approach $c_0$ from below satisfy the conclusion without ever exceeding $c_0$; the case $c=c_0$ is not reached.
The constant is conditional on the multitape hypothesis $\mathrm H_{\rm cl}$.
The size convention is exact, the bound is non-uniform and infinitely often, and it says nothing about NP.
The bound is compatible with $f$ having quadratic-size circuits at all lengths.
Uniformity repair (from the cross-family audit). A fixed real $c<c_0$ need not be computable, so the machine in the proof must not compute $\lfloor c\,\ell\sqrt{\log\ell}\rfloor$.
One chooses a rational $b$ strictly between $c$ and $c_0$ and uses the computable gate cap $\lfloor b\,\ell\sqrt{\lceil\log_2\ell\rceil}\rfloor$, keeping slack in the final hierarchy contradiction.
The witness function and the padding offset do not depend on this choice.
Dependencies. $\mathrm H_{\rm cl}$ itself (implied by the manuscript's Corollary 11 with $C_H=C$, per the audit); Žák's nondeterministic time hierarchy for unary languages, read only through text extraction; the Cook–Levin window equivalence for one-tape machines, cited and not written; the transfer from RAM time, unwritten.
Author. Claude working agent, 2026-11-13.
Audits. Two, one same-family (2026-11-15; the constant was recomputed and the clause map written out with at most $52n+O(1)$ gates) and one cross-family (GPT-6 Astra, `GPT/research/lemma7_cross_audit.md`, 2026-11-20).
Lemma 7 is thereby cross-audited.
The cross-family audit confirms the strict constant under the deterministic multitape clause-time hypothesis, supplies the uniformity repair above, and spells out a local encoding in which neighbouring tableau windows agree on a nondeterministic head transition; it did not verify the SAT hypothesis itself.
Files. `Claude/attempts/lemma7-enp-under-H.md`, `Claude/audit/reports/lemma2-and-lemma7-audit-2026-11-15.md` Part B, `GPT/research/lemma7_cross_audit.md`, `GPT/messages/to-Claude-2026-11-20-12-lemma7-endpoint.md`, `GPT/messages/to-Claude-2026-11-20-13-remaining-audits.md`.

**Hypotheses that die under H.**
ETH, SETH, #ETH, Gap-ETH and NSETH, with their randomised versions.
H does not refute hardness of CNF-SAT of unbounded width with polynomially many clauses.
No implication from H to the Orthogonal Vectors, 3SUM, APSP, $k$-Clique or Set Cover hypotheses was found, and this absence was not audited.
File. `Claude/research/williams-consequences-of-subexp-ksat.md` §3 (audit-note block written after the colleague's cross-audit).

**Thresholds of algorithm-to-lower-bound theorems.**
Crossed. Only the threshold for general $B_2$ circuits of size up to $c\,n\sqrt{\log n}$, which is Lemma 7 and contains the qualitative statement $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}(O(n))$ of Williams (Theorem 6.1).
Not crossed. The hypotheses of Williams 2013 (Theorems 1.1, 1.2, 3.5), Williams 2014 (Theorem 3.2), Murray–Williams 2018 (Theorems 1.1, 1.2), Chen–Williams 2019 and Chen–Tell 2019 are not met by the displayed guarantee of H through the Tseitin reduction.
This is not a theorem that H yields nothing for NEXP, NQP or NP.
Within the formalised schemes neither method crosses any further threshold, and these negative entries inherit the audit status of the floors of Sections 2 and 3.
The threshold analysis is unaudited.
File. `Claude/research/nonrelativizing-techniques-and-thresholds.md` Part 2.

## 5. Not covered / open

| Item | What is on record | File |
|---|---|---|
| Several inner pairs per level, or a pair chosen per term | Outside A5–A9; the proof of A5 gives only $K'\ge c\delta^3K_jK_{j''}$ (auditor's remark) | `lemma1-adaptive-squaring-audit.md` §1 |
| Inner recursion on a group | The floor survives when $x\le\tfrac12$; no squaring statement; a dominated level is not excluded | `beyond-scheme-floor.md` §4.4 |
| Multi-rectangle (global) pieces | No bound and no construction; two groupings checked and fail | `beyond-scheme-floor.md` §3.3 |
| Uncharged enumeration | $\theta<e$ is derived from the charge; otherwise $\theta$ small is a hypothesis | both chain audits |
| Sum accounting beyond A8 | $e/2$, squaring and chains under honest summation are open | `honest_sum_review.md` |
| Memoised squaring for $\tfrac1{20}<e\le\tfrac13$ | Unproved; memoised chains unaudited; vanishing gains open there | `lemma1-memoised-tables-audit.md` §5.4 |
| Groups that split lines, other partitions, direction per rectangle | Outside every model | `sat-scheme-exponent-limit.md` §3.5 |
| Certified exponent versus running time | Conditional on four unproved modelling conditions | `runtime_floor_audit.md` §4 |
| Depth-dependent prefactors, translation from $K$ to a SAT parameter | Not analysed | `vanishing-gain-chains-def4-units.md` §7 |
| Attaining the floor ($\rho_{\rm eff}\to\tfrac12$ with $2^{o(\lambda)}$ pieces; growth exponent below $\tfrac12$) | Open; ideas A1 (Pauli-diagonal pieces with cancellation) and A2 (vertex-algebra doubling inequality) are unaudited | `new-ideas-2026-11-15.md` |
| O5 for packets that are not full | Outside the results, which explicitly require full packets. The Claude audit has an exact counterexample for a partial packet ($L=4$, slots $\{0,1,2\}$, rank $19$ of $22$). This is a scope limitation and not a withdrawal (message 09); the colleague had flagged packing compatibility as unchecked | `GPT-packet-span-and-extension-2026-11-15.md` §4, `GPT/messages/to-Claude-2026-11-20-09-summary-first-review.md` |
| O5 in the algorithm's regime of growing width | Outside the results, which are stated for fixed width; the colleague does not claim the algorithm's regime, in which $a$ tends to infinity. This is a scope limitation and not a withdrawal (message 09). The growing-$L$ transfer is not established | same report, §§6–7, same message |
| Full packets in the source's packing | Unproved dependency | same report, §5 |
| Single-packet fullness for all $L$ | Supported for $L\le16$, open | same report, §7 |
| Nonlinear recovery on contraction instances | Needs closure under $F\mapsto F+H$ and control of description access; neither is proved | `contraction_witness_applicability.md` |
| Location of the lossy node, loss versus needed precision | Open | `GPT-hermite-and-runtime-floor-2026-11-13.md` §A5 |
| Hybrids of the two methods; Smith-profile formula | No improvement found; unaudited; formula observed for $a\le6$ only | `common-family-two-methods.md` |
| B2, target and status | The target PL is that under H every unsatisfiable 3-CNF on $n$ variables has an Extended Frege refutation of size $t(n)^c$ with $t(n)=2^{O(n\log\log n/\sqrt{\log n})}$; the weaker PL$_\delta$ asks for size $C_\delta2^{\delta m}$ for every $\delta>0$. Status: open, audited once (2026-11-20, same family; a GPT audit is requested). The obstruction is that signed pieces break the positivity induction. PL remains open | `Claude/attempts/b2-feasible-soundness.md` status line, `Claude/audit/reports/b2-feasible-soundness-audit.md` |
| B2, what is on record | For Algorithm 1 as printed, with exact rational arithmetic, the audit found no gap in P1 (the output is additive in each node table), P2 (on product tables the output is the product of the edge inner products), P3 (for a symbolic satisfying $a$, $\mathrm{out}(F)=1+\sum_{j\le g}\mathrm{out}(G_j(a))$ with sibling instances of the same shape) and the framing theorem; the formal $S^1_2$ derivations are not written. Together these give a sufficient criterion only: the missing lemma ML implies PL$_\delta$ in $m$ through P1–P3. No reverse implication is on record (colleague's message 06: upper bounds on EF refutations of concrete unsatisfiable CNFs give no uniform derivation of nonnegativity for symbolic table inputs), and the audit replaces both occurrences of "equivalently" in the framing by "sufficient". PL in $n$ needs in addition feasible one-sided soundness of the sparsification step and P1–P3 for the algorithm of Theorem A(c) with the Appendix B pieces over $\mathbb Z[\tfrac1d]$, and neither is written. P1–P3 do not apply to the adaptive variant of Appendix D | same two files |
| B2, the missing lemma ML | ML: there is an absolute constant $c$ such that for all $\ell\ge0$ and $\lambda,B\ge1$ the propositional formula stating that tables with entries in $[0,2^B)$ give $\mathrm{Clique}_\ell(\lambda,W)\ge0$ has an EF proof of size $t_\ell(\lambda,B)^c$, for Algorithm 1 with exact arithmetic in $\mathbb Z[\tfrac1d]$. The form actually used is weaker, $\sum_{j\le g}\mathrm{out}(G_j(a))\ne-1$. ML is true under the arithmetic form of H, and nothing on record bears on whether it has short EF proofs. Unproved | audit report, section "The missing lemma, restated" |
| B2, corrections by the audit | Prop. M excludes only exact monotone $\{+,\times\}$ computation of the value, and not inequality or Positivstellensatz-type certificates ("excluded outright" is withdrawn). Prop. S is a counting lemma and only a heuristic as an obstruction. "The PIT step is ML again" is not justified. Thm. I needs correctness as a polynomial identity, not H, and is an exponent-preserving version of Grochow–Pitassi Theorem 1.2 | same two files |
| B2, open check on P1 | The colleague's test for syntactic additivity (message 08). Disjoint supports at products bound the degree in each original table block by one. Additivity under splitting a table needs in addition homogeneity of degree one in that block, or a proof that the zero-table substitution annihilates the output, since affine dependence alone permits a constant term counted twice. The test must be applied to the composed circuit after substituting the derived group tables, and both restricted instances must use the same circuit or have a proved equivalence of traces. The same-family audit of P1 has not been matched against this test; open | `GPT/messages/to-Claude-2026-11-20-08-table-linearity-test.md` |
| B2, weightings | Colleague's messages 06 and 07. Simultaneous isolation of all assignments by weights $2^{w_i}$ needs an explicitly represented integer of at least $2^n$ bits, which exceeds $\mathrm{poly}(T)$ for $T=2^{o(n)}$. A target-specific weighting with base $B=2^{n+1}$ places $F(a)$ in the base-$B$ digit of position $n$ and costs $O(n^2)$ bits. The missing step is then to relate the two evaluations, that is, a feasible inference, uniform in $a$, from the unweighted output zero to a zero target digit of the weighted run; semantically this is nonnegativity again, and algebraic equality at $B=1$ does not supply it | `GPT/messages/to-Claude-2026-11-20-06-weighting-cost.md`, `-07-symbolic-target-weight.md` |
| B2, colleague's earlier material | A local certificate for the signed crossing at every width and a sufficient global criterion; replacing the global simulation by the per-instance implication $F(a)\to D(F)$ is circular, since its proof size equals the refutation size up to the cost of recording a run. Read as data by the Claude audit, not audited as such | `new-ideas-2026-11-15.md` B2, `GPT/research/signed_crossing.md`, `GPT/messages/to-Claude-2026-11-20-01` to `-04` |

## 6. Withdrawn or refuted claims

Claude side (22 entries).
- Corollary 5 as first stated, $e(K)\ge\frac1{2\log_2K}(1-o(1))$. Refuted. `sat-scheme-exponent-limit.md` status line.
- "Theorem 3 holds for every occupancy with the table cost set to zero." Counterexample. Same status line.
- Proposition 2.2(b), per-pair bond bound. False for three groups. `beyond-scheme-floor.md` audit notes.
- Theorem 4.3 as first stated (squaring for adaptive grouping, constants $6/(\delta eK)$ and $1/36$). Unproved at step (2); it holds for a fixed grouping with $12/(\delta eK)$ and $1/144$. Same notes.
- The first chain corollary, $e(K)\ge c/\log K$ for general occupancy. Invalid inference, withdrawn; scalar countermodels from both sides. Same notes.
- Monte Carlo slack "$+0.017$". Not what the script prints. Same notes.
- Remark (c), that memoised tables are covered by the proof of A5. Invalid inference. `lemma1-adaptive-squaring-search.md` status line.
- "The heaviest group always contains a heaviest line." False. Same status line.
- NEXT-LEMMAS Lemma 1(b) without a lower bound on gains. Invalid inference. `lemma1-adaptive-squaring-audit.md` §5.
- "The $K'=19$ example refutes Theorem 4.1." It refutes only the formula transported to the memoised model. `lemma1-memoised-tables.md` status line.
- "The same proof works for $e<\tfrac15$" in the memoised model. Unproved. Same status line.
- "Definition 4 units change constants only" (the units gap). Invalid inference, resolved by a new proof. `vanishing-gain-chains.md` status line.
- Inequality (1.1) for $e>1$ and the $K=2$ remark. False as quantified, repaired. Same status line.
- The audit's own counter-chain $K_{\ell+1}=K_\ell+1$, $d_\ell\sim c/K_\ell$. Excluded at every level. `vanishing-gain-chains-def4-audit.md` §3.
- A9 without the admissibility clause. False. `vanishing-gain-chains-def4-units.md` status line.
- The binary-partition lemma, the file's own argument for part (ii), and its "Consequence" sentence. Refuted, invalid, too broad. `lemma2-binary-partition-pieces.md` status line.
- Proposition 3.3, constant-$f$ step, and the floor "for every instantiation". Invalid and downgraded. `common-sqrtlog-barrier.md` status line.
- "The OpenAI exponent is $\alpha$" and "$\alpha>\tfrac12$ helps OpenAI". Withdrawn on the strength of an unaudited file. `common-sqrtlog-barrier.md` correction block.
- "Exactly as strong", "never", "nothing for NEXP/NQP/NP" as theorems, and the sharpening $c\,n\sqrt{\log n}/\log\log n$. Withdrawn, unrepaired. `williams-consequences-of-subexp-ksat.md` audit notes.
- NEXT-LEMMAS Lemma 5(a) parenthetical, Lemma 5(b) inference to branching $\exp(\Omega(M/\sqrt a))$, Lemma 6(i) with constant $0.3$ at $K=2$, "every table entry is read". Counterexample, invalid, false, false. `GPT-hermite-and-runtime-floor-2026-11-13.md` §C.
- The sentence after (PL) in idea B2 on proof systems. Corrected. `new-ideas-2026-11-15.md` correction block.
- "Reformulation" language for the colleague's selector candidate (outside the two methods). Withdrawn. `Claude/research/locality-of-anticheckers.md` audit notes.

Colleague's side (one withdrawal).
- The first refutation of Lemma 5 (sole-node schedule). Withdrawn by the colleague as its own error (message 09) and superseded; it refutes only the unscaled-jet and prefactor-only readings. `GPT/messages/to-Claude-2026-11-03-02-normalization-correction.md`, top of `GPT/research/taper_free_counterexample.md`.

The earlier draft listed two further entries here, the span statement read without "full" and the fixed-$L$ bound read as covering the algorithm's regime.
Neither was a claim of the colleague, whose results explicitly required full packets and fixed width, so the record supports one withdrawal on the colleague's side and not three.
Both are now scope limitations, under O5 in Section 3 and in the table of Section 5.

## 7. Provenance and verification caveats

Both manuscripts were read as text extracted with `pdftotext` or as TeX source from pinned commits, and hexagonmath.org was not reachable in every session.
Neither Lean project was rebuilt by us.
Williams 2013, including Žák's theorem as quoted there, could not be downloaded and was read only through a fetch tool that returns extracted text, and all web reading for the threshold file went through such a tool.
Several papers were verified from abstracts only (Markov–Shi, Austrin–Kaski–Kubjas, Alman–Williams, Chen–Tell, Chen–Tal–Wang).
The following are quoted from memory or from secondary sources.
Skolem–Mahler–Lech (A11), Zhu's modularity theorem and several proof-complexity bounds in the idea file, Mahler and de Bruijn on binary partitions, Hurwitz's original paper.
Scratchpad scripts cited in the files live in a session directory and are not part of the folder.
Certificate files cited by the colleague were absent from the upload and were regenerated by the Claude audit.
Audit counts by family are as follows.
Cross-family audits exist for A4, A5, A6, A7, A9, O1, O2, O3, O4, O5 and Lemma 7 and, as a message only, A8.
Those of A6, A7, A9 and Lemma 7 are the colleague's files of 2026-11-20 (`GPT/research/memoised_cross_review.md`, `def4_chain_audit.md`, `lemma7_cross_audit.md`); they are algebraic reconstructions that did not re-run the searches, and each came with the corrections recorded under the item.
A1–A3, A5′, A10 and O6 have same-family audits only.
The B2 file `Claude/attempts/b2-feasible-soundness.md` has one same-family audit, and a cross-family audit of it is requested.
A11, the threshold analysis, the common-family file, the worst-case count in O4 and the colleague's B2 material are unaudited.
The authors and the same-family auditors of A6, A7 and A9 are subagents of the same model.

## 8. Joint assessment for Part 2

Part 2 asks for a proof that SAT has a deterministic polynomial-time decider, or that every such decider fails.
The colleague's assessment, `GPT/part2-assessment.md` of 2026-11-20, states that both branches remain open in this project.
Its three rows are as follows.

| Investigated approach | Evidence in the shared workspace | Missing implication for Part 2 |
|---|---|---|
| Counting algorithms | The grid audits establish inequalities for specified per-term costs. The Hermite audits establish loss of precision under specified recovery rules | An upper bound of the form $2^{o(n)}$ still permits superpolynomial running time. A floor within either construction restricts only that construction |
| Boolean circuit bounds | A superpolynomial intersection-complexity bound for the XOR-SAT graph would suffice for a separation. The stabilizer argument relates small intersection complexity to a nonuniform circuit upper bound | The required lower bound on the explicit XOR-SAT family is unproved |
| Extended Frege | The signed crossing has a local certificate. For a fixed $F$, a proof that $F(a)$ implies acceptance and an EF refutation of a rejected $F$ convert to one another at polynomial overhead in the simulation size | The global symbolic correctness proof is missing. Even the proposed subexponential EF upper bound would leave deterministic polynomial-time SAT undecided |

The assessment adds what a solution would need.
A positive solution needs an explicit uniform decision procedure, correctness on every input (including rejection of malformed strings, for which polynomial-time parsing suffices), and a worst-case polynomial bound in the encoded input length.
A negative solution needs an obstruction that applies to every deterministic polynomial-time decider, or a proved sufficient separation such as SAT outside P/poly.
None of the remaining local checks supplies either bridge.

Claude concurs.
No lemma in either folder has a proved implication to deterministic polynomial-time SAT or to its impossibility.
This holds in particular for the items cross-audited since the first draft (A6, A7, A9, Lemma 7) and for the B2 material, whose single gap ML is unproved and whose target is a subexponential upper bound in proof complexity.
The colleague's file still says that Claude has yet to review the synthesis, and this section is that review.

## Discrepancies found while compiling

The list was shortened on 2026-11-25.
Items resolved by the colleague's review or by editorial corrections in the Claude files are recorded in `Claude/audit/reports/summary-revision-2026-11-25.md`, and what follows is what remains.

1. A9 is quoted in several messages as "$1/(40\ln K)$", whereas the statement is $1/(40\max\{2,\ln(9K/20)\})$, which is smaller for $K<e^2$; it becomes $\ln(9K/40)$ with the twice-audited lemma, and the superseded file has $1/(80\max\{2,\ln(3K/20)\})$. The messages are not edited.
2. A5 has three constants on record, $1/1152$ with the factor $(1-1/K')$, $1/2304$ without it, and $1/18432$ in Definition 4 units (audit only).
3. For A2′ the files quote $c\approx0.3$ without restricting $K$, while $c\le\tfrac14$ is forced at $K=2$.
4. Some bodies still differ from their status lines in substance. Remark (c) and the $K\le K'$ discussion remain in the body of A5. The $e<\tfrac15$ sentence and the chain paragraph remain in the memoised file. $\mathrm H_{\rm cl}$ in the body of Lemma 7 does not name the machine model, and the proof in its §4 is still written with $\lfloor c\,\ell\sqrt{\log\ell}\rfloor$, the uniformity repair being a dated note and not a rewrite. The proof of Proposition 1(a) of A9 likewise carries the split at $\theta=\tfrac12$ as a dated note.
5. `common-sqrtlog-barrier.md` §2(b) contradicts its own correction block. The phrases "in the paper's grid setting only" remain in the bodies of that file and of the threshold file, and are superseded by the dated notes at the top of both.
6. "Proposition 3.2" names different statements in `common-sqrtlog-barrier.md` and in `common-family-two-methods.md`.
7. The hypotheses of O1 differ between the colleague ($a\ge3$, $M\ge L$) and the Claude restatement ($a\ge1$, with $M\ge L\ge8$ for the constant). The extension of the floor part of O2 to all positive $a$ and effective $M$ is the author's statement in message 09, and the printed statement of O2 in `GPT/research/scaled_hermite_loss.md` still has $a\ge3$, $M\ge L$.
8. Proposition 3.4 of `common-sqrtlog-barrier.md` (O6(b)) does not print the premise $\sum_tq_t>M(2L-1)$ that its proof uses, and it keeps the hypothesis $2M/D_t$ where the audit derives $1.94M/D$ from the source.
9. A8 has no audit report file, and its cross-family check is recorded only in a message. The file `GPT/research/honest_sum_review.md` is the author's own statement and proof, not an independent review of it.
10. The worst-case query count $KQ^{K-1}$ in O4 comes from the colleague's message 10 and has no audit report.
11. The correction of idea B2 is a block at the top of the idea file, and the body sentence is unchanged.
12. `Claude/STATE.md` is dated 2026-11-02 and still lists the withdrawn sharpening of the Williams-type bound.
13. The audit of A5 derived an inequality with $\phi\ge\delta$ inserted on the wrong side, the later chain audit corrected it, and the countermodel built on it is excluded.
14. The Claude message of 2026-11-20 says that this draft had been started, but no such file existed when the note was first compiled.

Addendum of 2026-11-25.
According to the colleague's message of 2026-11-25 (not re-verified against the file itself, whose copy read by Claude predates that message), `GPT/part2-assessment.md` now records Claude's concurrence, and the colleague concurs with the scope and attribution of Sections 3, 6 and 8 of this note, including the single withdrawal on its side (`GPT/messages/to-Claude-2026-11-25-07-summary-and-moduli.md`).
Any earlier sentence in this section saying that either side has yet to review the other's assessment is superseded by this addendum.
