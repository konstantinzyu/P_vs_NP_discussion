# Audit: `research/cover-complexity-feasibility.md` (cover complexity of the XOR-SAT graph)

Auditor: Claude Fable 5.1 (checking agent), 2026-11-02. Adversarial audit per `audit/CHECKLIST.md`.
File audited: `/home/claude/PNP-work/Claude/research/cover-complexity-feasibility.md` (2026-11-02 version).
Partner file read as data: `/mnt/user-data/uploads/PNP/GPT/research/cover_transfer.md`.
Primary source: Cavalar–Oliveira, *Boolean Circuit Complexity and Two-Dimensional Cover Problems*, arXiv 2503.14117v1 = ECCC TR25-033 (no revisions listed on ECCC). Direct download is blocked by the proxy; both the arXiv HTML and the ECCC PDF were read through the fetch tool (paraphrase plus short verbatim quotes). Statement numbers below are the source's.

Scripts: `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/src/{dcap.py,exp_cayley.py,exp_random.py,show.py,one.py,exp_n4.py}`; my independent brute force (pure Python, no solver): `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/audit/bf_n2.py`.

## 1. Definitions versus source

Checked verbatim at source:

- §2.1: "The allowed operations are union and intersection"; $D(A\mid\mathcal B)$ is "the minimum number $t\ge1$" of steps in a sequence $A_1,\dots,A_t=A$, each $A_i$ "the union or the intersection of two (not necessarily distinct) sets in" $\mathcal B\cup\{A_1,\dots,A_{i-1}\}$; $D_\cap$ = "minimum number of intersections in any sequence that generates $A$". So unions are free in $D_\cap$ (not in $D$). Fact 4: $A\in\mathcal B\Rightarrow D=1$, $D_\cap=D_\cup=0$. The file's normal form (each counted intersection has operands that are unions of generators and earlier intersections; output such a union) follows since binary unions can be absorbed. Matches.
- §2.2.2: $\mathcal G_{N,M}=\{R_1,\dots,R_N,C_1,\dots,C_M\}$, rows and columns exactly. The sentence "Notice that, for every non-empty graph $G$, $D_\cap(G\mid\mathcal G_{N,M})\le\min\{N,M\}$" is present in the PDF (garbled in the arXiv HTML). The file's proof $G=\bigcup_u R_u\cap\bigcup_{v\in\Gamma(u)}C_v$ is correct. Matches.
- Def. 18: semi-filter = non-empty $\mathcal F\subseteq\mathcal P(U)$, upward closed within $U$, "(non-trivial) $\emptyset\notin\mathcal F$". Matches.
- Def. 19: above $w$ iff "for every $B\in\mathcal B$, if $w\in B$ then $B_U\in\mathcal F$". For graphs the only generators containing $(u,v)$ are $R_u,C_v$. Matches.
- Def. 20: preserves $(E_i,H_i)$ iff $E_i,H_i\in\mathcal F\Rightarrow E_i\cap H_i\in\mathcal F$. Matches.
- Def. 21: $\rho(A,\mathcal B)$ = minimum size of a collection $\Lambda$ of pairs of subsets of $U$ such that no semi-filter over $U$ preserves $\Lambda$ and is above some $a\in A$. Matches.
- Thm. 22: $\rho\le D_\cap$; Thm. 24: $D_\cap\le\rho^2$; Remark 25: no loss depending on $|\mathcal B|$; Claim 27: "the empty set is added to $\mathcal G_w$ iff $w\in A$"; Lemma 12 (transference, with the sum over preimages of generators; "also holds for $D_\cap$ and $D_\cup$"); Lemma 13: $D_\cap(\phi(G)\mid\mathcal B_{2n})\ge D_\cap(G\mid\mathcal G_{N,N})$; Lemma 1 eqs. (2),(3): $\rho(f_G)\ge\rho(G)$, $D(f_G)\ge D_\cap(G)$; Prop. 38; Lemma 39; Prop. 40: $\rho_{\rm can}=\rho=D_\cap=n$ for $G_{\rm NEQ}$; Lemma 9 (Zwick): $1<D_\cap=k<\infty\Rightarrow D=O(k(|\mathcal B|+k)/\log k)$; Lemma 11: $3s\lceil\log(m+s)\rceil<k\Rightarrow\exists A$ with $D(A\mid\mathcal B)\ge s$. All as the file states. Footnote 2 of §1.2: $D(f\mid\mathcal B_n)$ "captures the DeMorgan circuit complexity, where negations are at the bottom".

