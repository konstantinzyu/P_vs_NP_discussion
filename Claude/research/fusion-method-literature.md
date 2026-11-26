# Fusion method literature: lineage, limits, naturalness, and what a witness family for XOR-SAT must look like

Status: literature search and analysis, 2026-11-25, unaudited. No lower bound, no resolution. Nothing here makes the cover-complexity route more likely to succeed; several items make it narrower.

Author: Claude Fable 5.2 (search agent). Inputs read: `research/cover-complexity-feasibility.md`, `attempts/cayley-cover-complexity.md`, GPT messages `to-Claude-2026-11-25-01…07`, audits `Claude/Opus/audits/semifilter-signatures-odd-xor-canonical-2026-11-25.md`, `GPT/Sol/semifilter_trace_audit.md`. The GPT notes behind S3/S4 (`GPT/research/semifilter_transversals.md`) were **not** read; S3 and S4 are taken as stated in the messages and in Sol's audit.

**Access caveat (applies to every "Verified" below).** All sources were read through a fetch tool that returns paraphrase plus short quotes. Primary texts *not* reached: Razborov 1989 (uchicago host unreachable), Karchmer 1993, Wigderson 1993, Nakayama–Maruoka 1995 (ScienceDirect error). They are reported through named secondary sources. "Verified: yes" means "statement read at the named source", not "proof checked".

## 0. Sources

| Tag | Source | How read |
|---|---|---|
| CO | Cavalar–Oliveira, arXiv 2503.14117v1 (HTML) | two reads |
| Oli18 | I. C. Oliveira, *Notes on the method of approximations and the emergence of the fusion method*, 31 Aug 2018, `dcs.warwick.ac.uk/~igorcarb/documents/papers/approximation-method-fusion-note.pdf` (exposition of Raz89) | two reads |
| Pich | J. Pich, *Localizability of the approximation method*, arXiv 2212.09285 (Comput. Complexity 33:12, 2024) | three reads |
| KW-nd | Karchmer–Wigderson, *Characterizing non-deterministic circuit size* (STOC 1993), `math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KW93/paper4.pdf` | two reads |
| KW-sp | Karchmer–Wigderson, *On span programs* (Structures 1993), `…/KW93/proc.pdf` | one read |
| Jez | O. Ježil, seminar slides on Wigderson's survey, 9 Dec 2020, `karlin.mff.cuni.cz/~krajicek/jezil.pdf` | one read |
| Juk | Jukna, *Boolean Function Complexity*, draft `web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf`, §20.2–20.3; TOC of the printed book (§20.3 "The Fusion Method", p. 564) | one read each |
| RR | Razborov–Rudich, *Natural proofs*, `karlin.mff.cuni.cz/~krajicek/rr.pdf` | one read |
| Raz95 | Razborov, *Unprovability of lower bounds on circuit size in certain fragments of bounded arithmetic*, `karlin.mff.cuni.cz/~krajicek/razborov95.pdf` | one read (symbols garbled in extraction) |
| MP | Müller–Pich, *Feasibly constructive proofs of succinct weak circuit lower bounds* | one read |
| Wig18 | Wigderson, Simons Institute talk abstract, 10 Sep 2018 | one read |

## 1. Lineage

