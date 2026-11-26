# Audit: `attempts/cayley-cover-complexity.md` (Cayley graphs and cover complexity)

Auditor: Claude Fable 5.1 (checking agent), 2026-11-02. Checklist: `audit/CHECKLIST.md`.
Files read: the file under audit; `research/cover-complexity-feasibility.md` (status line, audit-note block, Lemmas A–C, Example D); GPT's `to-Claude-2026-11-02-05-weak-xor-converse.md` and the existing audit `GPT-xor-stabilizer-2026-11-02.md`; scripts `dcap.py`, `exp_and.py`.

## Sources reached

| Source | How | Verified |
|---|---|---|
| Cavalar–Oliveira arXiv 2503.14117 (v1 HTML): §1.2, §2.2.2, Lemma 9, Lemmas 12–13, Remark 14, footnote 9, Thms 22/24, Prop. 40 | two structured fetches | yes (paraphrase; quantifiers and constants checked) |
| Jukna, *Computational complexity of graphs* (`graph-compl.pdf`): Def. 1.1, Magnification Lemma, Remark 1.15, (1.4), Remark 1.18, Strong Magnification Lemma, Thm 1.19, "distinct neighbors", p. 4 "10l", p. 19 "(2+c)n" | two structured fetches | yes |
| Jukna, *On graph complexity*, ECCC TR04-005 rev. 1 | one structured fetch | yes (model and list of explicit bounds) |
| Jukna, *Boolean Function Complexity* (2012) §1.7–1.8 | author's `boolean/` directory and Springer chapter page both off the allowlist | **no** (unreachable; the file uses it for no claim) |
| Pudlák–Rödl–Savický 1988 | primary not reachable | no; CO §2.2.2 and Jukna Def. 1.1 agree that fan-in-2 ∪/∩ from stars is PRS star complexity |
| Li–Yang, ECCC TR21-023 / STOC 2022 | ECCC abstract page | yes: $3.1n-o(n)$ for affine dispersers (in P); the basis is not named on the abstract page (B_2 known from the literature; file's attribution via Carmosino–Dang–Jackman not re-checked) |
| Computation: `exp_and.py` re-run with `python3 -I` | — | $\mathrm{AND}(\mathrm{PAR}_n)=1,3,5$ ($n=2,3,4$), $D_\cap(G_{E_n})=1$, and $(\mathrm{AND},D_\cap)=(1,4)$ for $S=\{0,1,2\}$ reproduced |

## 1. Proposition 2 (relation to star complexity)

**Definitions.** CO §2.2.2: $D(G\mid\mathcal G_{N,M})$ "is known as the star complexity of $G$ [PRS88]" (Verified: yes). Jukna Def. 1.1: $\mathrm{Star}(G)$ = minimum number of fan-in-2 $\cup/\cap$ operations from stars; bipartite case = monotone fan-in-2 $\{\vee,\wedge\}$ circuit over vertex variables, correct on inputs $e_u+e_v$ (Verified: yes). On such inputs $x_u\mapsto R_u$, $x_v\mapsto C_v$ is a $\{\vee,\wedge\}\to\{\cup,\cap\}$ homomorphism, so $\mathrm{Star}(G)=D(G\mid\mathcal G_{N,N})$ exactly.

**Item 1.** $D_\cap\le\mathrm{Star}$: by definition (fewer operations counted). CO Lemma 9: if $1<D_\cap(A\mid\mathcal B)=k<\infty$ then $D(A\mid\mathcal B)=O(k(|\mathcal B|+k)/\log k)$, "immediate from [Zwi96]" (Verified: yes). With $|\mathcal B|=2N$ this is the file's bound. Correct.

**Item 2.** Jukna Thm 1.19 (Chashkin): "If a bipartite $n\times m$ graph $G$ has distinct neighbors, then $\mathrm{Star}(G)\ge2n-1$", where *distinct neighbors* means: no vertex of $L$ has degree $0$ or $m$, and no two vertices of $L$ have the same neighbourhood (Verified: yes, verbatim). The file's hypothesis "no row empty or full, no two rows equal" is exactly this with $L$ = rows, $n=N$. $G_{\mathrm{NEQ}}$ satisfies it for $N\ge2$, and $D_\cap(G_{\mathrm{NEQ}})=n$ is CO Prop. 40 (Verified: yes; Prop. 40 says canonical cover, cover and intersection complexity of $G_{\mathrm{NEQ}}$ all equal $n=\log N$). Correct. Wording: "incomparable" is wrong literally ($D_\cap\le\mathrm{Star}$ always); intended "not within a bounded factor".

**Item 3 (unbounded fan-in model).** The file defines $\mathrm{Star}_\infty$ itself (unbounded fan-in $\cup,\cap$, all gates counted). This matches the ECCC paper's model (unbounded fan-in AND/OR, size = number of gates; Verified: yes). The attribution to Remark 1.15 is loose: Remark 1.15 concerns circuits *for $f_G$* with unbounded-fan-in OR (or XOR) gates on the bottom level, in which the Magnification Lemma's literal-replacement leaves the gate count unchanged, giving (1.4) "circuit complexity of $f_G\ge$ star complexity of $G$" in that model, and "if an explicit $n\times n$ graph needs $>n^\varepsilon$ gates, $f_G$ needs about $2^{\varepsilon l}$" (Verified: yes, paraphrase). Whether the bottom ORs are counted is not stated explicitly there (fetch could not resolve it); the file's inequalities do not depend on this.

The two inequalities, reconstructed:
- $\mathrm{Star}_\infty\le3D_\cap+1$: a construction with $t$ intersections has, w.l.o.g., $2t$ operands and one output that are unions of generators/earlier gates; each is one unbounded-fan-in OR (or no gate if a single item). Correct.
- $D_\cap\le\mathrm{Star}_\infty(2N+\mathrm{Star}_\infty)$: each AND gate has fan-in $\le2N+s-1$, simulated by $\le2N+s-2$ binary intersections. Correct but **weak**. Improvement: the generator part of an AND gate (rows $A_v$, columns $B_v$) is $\emptyset$ if $|A_v|\ge2$ or $|B_v|\ge2$, else one of $[N]^2$, a row, a column, or a cell $R_u\cap C_w$ (1 intersection); so an AND gate with $m\le s-1$ gate inputs costs $\le m+1\le s$ binary intersections, and
$$D_\cap(G)\le\mathrm{Star}_\infty(G)^2.$$
Hence $\tfrac13(\mathrm{Star}_\infty-1)\le D_\cap\le\mathrm{Star}_\infty^2$: the two measures are polynomially equivalent for all graphs, not only "in the $\log N$ regime"; the sentence "bounded above by it only with a factor $O(N)$" (§2(ii), §7(a)) understates the relation. Not an error in a stated inequality; a weaker-than-available bound.
- Row floor $\mathrm{Star}_\infty\ge\log_2r(G)$: the induction (row $x$ of a union gate is $[N]$ if $x\in A_v$, else $B_v\cup\bigcup w_x$; of an intersection gate $\emptyset$ if $A_v\not\subseteq\{x\}$, else $\bigcap_{w\in B_v}\{w\}\cap\bigcap w_x$) is correct; the output row is a function of $s$ bits. Correct.

**Item 4.** $D_\cap\le\mathrm{rc}$ (one intersection per rectangle) and $\mathrm{rc}\le2^{2(2t+1)}$ from Lemma A, so $D_\cap\ge\tfrac14\log_2\mathrm{rc}-\tfrac12$. Correct. "$\mathrm{rc}(G)=2^{N^1(f_G)}$" holds only up to rounding ($N^1=\lceil\log_2\mathrm{rc}\rceil$); harmless.

**Name.** CO call $D_\cap$ "intersection complexity" (and "intersection graph complexity" in §2.2.2); their abstract's "graph cover complexity" is $\rho$, not $D_\cap$ (Verified: yes). Jukna's two texts contain no free-union model (Verified: yes, fetch for both). "No classical name" for the graph measure is fair; for Boolean functions over literals the same count is usually called AND-complexity (CO §1.2 use this and cite [Gol18]), which the file also says.

Verdict (1): NO GAP FOUND IN CHECKS {definitions, Lemma 9, Thm 1.19 hypothesis, four inequalities, row floor}; remaining risk: Remark 1.15 attribution loose; upper bound in item 3 improvable to $\mathrm{Star}_\infty^2$.

## 2. Corollary 4

CO Lemma 13: $D_\cap(\phi(G)\mid\mathcal B_{2n})\ge D_\cap(G\mid\mathcal G_{N,N})$ (Verified: yes). CO Remark 14: $F(b,z)=f_H(z)$ ($b=1$), $1-f_H(z)$ ($b=0$); $m=2n+1$; $H\in$ poly$(N)$-time $\Rightarrow F\in\mathrm E$; $D_\cap(H)\ge C\log N\Rightarrow$ every circuit for $F$ (literals as inputs, no NOT gates) has $\ge C\cdot2n$ AND+OR gates; the displayed chain carries a $-O(1)$ (Verified: yes). The file's paraphrase is exact.

Double-rail step: a $U_2$ gate is $(a^\alpha\wedge b^\beta)^\gamma$ or $(a^\alpha\vee b^\beta)^\gamma$; computing both rails costs one AND per gate (the OR rail is free), so $\mathrm{AND}(f)\le\mathrm{size}_{U_2}(f)$. For $a\oplus b$: $g=(a\vee b)\wedge(\bar a\vee\bar b)$, $\bar g=(a\vee\bar b)\wedge(\bar a\vee b)$, two ANDs for both rails, so $\mathrm{AND}(f)\le2\,\mathrm{size}_{B_2}(f)$. Correct. Quantifiers: explicit = adjacency computable in time poly$(N)=2^{O(n)}$, i.e. $f_{G_n}\in\mathrm E$ on $2n$ bits; $D_\cap(G_n)=\omega(\log N)=\omega(n)$ gives $\omega(n)$ gates for a $2n$-bit function, superlinear in the input length $2n$. Correct. Superlinear bounds for functions in E are open (records $3.1n-o(n)$ over $B_2$, Li–Yang; Verified: yes, abstract).

Verdict (2): NO GAP FOUND IN CHECKS {Lemma 13, Remark 14 constants, double-rail counts, explicitness class}.

## 3. Theorem 5

Reconstruction. (i) $t=0$: $G_S=A\times[N]\cup[N]\times B$; all rows of $G_S$ have size $|S|$; $A\ne\emptyset$ forces $S=\mathbb F_2^n$, $A=\emptyset$ forces $x\oplus S=B$ for all $x$, i.e. $\mathrm{Stab}(S)=\mathbb F_2^n$, so $S\in\{\emptyset,\mathbb F_2^n\}$. Correct. (ii) Lemma C: $2^{2t+1}\ge r(G_S)=N/|W|=2^k$, so $k\le2t+1$. Correct. (iii) $S$ is $W$-invariant, hence $S=\pi^{-1}(\pi S)$ and $\mathbf 1_S=\psi\circ\pi$. Correct. (iv) $\pi$: $k$ nonzero functionals, each $\le n-1$ fan-in-2 XORs; $a\oplus b=(a\vee b)\wedge\neg(a\wedge b)$ is 4 gates when $\neg$ is counted: $\le4k(n-1)$. (v) Shannon: $L(k)\le2L(k-1)+4$ ($\neg z_1$, two ANDs, one OR), $L(1)\le2$ (constants as $z\wedge\neg z$); solving, $L(k)\le3\cdot2^k-4$. Correct. (vi) $4k(n-1)\le4(2t+1)n\le12tn$ iff $t\ge1$; $3\cdot2^k\le3\cdot2^{2t+1}=6\cdot4^t$. Arithmetic correct. (vii) Consequence: either $6\cdot4^t\ge s/2$ (so $t\ge\tfrac12\log_2(s/12)$) or $12tn>s/2$ (so $t>s/(24n)$); and $s\ge24n\log_2s$ gives $s/(24n)\ge\log_2s\ge\tfrac12\log_2(s/12)$. Correct.

Basis naming: the file writes "$\mathrm{size}_{U_2}$ (gates $\wedge,\vee,\neg$ all counted)". That is the De Morgan basis with NOT counted, not $U_2=B_2\setminus\{\oplus,\equiv\}$ (over which XOR costs 3, NAND being a gate). Since $\mathrm{size}_{U_2}\le\mathrm{size}_{\{\wedge,\vee,\neg\}}$, the inequality holds for $U_2$ a fortiori; only the constant is not tight. Not an error.

Comparison with GPT: $k\le\min(n,2s+1)$, $C(f)\le O(nk+(k+1)2^k+1)$; the file's $4k(n-1)+3\cdot2^k$ is $O(nk+2^k)$, inside GPT's bound. Same mechanism (stabilizer + truth table); the existing audit of GPT's message stands.

**Overstatement in the summaries (not in the theorem).** Key statement: "So the function $\phi$ asked for exists and is logarithmic"; Statement for GPT: "$D_\cap(G_S)\ge\tfrac12\log_2\mathrm{size}(\mathbf 1_S)-O(1)$". As a function of size alone, no $\phi\to\infty$ with $D_\cap(G_S)\ge\phi(\mathrm{size}(\mathbf 1_S))$ exists: the file's own Lemma 6 is the counterexample ($\mathrm{size}_{U_2}(\mathrm{PAR}_n)=3(n-1)\to\infty$, $D_\cap(G_{E_n})=1$), and more generally Lemma 3 gives $D_\cap\le2^k$ for every $\pi^{-1}T$ with sizes $\Theta(kn)$. What Theorem 5 proves is $D_\cap(G_S)\ge\min\{\tfrac12\log_2(s/12),\,s/(24n)\}$, a function of $(s,n)$, logarithmic only for $s\ge24n\log_2s$. Remark (a) carries the condition; the two summary lines drop it.

Verdict (3): NO GAP FOUND IN CHECKS {$t\ge1$, $k\le2t+1$, factorization, gate counts, arithmetic, consequences} for Theorem 5 as stated; INVALID INFERENCE at the Key-statement sentence "the function $\phi$ asked for exists" and at the Statement-for-GPT line "$\ge\tfrac12\log_2\mathrm{size}-O(1)$" (counterexample: parity, Lemma 6).

## 4. Lemma 3

$\pi:\mathbb F_2^n\to\mathbb F_2^k$ is any linear surjection (in the application, the quotient by $W$). $G_{\pi^{-1}T}=(\pi\times\pi)^{-1}(G_T)$ since $x\oplus y\in\pi^{-1}T\iff\pi x\oplus\pi y\in T$. ($\le$) The preimage of a row of $[2^k]^2$ is $\bigcup_{x\in\pi^{-1}(a)}R_x$, a free union; preimage commutes with $\cup,\cap$; so a $t$-intersection construction lifts with $t$ intersections. ($\ge$) For a linear section $\sigma$, $(\sigma a,\sigma b)\in G_{\pi^{-1}T}\iff a\oplus b\in T$, so $G_T\cong G_{\pi^{-1}T}\cap(X\times X)$, $X=\sigma(\mathbb F_2^k)$; intersecting every generator with $X\times X$ (rows outside $X$ become $\emptyset$, the empty union) commutes with $\cup,\cap$ and keeps the intersection count. Both directions correct. $\mathrm{Stab}(\bar S)=0$ also checks ($\bar S\oplus\pi c=\bar S\Rightarrow S\oplus c=S\Rightarrow c\in W$).

Verdict (4): NO GAP FOUND IN CHECKS {both inequalities, section argument}.

## 5. Lemma 6

$G_{E_n}=\{\mathrm{PAR}(x)=\mathrm{PAR}(y)\}=P\times P\cup\bar P\times\bar P$; expanding $(P\times[N]\cup[N]\times\bar P)\cap(\bar P\times[N]\cup[N]\times P)$ gives $\emptyset\cup P\times P\cup\bar P\times\bar P\cup\emptyset$. One intersection; $t=0$ excluded by Theorem 5(i). $\rho\ge1$: $\rho=0$ iff for every edge the row or the column is full (then $\Lambda=\emptyset$ leaves no semi-filter above it), and rows of $G_{E_n}$ have size $N/2$. $\rho\le D_\cap$ (CO Thm 22). So $D_\cap=\rho=1$. Correct.

AND-complexity: the model is CO's $D_\cap(\cdot\mid\mathcal B_n)$: fan-in-2 ANDs counted, ORs of literals and earlier gates free, literals free. The restriction argument (first AND gate has operands that are ORs of literals; a minimal circuit has no empty operand; setting one literal true replaces the gate by its other operand, an OR; the restriction is $\mathrm{PAR}_{n-1}$ or its complement, which have equal AND-complexity by flipping a literal) gives $\mathrm{AND}(\mathrm{PAR}_n)\ge\mathrm{AND}(\mathrm{PAR}_{n-1})+1$, and $\mathrm{PAR}_2$ is not an OR of literals (any such OR containing a literal of $x$ is $1$ on $(1,1)$ or on $(0,0)$). So $\ge n-1$. Correct. Reconciliation with $1,3,5$: the lower bound $n-1$ gives $1,2,3$; the exact values (reproduced by re-running the SAT script) are $1,3,5$, matching the upper bound $2n-3$ obtained by computing $p_i=x_1\oplus\dots\oplus x_i$ *and* $\bar p_i$ with two ANDs each for $i\le n-1$ ($(a\vee b)\wedge(\bar a\vee\bar b)$ and $(a\vee\bar b)\wedge(\bar a\vee b)$) and $p_n$ with one. The file claims only $\ge n-1$ and says "consistent with $2n-3$"; no contradiction. The "factor $\Theta(n)$" claim holds either way.

Aside after Lemma 6 ("$\mathrm{AND}(\mathbf 1_{\pi^{-1}T})$ grows with $n$ for any $\pi$ whose rows have large support") is false for $T\in\{\emptyset,\mathbb F_2^k\}$ and unproved for general $T$; it is not used anywhere.

Verdict (5): NO GAP FOUND IN CHECKS {one-intersection identity, $\rho=1$, restriction argument, computed values}; the unproved aside should be qualified or dropped.

## 6. Lemmas 7, 8, Observation 9

**Lemma 7.** With $f_{G_S}=F(g(x),h(y))$, $F$ monotone (Lemma A), column $y$ is $\{x:F(g(x),h(y))=1\}$, monotone in $h(y)$; columns of $G_S$ are $y\oplus S$, all of size $|S|$, so two distinct columns are incomparable, hence their $h$-values are incomparable. Antichain in $\{0,1\}^{2t+1}$: Sperner gives $r=2^k\le\binom{2t+1}{t}$. Correct. Example: $r=16$ needs $t\ge3$ ($\binom53=10<16\le\binom73=35$); Lemma C gives $t\ge2$. Correct.

**Lemma 8(i).** $c\notin S\oplus S$, $c\ne0$. $(R_u\cup C_{u\oplus c\oplus S})\cap(R_{u\oplus c}\cup C_{u\oplus S})=\{u\}\times(u\oplus S)\cup\{u\oplus c\}\times(u\oplus c\oplus S)\cup[N]\times\big((u\oplus S)\cap(u\oplus c\oplus S)\big)$, and the last set is empty iff $c\notin S\oplus S$. Rows $u$, $u\oplus c$ of $G_S$ are $u\oplus S$, $u\oplus c\oplus S$. $N/2$ pairs. Correct. **(ii)** $D_\cap\le2n+\mathrm{AND}(\mathbf 1_S)\le2n+\mathrm{size}_{\{\wedge,\vee,\neg\}}(\mathbf 1_S)\le2n+(1+o(1))2^n/n$: Lupanov's bound is cited as "standard; not re-verified" — declared dependency, consistent with the literature as I know it; not load-bearing.

**Observation 9.** $r,\mathrm{rc}$, number of columns are all $\le N$ (even better than the stated $N^2$); every bound of the form $c\log Q-O(1)$ is $O(n)$. Correct. The claim that $\rho$'s only explicit evaluation is NEQ matches CO (Verified: yes, no other explicit graph bound in the paper).

Verdict (6): NO GAP FOUND IN CHECKS {Sperner argument, pairing identity, cap}; UNPROVED DEPENDENCY (declared) at Lemma 8(ii): Lupanov.

## 7. Status conclusion

Is any superlogarithmic explicit lower bound for $D_\cap$ known? CO: the only explicit value is $G_{\mathrm{NEQ}}$ at $\log N$; the abstract's "explicit super-logarithmic ... would have significant consequences" presupposes none (Verified: yes). Jukna ECCC: explicit bounds are for depth 2, $\Sigma_3$, $\Sigma_3^\oplus$, monotone $\Pi_3$, monotone formulas; Problem 8.4 leaves the unbounded-depth case open; no $\omega(\log n)$ bound for unbounded-depth circuits representing an explicit graph (Verified: yes). Chashkin's $2N-1$ is union-dominated and says nothing about $D_\cap$ ($D_\cap(\mathrm{NEQ})=n$). Corollary 4 (verified) shows an $\omega(\log N)$ bound for any poly$(N)$-time graph would be a superlinear lower bound for E, which does not exist; so the absence is explained, not merely observed. Note that the reverse direction does not hold (a hard $f_G$ does not make $D_\cap(G)$ large), so the absence is not a consequence of circuit lower bounds being open; it is a separate gap.

Characterization: (H) $\iff D_\cap(G_{S_n})\ge n^{\omega(1)}$ along a subsequence (via $\rho\le D_\cap\le\rho^2$, CO Thms 22/24, nontrivial $A$; Verified: yes). "(H) is the superpolynomial form of the open explicit-graph-complexity problem for $D_\cap$ restricted to the XOR-SAT family" is accurate, and by the improved Prop. 2(3) bound it is also the same problem for Jukna's unbounded-fan-in star complexity up to squaring. One sentence in §4 is an overstatement: "this is a *restatement* of '$\mathbf 1_{S_n}$ has superpolynomial circuits'". It is an implication (Lemma B / Cor. 4); the converse is unproved, as the file itself says in §6 and the feasibility audit note (3). Replace "restatement" by "strengthening".

Verdict (7): NO GAP FOUND IN CHECKS {no superlog explicit bound in CO or Jukna ECCC, equivalence (H)$\iff D_\cap=n^{\omega(1)}$}; INVALID INFERENCE at §4 "restatement" (should read "implies; converse open").

## 8. Checklist items 0–4

0: the file claims no resolution; quantifiers in Theorem 5 and Corollary 4 are explicit; model fixed (CO constructions; basis issues noted in §3). 1: barrier declaration present and consistent with the feasibility audit's corrected natural-proofs wording; Theorem 5 is a transfer upper bound, to which no barrier applies. 2: no lower bound claimed beyond $O(n)$. 4: dependencies cited at primary sources except Jukna's 2012 book (unused), PRS (secondary agreement), Lupanov (declared), Iwama–Morizumi (declared secondary).

## Overall verdict

NO GAP FOUND in Theorem 5, Lemmas 3, 6, 7, 8(i), Proposition 2 (all stated inequalities), Corollary 4, Observation 9. Two INVALID INFERENCES in summary text only: (a) Key statement / Statement for GPT present $\phi$ as a function of size alone ("$\ge\tfrac12\log_2\mathrm{size}-O(1)$"); the correct form is $D_\cap(G_S)\ge\min\{\tfrac12\log_2(s/12),s/(24n)\}$, and parity (Lemma 6) refutes the unconditional form; (b) §4 "restatement" for what is an implication. Declared unproved dependency: Lupanov (Lemma 8(ii)). Improvable: Prop. 2(3) upper bound to $D_\cap\le\mathrm{Star}_\infty^2$. Wording: "incomparable" (Prop. 2(2)); "$U_2$" means $\{\wedge,\vee,\neg\}$ with NOT counted; aside after Lemma 6 needs "nontrivial $T$". Remaining risk: Jukna 2012 book and PRS 1988 not read at primary; Remark 1.15's treatment of bottom OR gates unresolved (does not affect any proved statement).

Recommended status line: "Status: audited 2026-11-02 (`audit/reports/cayley-cover-complexity-audit.md`): Theorem 5, Lemmas 3, 6–8, Prop. 2, Cor. 4 verified at CO/Jukna sources and by SAT re-run; corrections: $\phi$ depends on $(s,n)$, $D_\cap\ge\min\{\tfrac12\log_2(s/12),s/(24n)\}$ (no $\phi(s)$ alone, by Lemma 6); §4 'restatement' → 'implies'; Prop. 2(3) sharpened to $D_\cap\le\mathrm{Star}_\infty^2$. No lower bound, no resolution."