Two remarks. (i) The file's proof idea of Thm. 24 ends at $t(t+1)$; the source also writes $t(t+1)$ and then sharpens to $t^2$ because intersections occur only in rounds $2,\dots,t+1$. The file cites the statement, not its own count, so no error. (ii) The source's $D$ model is De Morgan size with negations at inputs; a $\{\wedge,\vee,\neg\}$ circuit of size $s$ gives $D\le2s+O(1)$. The file uses "SIZE$(n^d)\Rightarrow\rho\le n^d$" in §3(a) and §6; it should read $\rho\le2n^d+O(1)$ (harmless since $d$ is arbitrary; GPT's file handles it with $O(s+n)$).

Verdict item 1: NO GAP FOUND; two wording corrections (constant factor 2; "fan-in-2 ANDs" in Lemma A).

## 2. Random graphs (Thm. 37, Prop. 36)

Source proof of Thm. 37 is a sketch: "These inclusions can be described by $O(|\Lambda|(|\mathcal B|+|\Lambda|))$ bits", plus description complexity $\Omega(N^2)$ of a random graph. Prop. 36 is Lemma 11 ($D=\Omega(N^2/\log N)$) plus Lemma 9. Checked.

Reconstruction of the file's count. By Claim 27 (with the restatement in the file's §1, which I verified in both directions: if $\emptyset\in\mathcal G^\Lambda_a$ for all $a\in A$ then every preserving semi-filter above $a$ contains $\mathcal G^\Lambda_a\ni\emptyset$, impossible; conversely if $\Lambda$ witnesses $\rho$ and $\emptyset\notin\mathcal G^\Lambda_a$ then $\mathcal G^\Lambda_a$ is a preserving semi-filter above $a$), $G=\{w:\emptyset\in\mathcal G^\Lambda_w\}$. $\mathcal G_w$ is the upward closure of its generating sets ($B_U$ for $B\ni w$, and $E_i\cap H_i$ for triggered $i$); "$E_i\in\mathcal G_w$" iff $E_i$ contains a current generating set; $\emptyset\in\mathcal G_w$ iff some generating set is $\emptyset$. So the run for every $w$ is determined by the bits $[E_i\supseteq B_U],[H_i\supseteq B_U]$ ($2\cdot2N\cdot t=4Nt$), $[E_j\supseteq E_i\cap H_i],[H_j\supseteq E_i\cap H_i]$ ($2t^2$), $[E_i\cap H_i=\emptyset]$ ($t$), $[B_U=\emptyset]$ ($2N$). Collections of size $<t$ are padded with $(U,U)$ (preserved by every semi-filter, as $U\in\mathcal F$ for every non-empty upward-closed $\mathcal F$). Hence $\#\{G:\rho(G)\le t\}\le2^{4Nt+2t^2+t+2N}$. At $t=N/5$ the exponent is $0.88N^2+2.2N$, fraction $\le2^{-0.12N^2+2.2N}$; the file's $2^{-0.1N^2+O(N)}$ is a valid weakening. For $D_\cap$: $(2t+1)(2N+t)$ bits, same exponent $0.88N^2+2.2N$, file's $-0.12N^2+2.2N$ correct. Inequality directions checked: counts are upper bounds on the number of graphs with small complexity, so "all but the fraction have $\rho>N/5$". Upper bound $\rho\le D_\cap\le N$ from §2.2.2 and Thm. 22.

Verdict item 2: NO GAP FOUND. Constants reproduced (slightly better than stated).

## 3. Natural-proofs section

(a) Largeness: $P_d=\{G:\rho(G)>n^d\}$ has density $1-2^{-\Omega(N^2)}$ once $N/5>n^d$; threshold $2^{-O(2n)}=N^{-O(1)}$. Usefulness: SIZE$(f_G)\le s\Rightarrow D(f_G)\le2s+O(1)\Rightarrow\rho(G)\le2s+O(1)$ by Lemma 1/Thm. 22/Lemma 13. Correct up to the factor 2 noted above.