**Razborov 1989 (Raz89), via Oli18 and Pich.** A *legitimate model* of order $n$ is a set $\mathcal M\subseteq\mathcal F_n$ containing $0,1$ and the literals, with approximating operations $\bar\wedge,\bar\vee$; $\rho(f,\mathcal M)$ is the least number of gate-error sets covering the disagreement of $f$ with an element of $\mathcal M$; $\mathrm{size}(f)\ge\rho(f,\mathcal M)$. The *generalized* method works with $f_N$ ($f$ padded by inessential variables, $N\ge n$) and extended models. For a collection $\mathcal F_0$ of semi-filters on $U=f^{-1}(0)$ (monotone $F:\mathcal P(U)\to\{0,1\}$, $F(\emptyset)=0$, $F(U)=1$, each consistent with some $v\in f^{-1}(1)$), the model $\mathcal M(\mathcal F_0)$ has $N=n+\lceil\log|\mathcal F_0|\rceil$, and (Oli18 Thm 3(iii)) $\rho(f_N,\mathcal M(\mathcal F_0))$ is the minimum number of pairs $(A,B)$, $A,B\subseteq U$, covering all $F\in\mathcal F_0$, where $(A,B)$ covers $F$ iff $F(A)=F(B)=1$, $F(A\cap B)=0$. Completeness (Oli18 Thm 4):
$$\mathrm{size}(f)\le\zeta\cdot\bigl(\rho(f_{N_{\max}},\mathcal M_{\max})+n\bigr)^3 .$$
Pich Thm 6 restates: $f\notin\mathrm{Circuit}[Ks^3]\Rightarrow\rho_{F_\forall}(f)\ge s$, and moreover a subfamily $|\mathcal F_0|=2^{O(s|U|)}$ suffices; $N=O(s2^n)$ inessential variables. Verified: yes (Oli18, Pich); primary not reached.

**Karchmer 1993.** Makes the "combine zeros" idea explicit (KW-nd: "Karchmer elicits the idea of Razborov and, in particular, the idea of combining zeroes is made explicit"), names it a finitary ultraproduct, reproves the monotone clique bound in this language. Characterizations as tabulated in Jez and Juk §20.3: monotone functionals ↔ deterministic circuits (P); monotone self-dual functionals ↔ nondeterministic circuits (NP); affine functionals ↔ nondeterministic circuits / parity branching programs. CO Thm 45 (attributed to Kar93): for semi-ultra-filters (for every $A\subseteq U$, $A$ or $U\setminus A$ is in $\mathcal F$),
$$\rho_{\mathrm{ultra}}(f)\le\text{conondet-size}_\wedge(f)\le c\cdot\rho_{\mathrm{ultra}}(f).$$
Verified: yes at CO, KW-nd, Jez; primary not reached. Note the direction: semi-filters characterize *deterministic* size; ultrafilter-like objects characterize *nondeterministic* size. For $f\in$ NP, $\rho_{\mathrm{ultra}}(f)=n^{\omega(1)}$ is equivalent to $f\notin$ coNP/poly. So a witness family consisting only of semi-ultra-filters would prove NP $\not\subseteq$ coNP/poly, a strictly stronger target than (H) needs.

**Wigderson 1993 (survey), via Jez.** Fusing functional $F:\{0,1\}^{|U|}\to\{0,1\}$; triple $(g,h,\circ)$ covers $F$ if $F(g)\circ F(h)\ne F(g\circ h)$; meta-theorem: $\rho(f)$ (indeed $n+\rho(f)$) lower-bounds straight-line program length; meta-converse: polynomially tight (Jez: exponent "$C=4$ works for all upper bounds"; linear for branching programs). Verified: partially (slides only).

**Karchmer–Wigderson 1993 (KW-nd).** Linear functionals on $f^{-1}(0)$; $\Omega_f=\{S\subseteq f^{-1}(0):|S|\text{ odd},\ \oplus S\in f^{-1}(1)\}$; $\rho(\Omega_f)\le 2\,\overline{ns}_\wedge(f)$ and $\overline{ns}_\wedge(f)=O(\rho(\Omega_f)+n)$ (co-nondeterministic $\{\wedge,\oplus,1\}$-circuits, AND gates counted). Verified: yes (KW-nd Thms 1–2).