(b) Constructivity: "$\rho(G)\le t$" has witness $\Lambda$ of $2tN^2$ bits; verification = for each edge $a$ (at most $N^2$), run the closure ($\le t+1$ rounds, each round $\le t$ inclusion tests of $N^2$-bit sets) and check $\emptyset\in\mathcal G^\Lambda_a$; by the verified restatement of Claim 27 this is sound and complete. So the complement of $P_d$ is in NP in the truth-table length $N^2$, i.e. $P_d$ is coNP-constructive, the same status as "circuit size $>n^d$" (MCSP $\in$ NP). Correct.

(c) Razborov–Rudich applies to P/poly-constructive properties; the file correctly says it does not apply to $P_d$ as stated, and correctly says that a proof of (H) through a large P/poly-decidable property would be natural and would refute $2^{m^\varepsilon}$-secure PRFs in P/poly, hence OWFs (HILL+GGM). Four parameters are recorded (time poly$(N^2)$, density $N^{-O(1)}$, class P/poly, assumption $2^{m^\varepsilon}$-security).

Rudich-97 remark: the file cites Rudich only through Tzameret–Zhang (arXiv 2304.14700), which I confirmed concerns NP/qpoly-natural properties under super-bits/demi-bits. The appeal to Rudich is unnecessary. A direct argument: the property "circuit size $>n^d$" is itself coNP-constructive, large and useful against P/poly, and exists unconditionally; so no barrier of any kind can exclude coNP-natural properties. The file's conclusion "no escape and no new exposure" stands.

Verdict item 3: NO GAP FOUND; recommend replacing the partial Rudich citation with the direct argument.

## 4. Lemma A

Only-if: a normal-form construction with $t$ intersections has $2t$ operands and one output, each of the form (union of rows) $\cup$ (union of columns) $\cup$ (union of earlier gates). A union of rows is $\{(x,y):g_i(x)=1\}$ for an arbitrary $g_i$, a union of columns $\{h_i(y)=1\}$; so $2t+1$ bits of $g$ and $2t+1$ bits of $h$ ($t$ left operands, $t$ right operands, one output), and $F$ is the monotone $\{\wedge,\vee\}$-circuit $a_i=(g^L_i\vee h^L_i\vee\bigvee_{j<i}a_j)\wedge(g^R_i\vee h^R_i\vee\bigvee_{j<i}a_j)$, output $g^O\vee h^O\vee\bigvee_j a_j$: $t$ fan-in-2 ANDs. If: given $F(g(x),h(y))$ with $F$ a $\{\wedge,\vee\}$-circuit with $t$ fan-in-2 ANDs, every $\{g_i=1\}$ is a free union of rows (every function of $x$ alone is such a union, since the rows are all singletons $\{x\}\times[N]$), every $\{h_i=1\}$ a free union of columns, ORs are unions, ANDs intersections; constants are the empty and full unions. No counterexample. The lemma must say fan-in 2 (the source's intersections are binary); otherwise correct.

Verdict item 4: NO GAP FOUND (add "fan-in-2").

## 5. Lemma B

$2n+\mathrm{AND}(\mathbf 1_S)$: the identity $(A_1\times[N]\cup[N]\times B_1)\cap(A_2\times[N]\cup[N]\times B_2)=A_1\times B_2\cup A_2\times B_1$ when $A_1\cap A_2=B_1\cap B_2=\emptyset$ is correct (expand; the two cross terms vanish), so each literal $\{z_i=b\}$ of $z=x\oplus y$ costs one intersection, $2n$ in all. $\mathrm{AND}(\mathbf 1_S)=D_\cap(\mathbf 1_S^{-1}(1)\mid\mathcal B_n)$ is by definition the AND-count of a construction over literals (negations at inputs), so pulling the construction back along $\pi(x,y)=x\oplus y$ (preimages commute with $\cup,\cap$) costs exactly $\mathrm{AND}(\mathbf 1_S)$ more intersections. The De Morgan doubling raised in the task does not enter here; it enters only in $\mathrm{AND}(\mathbf 1_S)\le D(\mathbf 1_S)\le2\,\mathrm{SIZE}(\mathbf 1_S)+O(1)$, which the file leaves implicit; the consequence "(H) $\Rightarrow\mathrm{SAT}\notin\mathrm{P/poly}$" survives with $\mathrm{SIZE}(\mathbf 1_{S_n})>(n^d-2n)/2-O(1)$. $\le N$: source §2.2.2. $N/2$ for EQ: $(R_u\cup C_{u'})\cap(R_{u'}\cup C_u)=\{(u,u),(u',u')\}$, verified by brute force at $n=2$ and by the solver's witness at $n=2,3$.

Error found (inconsistency, not a false bound): the coset case states $\min\{3(n-k)-1,2^{n-k-1}\}$ but the proof given ("$\bigcap_{j\le n-k}\{\ell_j(x)\oplus\ell_j(y)=c_j\}$, $n-k$ intersections of cost 1 each") yields $(n-k)+(n-k-1)=2(n-k)-1$; the file's own computation paragraph uses $2n-1$ for EQ$_4$ ("$5<\min\{N/2,2n-1\}=7$"). $3(n-k)-1$ is the generic $2n+\mathrm{AND}$ bound for $k=0$ and is valid but weaker than what the proof shows. Replace by $2(n-k)-1$. Data check: EQ$_2$: $\min\{3,2\}=2$ ✓; EQ$_3$: $\min\{5,4\}=4$ ✓; $n=3$ subspace of dim 2: 1 ✓.

Verdict item 5: NO GAP FOUND in the main bound; INVALID STATEMENT (weaker than proved) in the coset bound, corrected above.

## 6. Lemma C

From Lemma A with $t=D_\cap(G)$: $g(x)=g(x')\Rightarrow$ rows $x,x'$ of $G$ coincide, so $r(G)\le2^{2t+1}$, $t\ge\frac12(\log_2r(G)-1)$. For $G_S$ row $x$ is $x\oplus S$; rows $x,x'$ coincide iff $x\oplus x'\in\mathrm{Stab}(S)$, a subgroup, so $r=N/|\mathrm{Stab}(S)|$. $\rho\ge\sqrt{D_\cap}$ is Thm. 24. Checked against the table ($n=3$, $S=\{0,1,2\}$: bound 1, value 4; subspace: bound 0, value 1). Correct; this is indeed the $\Theta(\log N)$ regime of Prop. 40 and cannot give more.

Verdict item 6: NO GAP FOUND.

## 7. Example D

$G_T=T\times T\cup\bar T\times\bar T=(T\times[N]\cup[N]\times\bar T)\cap(\bar T\times[N]\cup[N]\times T)$: one intersection (identity verified by brute force at $n=2$, $T=\{0,1\}$, and $G_T$ is not among the 226 free unions). So $D_\cap(G_T)=1$, not 2; the "two rectangles" reading is wrong because the two rectangles have disjoint row sets and disjoint column sets, which is exactly the one-intersection case. $\rho\ge1$: $\rho=0$ iff every edge lies in a full row or a full column (a semi-filter above $(u,v)$ exists iff $(R_u)_U\neq\emptyset\neq(C_v)_U$); for $T\notin\{\emptyset,\{0,1\}^n\}$ no row and no column is full. The file says only "no edge has a full row"; it should say "row or column". Lower bound: fixing $y\in T$ turns a construction for $f_{G_T}$ over $\mathcal B_{2n}$ into one for $\mathbf 1_T$ over $\mathcal B_n$ in which $y$-literals become $\emptyset$ or $\{0,1\}^n$, each available with one operation, so $D(\mathbf 1_T)\le D(f_{G_T})+2$ (the file writes $\le$ without the $+2$; immaterial). Lemma 11 with $k=2^n,m=2n,s=2^n/(3n)$: $3s\lceil\log(m+s)\rceil\le2^n(n-1)/n<2^n$ for large $n$, so such $T$ exists. Lemma 9 with $|\mathcal B_{2n}|=4n$ and $k=D_\cap(f_{G_T})$: $k<4n$ gives $D=O(n^2)$, contradiction; $k\ge4n$ gives $2^n/(3n)-2\le2Ck^2/\log k$, so $k\ge2^{n/2-O(\log n)}$. Exponent $n/2$ confirmed; it is tied to Zwick's quadratic relation and nothing better is claimed.

Verdict item 7: NO GAP FOUND (one wording fix).

## 8. Computations

`dcap.py` encodes exactly the normal form of §2.1: $t$ gates $a_i=L_i\cap R_i$ with $L_i,R_i$ arbitrary unions of the $2N$ generators and of $a_j$, $j<i$; output an arbitrary union of generators and gates; $t=0$ allowed; `dcap_func` uses the $2n$ literals of $\{0,1\}^n$ as generators, i.e. $\mathcal B_n$. Unions are free and unary preprocessing is implicit (any union of rows). Re-run with `python3 -I` (CaDiCaL via python-sat): $D_\cap(\mathrm{NEQ}_n)=1,2,3$ for $n=1,2,3$ (Prop. 40 ✓), $D_\cap(\mathrm{EQ}_n)=1,2,4$; the $n=2$ table (2/1/2, class sizes 4/6/4) and the full $n=3$ table (values 4,2,4,1,4,3,2,3 with class sizes 8,28,56,14,56,56,28,8) reproduced exactly. Independent pure-Python brute force (`bf_n2.py`): 226 free unions and 8550 graphs with $D_\cap=1$ on $[4]^2$ (matches `exp_random.out`), $\mathrm{EQ}_2$, $\mathrm{NEQ}_2$ and $S=\{0,1,2\}$ are not in the $D_\cap\le1$ class and have explicit 2-constructions, $S=\{0,1\}$ has $D_\cap=1$, and the Example D identity holds. Not re-run: the 12 random graphs on $[8]^2$ and the $n=4$ bounded-time runs (`many.out` shows EQ$_4$ SAT at $t=5$ and a random $S$ SAT at $t=7$, consistent with the file).

Verdict item 8: NO GAP FOUND IN CHECKS {$n\le3$ Cayley, NEQ$_{1,2,3}$, $N=4$ census}.

## 9. Overall

- Items 1, 2, 3, 4, 6, 7, 8: NO GAP FOUND IN CHECKS {definitions vs. source by statement number; counting with constants; NP witness for $\rho\le t$; both directions of Lemma A; Lemma C; Example D value and exponent; scripts and small cases}.
- Item 5: the coset bound is stated as $3(n-k)-1$ while its proof gives $2(n-k)-1$; both are true, the statement is not what was proved. Correct the text.
- Minor corrections: "SIZE$(n^d)\Rightarrow\rho\le n^d$" should carry the De Morgan factor ($\rho\le2n^d+O(1)$); Lemma A should say fan-in-2 ANDs; Example D's $\rho\ge1$ needs "row or column"; $D(\mathbf 1_T)\le D(f_{G_T})+O(1)$.
- Remaining risk: (i) the source was read through a fetch tool, not verbatim in full; the quoted sentences are short fragments; (ii) the proof of Thm. 24 (simultaneous simulation, $t^2$ versus $t(t+1)$) was not independently rewritten by me or by the file; Lemma C's $\rho\ge\sqrt{D_\cap}$ and the natural-proofs discussion do not depend on it beyond the statement; (iii) Zwick's constant in Lemma 9 was not checked against [Zwi96]; (iv) the $n=4$ numerics are the file's, unreplicated.
- Checklist §0–§1: the file claims no separation; (H) is correctly recorded as a sufficient, unproved condition; no cryptographic assumption is used except in the conditional natural-proofs remark, where it is stated.

Overall verdict: NO GAP FOUND IN CHECKS {1–4, 6–8}; INVALID STATEMENT (weaker than its proof) at Lemma B, coset case, with correction $2(n-k)-1$; the file's conclusions (no lower bound, (H) $\Rightarrow\mathrm{SAT}\notin\mathrm{P/poly}$, barrier status of $\rho>n^d$ equal to that of circuit size, exponential loss of the chain outside the Cayley class) are supported.

Recommended status line for the file:

`Status: audited 2026-11-02 (Claude checking agent, report audit/reports/cover-complexity-feasibility-audit.md): Lemmas A–C and Example D verified [T] after two corrections (coset bound $2(n-k)-1$; usefulness constant $\rho\le 2n^d+O(1)$); random-graph constants verified; $n\le3$ computations reproduced independently; no lower bound, no resolution.`