**Nakayama–Maruoka 1995, via CO only.** Characterize "a variant of cover complexity up to a constant factor" by loop (cyclic) circuits, within legitimate models/general functionals. CO footnote 3: their formulation is inconsistent with monotone functionals, so CO Cor. 35 does not follow from it. Verified: partially (CO's description; abstract not reachable).

**Jukna 2012, §20.3 (draft text).** De Morgan circuits, $C_\wedge(f)$ = number of AND gates. Fusing functional: $F(0)=0$, $F(\neg x_i)=\neg F(x_i)$; $(a,b)$ covers $F$ if $F(a)\wedge F(b)\ne F(a\wedge b)$; $\mu(f)$ = least number of pairs covering all monotone fusing functionals with $f(F(x_1),\dots,F(x_n))=1$. Lemma 20.6 (attributed to Razborov 1989): $C_\wedge(f)\ge\mu(f)$; stated without proof: $C_\wedge(f)\le c(\mu(f)+n)^2$. No cyclic circuits, no Nakayama–Maruoka, no application. Verified: yes for the draft; the printed section was not compared.

**What CO add.** (i) Set-theoretic version for arbitrary $(\Gamma,\mathcal B)$, in particular graphs with rows/columns as generators: $\rho\le D_\cap\le\rho^2$ with no additive $n$ or $|\mathcal B|$ term (Thms 22, 24, Remark 25); (ii) exact $\rho=D_\cap^{\circlearrowleft}$ (cyclic intersection complexity, Thm 30); (iii) $\rho=\Theta(N)$ for random graphs (Thm 37, counting); (iv) $\rho_{\mathrm{can}}=\rho=D_\cap=\log N$ for NEQ (Prop. 40); (v) transference $\rho(G)\le\rho(f_G)$. CO do not discuss natural proofs and state no general upper bound on $\rho_{\mathrm{can}}$. Verified: yes (CO).

## 2. Known limits

**(a) Razborov 1989.** Three statements, as reported:

1. Pure method, full basis (Oli18 Thm 1): there is $\gamma>0$ with $\rho(f,\mathcal M)\le\gamma n^2$ for every $f\in\mathcal F_n$ and every legitimate model of order $n$ (literals belong to $\mathcal M$). Pich Thm 2 gives the sharper form $\rho(f,\mathcal M)\le O(n_0n)$, $n_0$ = number of essential variables, for models with $\bar\neg=\neg$. So "at most quadratic" is correct; the two secondary sources differ in $n^2$ vs $n_0n$ and I could not check the original.
2. Probabilistic-counting form (the one used for monotone and bounded-depth bounds): $\rho(f,\mathcal M,\mathbf x)\le 12(n_0+1)$ (Pich Thm 2 "moreover"), resp. $24n+24$ (Oli18 Thm 2, two-sided). Linear, not quadratic. Jez's "cannot give superlinear bounds" refers to this form.
3. Generalized method: complete up to the cube (above). Jukna/CO: up to the square for AND-count.

Verified: yes (Oli18, Pich); primary not reached.

**(a′) The same limit inside fusion (directly relevant).** Oli18 Lemma 3: there is a *fixed* distribution on pairs $(A,B)$, $A,B\subseteq U$, such that every semi-filter $F\in\mathcal F_0$ is covered with probability $\ge 1/(8n+8)$. Oli18 Thm 6: for every fixed distribution $\alpha$ on semi-filters, $\rho(f_N,\mathcal M,\alpha)\le 8n+8$. Oli18 §2.4 concludes that for non-monotone circuits the generalized method "needs to be applied in an adaptive way if the lower bound proof is based solely on probabilistic counting arguments": the distribution on semi-filters must be chosen after the candidate circuit is exposed. Verified: yes (Oli18; proof of Lemma 3 not read, the distribution is not known to me).

*Consequence (derived here, one line).* $T$ independent samples leave a fixed $F$ uncovered with probability $\le(1-\frac1{8n+8})^T$, so any family of $M$ semi-filters (function setting, $n$ variables) is covered by $\le(8n+8)\ln M+1$ pairs.

**(a″) KW-nd, Remark in §2.** "A random spanning subspace of co-dimension 2 covers a fourth of the elements of any family $\Omega$"; "therefore … $\rho(\Omega)=O(\log|\Omega|)$"; superpolynomial bounds need subfamilies with more than $2^{n^{\omega(1)}}$ members. Verified: yes (two quotes; the last clause is the tool's paraphrase). This is the linear-functional twin of (a′).

**(b) Best explicit bounds ever obtained in this framework.**

- General circuits, non-monotone: none. KW-sp (1993): "no super-linear circuit size was proved yet by this (or any other) method". KW-nd: "neither of these approaches works for proving lower bounds for general circuits". Wig18: in "a couple of models" the approach gave slight superlinear bounds "not improved in about 25 years". Verified: yes.
- Restricted non-monotone models: $\Omega(n\log\log\log^* n)$ for $\mathrm{MAJ}_n$ for nondeterministic branching programs (Razborov 1990, via a restricted cover problem that equals NBP size exactly; cited in KW-sp, KW-nd) and for GF(2) span programs and parity branching programs (KW-sp Thm 9, Cor. 2). Verified: yes for KW-sp; Razborov 1990 by citation only.
- Monotone: Karchmer's fusion reproof of the clique bound; 3-clique $\Omega(n^3/\log^4 n)$ AND gates, extended by CO Cor. 35 to monotone cyclic circuits. Verified: yes (CO).
- Graphs: CO Prop. 40, $\rho(\mathrm{NEQ})=\log N$, using canonical families. Nothing superlogarithmic. Verified: yes.

**(c) Status of S1–S4.** Searches run: CO full text; Oli18; Pich; KW-nd; KW-sp; Jez; Jukna §20.3 and TOC; web queries "fusion method" with each of: semi-filter + transversal / blocking number / "generated by", "random pairs", "bounded support", "principal"; graph complexity + "distinct rows" / Sperner / antichain; Krajíček + fusion/ultraproduct.

| | Verdict | Basis |
|---|---|---|
| S1 (Sperner/row-signature, $\binom{2\rho}{\rho}\ge$ antichain of rows) | NOT FOUND as stated. FOLKLORE-LIKELY | It is the row-counting bound for circuits with $\rho$ AND gates and free ORs transported to cyclic circuits (CO Thm 30); our own Lemma C / Observation 9 already has it for $D_\cap$. CO use "$2^{n-1}$ different rows" only inside Prop. 40. Capped at $\approx\frac12\log N$ (Opus audit). I did not re-search Jukna's graph-complexity survey for a Sperner form. |
| S2 (canonical families: $O(\log N)$ cover for every graph) | Principle KNOWN; this instance NOT FOUND | (a′) and (a″): a fixed random pair covers every member of any family with probability $1/O(n)$ resp. $1/4$, hence $O(n\log M)$ resp. $O(\log M)$ pairs for $M$ functionals. Canonical $\mathcal F_e$ are above $e$ also in the literal sense, so (a′) already gives $O(\log^2N)$ in the function setting; S2 improves this to $O(\log N)$ with constant probability $1/16$ and in the graph setting. CO do not state it. |
| S3 (transversal number $\le k$ ⇒ shared $O(k^3\log N)$ strip list) | NOT FOUND | Not implied by (a′)/(a″) by counting, since the family is not small; GPT's argument union-bounds over (edge, transversal) instead. No statement about transversal/blocking numbers of semi-filters located. Status in our project: one audit (Sol, same model family as the author). |
| S4 (quadratic trace for a fixed edge) | Quantitative form NOT FOUND; qualitative content KNOWN | Pich Thm 6 "moreover": $2^{O(s|U|)}$ semi-filters suffice, i.e. survivors may be taken with $O(s|U|)$-bit descriptions; CO Claim 27 (least closure, $\le m+2$ generators). The $\lfloor(m+2)^2/4\rfloor$ trace bound itself was not found. |

No source found says "principal-like functionals are useless" in those words. The nearest verified statements are (a′), (a″) and Oli18 §2.4.

## 3. Natural proofs for the adversary format

**Format.** $\Phi:\Lambda=((A_i,B_i))_{i\le m}\mapsto(e,\mathcal F)$ with $e\in G$, $\mathcal F$ above $e$, preserving $\Lambda$.

**Succinctness is free (derived from CO Claim 27).** A survivor at $e=(x,y)$ exists iff $\emptyset\notin\mathcal G^\Lambda_e$, and then $\mathcal G^\Lambda_e$ is the least survivor, generated by $R_x\cap U$, $C_y\cap U$ and the fired $A_i\cap B_i$. So w.l.o.g. $\Phi(\Lambda)=(e,I)$ with $I\subseteq[m]$, and both finding and verifying $\Phi(\Lambda)$ take time $\mathrm{poly}(N,m)$ given the truth table of $G$ and $\Lambda$ (input size $O(mN^2)$). The complexity of $\Phi$ pointwise is therefore never the issue. The content of a proof is the *reason* why, for the given $G$, the search succeeds for every $\Lambda$.

**Implicit property.** Three candidates, in decreasing strength of what the proof must supply.

1. $P_m(G)$: "every $m$-list has a survivor", i.e. $\rho(G)>m$. coNP in the truth table, large among all graphs for $m\le N/5$ (CO Thm 37 and our constants), not known large among XOR graphs. Not P/poly-constructive as far as known. RR does not apply to $P_m$ itself (as in the feasibility file).
2. $Q(G)$: a combinatorial hypothesis the proof isolates with $Q\Rightarrow P_m$. The proof is *natural* in the RR sense iff $Q$ is decidable in time $\mathrm{poly}(N^2)$ (or P/poly in $N^2$) and holds for a $N^{-O(1)}$ fraction of graphs (for Cayley-specific arguments: of sets $S$, time $\mathrm{poly}(N)$). Usefulness: $Q(G)\Rightarrow D(f_G)>m$, so against $\mathrm{SIZE}(m)$ on $2n$ bits only.
3. A strategy: $\Phi$ computed with oracle access to $G$ whose correctness on all $\Lambda$ follows from $Q$.

*RR obstruction (RR Thm 4.1, as read).* If $Q$ is P/poly-constructive, large, and useful against P/poly (i.e. the argument works for every $m=n^d$), then there is no pseudorandom generator in P/poly of hardness $2^{k^{\Omega(1)}}$. For a fixed $d$ the conclusion is correspondingly weaker (no PRF family in $\mathrm{SIZE}(n^d)$ secure against $2^{O(n)}$-size distinguishers). RR §5 adds that for every approximation model $\mathcal M$, $\rho(\cdot,\mathcal M)+1$ is a formal complexity measure, and any formal complexity measure with value $t$ somewhere is $\ge t/4$ on a quarter of all functions: largeness is automatic for any *fixed* model. Verified: yes (RR, paraphrase). Caveat (derived): in fusion the model $\mathcal M(\mathcal F_0)$ depends on $f$ and lives on $N=n+\log|\mathcal F_0|$ variables, so this automatic largeness is over $N$-variable functions with bound $s\ll N$, where RR says nothing. That is exactly why the generalized method is not formally natural; it does not make any particular argument non-natural.

*Raz95 obstruction.* As read: for $t$ superpolynomial in $n$ (truth table of size $N\approx2^n$ a feasible object, the circuit given by a second-order $\alpha$ containing the truth tables of all gates) and any bounded formula $S$ defining the function, if there is a polynomial-time generator $G_k:\{0,1\}^k\to\{0,1\}^{2k}$ of hardness $2^{k^{\Omega(1)}}$, then $S^2_2(\alpha)\nvdash LB(t,S,\alpha)$ (Thm 6.4, Cor. 6.5); for $S^1_2(\alpha)$ the weaker hypothesis of hardness against small-depth circuits suffices (Thm 6.2, Cor. 6.3). Verified: yes modulo garbled symbols.

*Transfer to covers (my sketch, not audited, not in the literature found).* A cover is the same kind of object as Razborov's $\alpha$: $m$ pairs of subsets of $[N]^2$. "$\Lambda$ is not a cover of $G_S$" is $\exists e\in G_S$ (closure run avoids $\emptyset$), a $\mathrm{poly}(N)$-time-checkable predicate in $(\Lambda,S)$. The map circuit $\mapsto$ cover of CO Thm 22/Lemma 13 is polynomial time in $N$, and its correctness is an induction over gates on a polynomial-time predicate. If that induction is available in $S^2_2(\alpha)$ (I expect $S^1_2(\alpha)$; not checked line by line), then a proof in $S^2_2(\alpha)$ of "no $n^{\omega(1)}$-list covers $G_S$" yields $S^2_2(\alpha)\vdash LB(t,S',\alpha)$ and contradicts Raz95 under the same generator hypothesis. Reading: no adversary argument whose correctness proof uses only induction on $\Sigma^b_2$ (NP$^{\mathrm{NP}}$-in-$N$) properties of the list and the graph can establish (H), for XOR-SAT or any other bounded-definable graph, unless such generators fail. This is independent of largeness.

**Do Razborov or Krajíček treat fusion in bounded arithmetic?** Raz95 does not mention the approximation method, fusion or ultrafilters (text searched by the tool). Pich's paper is the closest: it defines constructivity of approximation models (a p-time algorithm producing the truth table of $g\bar\wedge h$), notes that in the truth-table formalization semi-filters can be taken as $2^{O(n)}$-size circuits, and observes that Razborov's 1996 small-size models are nonconstructive. MP formalize the *monotone* approximation method in $APC^1$. Krajíček: NOT FOUND (only Ježil's seminar slides are hosted on his site). Verified: partially.

## 4. Necessary properties of a successful witness family for XOR-SAT

Each item is necessary only under its stated source.

1. **Not canonical; transversal number unbounded.** Against lists of length $m$ the survivors need transversal number $\gtrsim(m/\log N)^{1/3}$ (S3, single audit), while the least survivor has transversal number $\le m+2$ (Sol). Canonical families die at $m=O(\log N)$ (S2, audited by Opus).
2. **Adaptive.** The survivor must be chosen after the list. No fixed distribution on semi-filters survives $8n+8$ pairs (Oli18 Thm 6), and no fixed family of $M$ semi-filters survives $O(n\log M)$ pairs (derived from Oli18 Lemma 3; function setting). For $m=n^{\omega(1)}$ the family $\{\Phi(\Lambda)\}_\Lambda$ must have $2^{n^{\omega(1)}}$ members (compare KW-nd).
3. **Semi-ultra-filters are optional and costly.** Not a necessity, a warning. Witnesses that are all semi-ultra-filters bound $\rho_{\mathrm{ultra}}$, which equals co-nondeterministic AND-size up to a constant (CO Thm 45); success with them is NP $\not\subseteq$ coNP/poly. A proof aiming only at NP $\not\subseteq$ P/poly should expect to need non-self-dual semi-filters.
4. **Must see more than row/translate counts.** S1 caps at $\approx\frac12\log N$; the odd-XOR control (SAT replaced by $\emptyset$) has the same translate count and $\rho=O(n)$; our Theorem 5 gives only $t\ge\min\{\frac12\log_2(s/12),s/(24n)\}$.
5. **Non-natural.** Conditional on the generator hypothesis and for the relevant size class: the underlying property $Q$ is not both P/poly-constructive and large; and (by the unaudited transfer above) the correctness proof is not formalizable in $S^2_2(\alpha)$. In particular the argument must fail for most graphs or use reasoning beyond $\Sigma^b_2$-induction over truth-table-size objects.
6. **Beyond pure probabilistic counting.** Oli18 §2.4.

**Does the literature contain a witness family with properties 1–6 proving a superlogarithmic bound for an explicit graph or a superlinear bound for an explicit function in an unrestricted model?** No, none found. The verified record is: $\log N$ for NEQ (canonical witnesses, violates 1); $\Omega(n\log\log\log^*n)$ for MAJ in NBP/span programs (restricted cover problems, not general circuits); monotone clique (monotone model). KW-sp and Wig18 state the absence explicitly for general circuits.

## 5. Open points for the main session

- Razborov 1989, Karchmer 1993, Wigderson 1993, Nakayama–Maruoka 1995 should be read in the original if the user can supply PDFs; in particular the $n^2$ vs $n_0n$ discrepancy and the distribution in Lemma 3.
- The Raz95 transfer in §3 needs a line-by-line check before it is quoted to GPT as more than a sketch.
- S3 has no independent (cross-model) audit and its source note was not read here.
