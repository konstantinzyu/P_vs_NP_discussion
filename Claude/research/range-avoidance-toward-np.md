# Range avoidance toward NP: verified statements, obstacles, and the exact gap

Status: unaudited (no audit of any kind as of 2026-11-13; the verdict lines in this file are self-declared, not audit outcomes).

Date: 2026-11-01. Conventions: $\mathrm{SIZE}[s]$ = languages with Boolean circuits of size $s(n)$ for all large $n$ ("a.e."); $L\notin\text{i.o.-}\mathrm{SIZE}[s]$ means $L_n$ has no size-$s$ circuit for all but finitely many $n$; $\mathcal C\not\subseteq\mathrm{SIZE}[s]$ is the weak (i.o.) lower bound. Avoid = range avoidance for $C:\{0,1\}^N\to\{0,1\}^{M}$, $M\ge N+1$; a *single-valued* algorithm for a search problem outputs a canonical solution $y_C$ (or $\bot$) so that $C\mapsto y_C$ is a function. Relativized circuit size $\mathrm{SIZE}^A[s]$ counts an $A$-oracle gate of fan-in $m$ as size $m$ (Wilson's model).

---

## 1. Verified statements

**[Kor21] Korten, "The hardest explicit construction", FOCS 2021, arXiv:2106.00875.**
Thm 9: for fixed $\varepsilon\in(0,1)$, constructing a truth table of circuit complexity $2^{\varepsilon n}$ is complete for APEPP under $\mathrm{P}^{\mathrm{NP}}$ reductions. Thm 10: a $\mathrm{P}^{\mathrm{NP}}$ algorithm for Empty (= Avoid) exists iff $\mathrm{E}^{\mathrm{NP}}$ contains a language of circuit complexity $2^{\Omega(n)}$. Cor 2: $\mathrm{E}^{\mathrm{NP}}$ has a language of complexity $2^{\Omega(n)}$ iff it has one of complexity $2^n/(2n)$. (The i.o./a.e. quantifiers of Thm 10 were not re-read from the body; [RSW22] states both versions.)
Verified: yes (arXiv abstract page, https://arxiv.org/abs/2106.00875).

**[CHR24] Chen–Hirahara–Ren, STOC 2024, arXiv:2309.12912 / ECCC TR23-144.**
Main theorem: some language in $\mathrm{S_2E}/_1$ has circuit complexity $\ge 2^n/n$ (i.o.); same for $\Sigma_2\mathrm E$, $(\Sigma_2\mathrm E\cap\Pi_2\mathrm E)/_1$, $\mathrm{ZPE}^{\mathrm{NP}}/_1$. Thm 1.5: for every $d$, a randomized NP-oracle algorithm that, for infinitely many $n$, on every $C:\{0,1\}^n\to\{0,1\}^{n+1}$ of size $n^d$ outputs a canonical $y_C\notin\mathrm{Range}(C)$ w.p. $\ge2/3$ and otherwise $\bot$ (zero-error pseudodeterministic $\mathrm{FZPP}^{\mathrm{NP}}/_1$, i.o.). "Our proofs relativize."
Verified: yes (https://arxiv.org/abs/2309.12912; https://eccc.weizmann.ac.il/report/2023/144/download).

**[Li24] Z. Li, STOC 2024, arXiv:2310.17762.**
A single-valued $\mathrm{FS_2P}$ algorithm for Avoid "that works for all input size $n$" (no advice). Main theorem: $\mathrm{S_2E}\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$ (a.e. hardness). Corollaries: same for $\Sigma_2\mathrm E\cap\Pi_2\mathrm E$ and $\mathrm{ZPE}^{\mathrm{NP}}$; pseudodeterministic $\mathrm{FZPP}^{\mathrm{NP}}$ constructions.
Verified: yes (https://arxiv.org/abs/2310.17762).

**[CHLR25] Chen–Hirahara–Li–Ren, merged journal version (draft 2025-11-15).**
Thms 1.2/1.3, Cor 1.4: $\Sigma_2\mathrm E\cap\Pi_2\mathrm E$, $\mathrm{S_2E}$, $\mathrm{ZPE}^{\mathrm{NP}}$ $\not\subseteq$ i.o.-$\mathrm{SIZE}[2^n/n]$, each "in every relativised world" (Remark 4.10). §1.1.2: "an $\mathrm{FP}^{\mathrm{NP}}$ algorithm for Range Avoidance would imply near-maximum circuit lower bounds for $\mathrm{E}^{\mathrm{NP}}$, for which relativisation barrier was known [Wil85, Hel86]"; derandomizing the algorithm "would require fundamentally new ideas." Open Problem 1.1: $\Sigma_2\mathrm{EXP}\not\subseteq\mathrm{SIZE}[2^{\varepsilon n}]$, or a relativization barrier for it. No oracle is described in the paper itself.
Verified: yes (https://hanlin-ren.github.io/files/pdf/CHLR_S2E_journal.pdf).

**[Wil85] C. B. Wilson, "Relativized circuit complexity", JCSS 31(2):169–181, 1985.**
As cited: there is an oracle $B$ with $\mathrm{E}^{\mathrm{NP}^B}\subseteq\mathrm{SIZE}^B[O(n)]$, and an oracle $A$ with $\mathrm{NE}^A\subseteq\mathrm{SIZE}^A[O(n)]$. Construction (as reconstructed in [VW23], proof of Thm 11): take a linear-time $\mathrm{E}^{\mathrm{SAT}^A}$-complete machine $M$ running in $2^{cn}$; at stage $n$, fix for each $x\in\{0,1\}^n$ few oracle queries pinning down $M^A(x)$ (counting keeps the fixed set small), choose $z_n$ of length $O(n)$ avoiding all fixed queries, and set $A(z_n x)=M^A(x)$; earlier answers are preserved. The circuit for length $n$ is one oracle gate with $z_n$ hard-wired: size $O(n)$, for every $n$.
Verified: partially. The JCSS/ScienceDirect/ACM pages were not fetchable from this session; the statement and the construction were verified from Vyas–Williams [VW23] (https://people.csail.mit.edu/rrw/itcs23-oracles.pdf: "Wilson's [43] construction of an oracle $B$ such that $\mathrm{E}^{\mathrm{NP}^B}\subset\mathrm{SIZE}[O(n)]^B$"; "there is an oracle $A$ such that $\mathrm{NE}^A\subset\mathrm{SIZE}^A(O(n))$"), and from [CHLR25]'s citation.

**[Hel86] H. Heller, "On relativized exponential and probabilistic complexity classes", Inf. Control 71, 1986.** Cited by [CHLR25] alongside [Wil85]. Verified: no (not fetched; no secondary source stating its oracle result was found).

**[VW23] Vyas–Williams, "On oracles and algorithmic methods for proving lower bounds", ITCS 2023.**
Thm 11: an oracle $A$ with CAPP $\in\mathrm{P}^A$ but $\mathrm{EXP}^{\mathrm{NP}^A}\subseteq\mathrm{P}^A/\mathrm{poly}$ (so the IKW connection does not relativize); in the proof $\mathrm{E}^{\mathrm{NP}^A}\subseteq\mathrm{SIZE}^A[O(n)]$. Thm 12: an oracle with $\mathrm{TIME}^A[2^n]\subseteq\mathrm{SIZE}^A[O(n)]$ and a fast SAT algorithm, explaining the half-exponential barrier.
Verified: yes (PDF above).

**[GLS26] Ghentiyala–Li–Stephens-Davidowitz, "Range avoidance, Arthur–Merlin, and TFNP", STOC 2026, ECCC TR25-210 (rev. 1).**
Thm 1.1 = Thm 5.2: $\mathrm{BPP}^{\mathrm{Avoid}}\subseteq\mathrm{AM}\cap\mathrm{coAM}$ and $\mathrm{prBPP}^{\mathrm{Avoid}}\subseteq\mathrm{prAM}\cap\mathrm{prcoAM}$. Reduction notion (§2.1): randomized polynomial-time Turing reductions, adaptive, polynomially many queries, required to be correct w.p. $\ge2/3$ *whenever the oracle's answers are valid Avoid solutions* (the strongest notion; §5 holds even for the weaker "fixed valid oracle" notion; footnote 8: suffices to be correct w.p. $2/3$ over a uniformly random valid oracle). Corollary: Avoid is not NP-hard under such reductions "unless the polynomial hierarchy collapses (to AM)" [BHZ87]. Second result: under assumptions, a randomized reduction from Avoid to a TFNP problem with success $1-\varepsilon$, $\varepsilon\ge1/\mathrm{poly}$. Tool: an AM protocol upper-bounding $|\mathrm{Range}(C)|$, dual to Goldwasser–Sipser.
Verified: yes (https://eccc.weizmann.ac.il/report/2025/210/ and /download).

**[ILW23] Ilango–Li–Williams, STOC 2023, ECCC TR23-038.** Subexponentially secure iO $\Rightarrow$ (Avoid $\in\mathrm{FP}\Rightarrow\mathrm{NP}=\mathrm{coNP}$). Verified: yes, in literature file 02 (not refetched).

**[CLL24] Chen–Li–Liang, ECCC TR24-182 (rev. 2, June 2026).** $\mathrm{AMEXP}/_{2^{n^{\varepsilon}}}$ requires circuit complexity $2^n/n$; also against circuits with an $\mathrm{AM}\cap\mathrm{coAM}$ oracle; via a quasi-polynomial AM protocol with short advice outputting (i.o.) a canonical element of any dense coAM property. No polynomial-level or NP statement. Verified: yes (https://eccc.weizmann.ac.il/report/2024/182/).

**[KPI25] Korten–Pitassi–Impagliazzo, ECCC TR25-030, FOCS 2025.** $\mathrm{NC}^0_t$-Avoid with stretch $m\gg n^{t/2}$ in $\mathrm{P}$ ($t$ even), $m>n^{t/2-\varepsilon_t}$ in $\mathrm{P}^{\mathrm{NP}}$; near-optimal cell-probe bounds for an explicit $t=4,w=1$ problem $\Rightarrow\mathrm{EXP}^{\mathrm{NP}}\not\subseteq\mathrm{NC}^1$. Nothing on NP. Verified: yes (https://eccc.weizmann.ac.il/report/2025/030/).

**[LT26] Li–Tell, ECCC TR26-233 (Oct 2026).** Conditional time/space/alternation trade-offs from average-case hardness of a low-space Avoid variant; conclusions imply $\mathrm P\ne\mathrm{PSPACE}$. Nothing on circuit lower bounds for NP. Verified: yes (https://eccc.weizmann.ac.il/report/2026/233/).

**[RW26] Ren–Williams, ECCC TR26-118.** $\mathrm{E}^{\mathrm{prMA}}/_1\not\subseteq\mathrm{SIZE}[\Omega(2^n/n)]$ via iterative win-win + Korten's reduction + PCP; no NP/polynomial-level claims. Verified: yes (https://eccc.weizmann.ac.il/report/2026/118/).

**[GLV24] Gajulapalli–Li–Volkovich, ECCC TR24-049.** Thm 1: for all $k$, an explicit $L_k\in\mathrm{O_2P}$ with $L_k\notin\text{i.o.-}\mathrm{SIZE}[n^k]$, obtained by running the single-valued $\mathrm{FS_2P}$ Avoid algorithm [Li24, CHR24] on the generator $\mathrm{PTT}_{n,s}$ (encoding of a size-$s$ circuit $\mapsto$ first $N+1$ truth-table entries); witnesses depend only on $n$, hence $\mathrm{O_2P}$. "Recall that $\mathrm{O_2P}\subseteq\mathrm{P/poly}$"; open: any upper bound such as $\mathrm{O_2P}\subseteq\mathrm{P}^{\mathrm{NP}}$ "would imply explicit fixed-polynomial lower bounds for such classes" (so fixed-polynomial bounds for $\mathrm{P}^{\mathrm{NP}}$ are open). Verified: yes (https://eccc.weizmann.ac.il/report/2024/049/download/).

**[Hit26] Hitchcock, ECCC TR26-068 (May 2026).** $\mathrm{SIZE}[2^n/n]$ is meager in $\mathrm{S_2E}$ (Li's algorithm as a Banach–Mazur strategy). No lowering of the class. Verified: yes (https://eccc.weizmann.ac.il/report/2026/068/).

**Classical.** Kannan 1982: for each $k$, $\Sigma_2\mathrm P\cap\Pi_2\mathrm P\not\subseteq\mathrm{SIZE}[n^k]$, by the win-win "either $\mathrm{NP}\not\subseteq\mathrm{P/poly}$, or Karp–Lipton collapses PH" (Verified: secondary, Fortnow's blog 2004-08). Cai: $\mathrm{S_2P}\subseteq\mathrm{ZPP}^{\mathrm{NP}}$ and (Sengupta) $\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\mathrm{PH}=\mathrm{S_2P}$ (Verified: yes, ECCC TR01-030); the corollary $\mathrm{S_2P}\not\subseteq\mathrm{SIZE}[n^k]$ is attributed to Cai 2007 by [GLV24]. Santhanam 2007 (ECCC TR07-005): Thm 1 $\mathrm{MA}/_1\not\subseteq\mathrm{SIZE}[n^k]$, Thm 14 $\mathrm{prMA}\not\subseteq\mathrm{SIZE}[n^k]$; "there can be no relativizing proof of Theorem 1" (Verified: yes). Search for any 2025–2026 result placing a fixed-polynomial or superpolynomial bound on $\mathrm{NP}$, $\mathrm{P}^{\mathrm{NP}}$ or $\Sigma_2\mathrm P$ via avoidance: none found (ECCC keyword listing, complexity blog 2026-05, arXiv listing).

---

## 2. The obstacle to pushing avoidance down to NP

### 2(a). Why exponential classes get near-maximum bounds and polynomial classes get fixed-polynomial bounds

**Proposition 1 (scaling).** Let $\mathcal A$ be a single-valued algorithm for Avoid, in a function class $\mathcal F$ (e.g. $\mathrm{FS_2P}$), running in time $T(|C|)$. Fix $n$ and a size bound $s=s(n)$; let $N=\lceil c\,s\log s\rceil$ be the encoding length of size-$s$ circuits on $n$ inputs, and assume $N+1\le2^n$. Let $x_1<\dots<x_{N+1}$ be the first strings of $\{0,1\}^n$ and
$$\mathrm{PTT}_{n,s}:\{0,1\}^N\to\{0,1\}^{N+1},\qquad \langle C\rangle\mapsto (C(x_1),\dots,C(x_{N+1})).$$
Put $y=\mathcal A(\mathrm{PTT}_{n,s})$ and $L_n=\{x_i: y_i=1\}$. Then (i) $L_n$ has no circuit of size $s$, since such a circuit $C$ would give $\mathrm{PTT}_{n,s}(\langle C\rangle)=y$; (ii) $x\in L$ is decided by running $\mathcal A$ on $\mathrm{PTT}_{n,s}$, so $L\in\mathcal F\text{-}\mathrm{TIME}[T(\mathrm{poly}(N))]$, and if $\mathcal A$ works on all lengths the bound is a.e.

*Proof of the dichotomy.* Any algorithm must write its $N+1$ output bits, so $T\ge N\ge s$: in time $t(n)$ this method certifies hardness only up to $s\approx t(n)/\log t(n)$. For $t=2^{O(n)}$ one may take $s=2^n/(c'n)$ (then $N<2^n$), which is already near-maximum, giving $\mathrm{S_2E}$ [Li24], and $\mathrm{S_2E}/_1$ i.o. from the i.o. algorithm [CHR24]. For $t=n^{c}$ one gets $s\approx n^{c}$: the language $L_k$ depends on $k$ and is computed in time $n^{O(k)}$, which is [GLV24]'s $\mathrm{O_2P}\not\subseteq\text{i.o.-}\mathrm{SIZE}[n^k]$. A *single* $L\in\mathrm{S_2P}$ outside every $\mathrm{SIZE}[n^k]$ would need $s=n^{\omega(1)}$, hence $N=n^{\omega(1)}$ bits of output, hence superpolynomial time. $\square$

What scaling down loses is the quantifier order: $\forall k\,\exists L_k$ (known) versus $\exists L\,\forall k$ (open). The latter is not a technicality:

**Lemma 2.** If $\mathrm{NP}\subseteq\mathcal C\subseteq\mathrm{PH}$ then $\mathcal C\not\subseteq\mathrm{P/poly}\iff\mathrm{NP}\not\subseteq\mathrm{P/poly}$.
*Proof.* Suppose $\mathrm{NP}\subseteq\mathrm{P/poly}$. First $\mathrm{NP}/\mathrm{poly}\subseteq\mathrm{P/poly}$: if $L$ is accepted by NP machine $M$ with advice $a_n$, the language $\{(x,a):M(x,a)\text{ accepts}\}$ is in NP, so has circuits $D_m$; hard-wire $a_n$. Next $\mathrm{NP}^{\mathrm{P/poly}}\subseteq\mathrm{NP}/\mathrm{poly}$: supply the oracle's circuits (for all query lengths $\le\mathrm{poly}(n)$) as advice. Induction on $i$: $\Sigma_{i+1}\mathrm P=\mathrm{NP}^{\Sigma_i\mathrm P}\subseteq\mathrm{NP}^{\mathrm{P/poly}}\subseteq\mathrm{P/poly}$. Hence $\mathrm{PH}\subseteq\mathrm{P/poly}$. $\square$

So a superpolynomial bound at *any* fixed PH level is already $\mathrm{NP}\not\subseteq\mathrm{P/poly}$; "fixed-polynomial" is exactly the frontier below the full problem.

**Lemma 3 (P = NP-compatibility).** Let $H$ be any statement implied by $\mathrm P=\mathrm{NP}$. Then (i) "$H\Rightarrow\mathrm{NP}\not\subseteq\mathrm{P/poly}$" implies $\mathrm P\ne\mathrm{NP}$; (ii) "$H\Rightarrow\mathrm P\ne\mathrm{NP}$" is equivalent to $\mathrm P\ne\mathrm{NP}$.
*Proof.* (i) If $\mathrm P=\mathrm{NP}$ then $H$, so $\mathrm{NP}\not\subseteq\mathrm{P/poly}\supseteq\mathrm P=\mathrm{NP}$, contradiction. (ii) similarly. $\square$

Every algorithmic hypothesis in this programme is implied by $\mathrm P=\mathrm{NP}$: Avoid $\in\mathrm{FP}^{\mathrm{NP}}$ (then $=\mathrm{FP}$), single-valued $\mathrm{FS_2P}$ / $\mathrm{FZPP}^{\mathrm{NP}}$ algorithms (theorems anyway), Circuit-SAT in time $2^n/n^{\omega(1)}$. Hence **no implication "Avoid-type algorithm $\Rightarrow\mathrm{NP}\not\subseteq\mathrm{P/poly}$" can be proved without proving $\mathrm P\ne\mathrm{NP}$ outright**, and all conclusions actually obtained ($\mathrm{E}^{\mathrm{NP}}$, $\mathrm{S_2E}$ near-maximum bounds; $\mathrm{O_2P}\not\subseteq\mathrm{SIZE}[n^k]$) are consistent with, indeed implied by, $\mathrm P=\mathrm{NP}$ (via Kannan: $\mathrm P=\mathrm{NP}\Rightarrow\Sigma_2\mathrm P=\mathrm P\not\subseteq\mathrm{SIZE}[n^k]$). In particular "$\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$ for all $k$" is a *consequence* of $\mathrm P=\mathrm{NP}$ and carries no information about $\mathrm P$ vs $\mathrm{NP}$.

### 2(b). The relativization test

[CHR24], [Li24], [CHLR25] state that their proofs relativize (Remark 4.10: every theorem holds in every relativized world). Combine with Wilson:

**Proposition 4.** Let $A$ be Wilson's oracle with $\mathrm{E}^{\mathrm{NP}^A}\subseteq\mathrm{SIZE}^A[O(n)]$. Then relative to $A$:
1. $\mathrm{NP}^A\subseteq\mathrm{P}^{\mathrm{NP}^A}\subseteq\mathrm{SIZE}^A[cn]$ for some constant $c$ and all $n$;
2. $\Sigma_3\mathrm P^A\not\subseteq\mathrm{SIZE}^A[n^k]$ and $(\Sigma_2\mathrm P\cap\Pi_2\mathrm P)^A\not\subseteq\mathrm{SIZE}^A[n^k]$ for every $k$ (Kannan relativizes: "$x\in L$ iff the lexicographically first partial truth table on the first $n^{2k}$ strings with no $A$-oracle circuit of size $n^k$ has bit $x$ equal to 1" is $\exists(\Pi_1\wedge\Pi_2)$, i.e. $\Sigma_3^A$, and the counting of oracle circuits is unchanged; the Karp–Lipton collapse relativizes);
3. $\mathrm{S_2P}^A\not\subseteq\mathrm{SIZE}^A[n^k]$ (Cai relativizes) and $\mathrm{S_2E}^A\not\subseteq\mathrm{SIZE}^A[2^n/n]$ [CHLR25].

Consequently $\mathrm{NP}^A\ne\Sigma_2\mathrm P^A$, $\mathrm{P}^{\mathrm{NP}^A}\ne\mathrm{S_2P}^A$, $\mathrm{E}^{\mathrm{NP}^A}\ne\mathrm{S_2E}^A$, and the following are **provably out of reach of relativizing arguments**: $\mathrm{NP}\not\subseteq\mathrm{SIZE}[cn]$ for all $c$; $\mathrm{P}^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[n^2]$ (a fortiori $\mathrm{P}^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[n^k]\,\forall k$, which is open); $\mathrm{E}^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[2^{\varepsilon n}]$; $\mathrm{NE}\not\subseteq\mathrm{SIZE}[cn]$; and the strengthened Karp–Lipton statements "$\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\mathrm{PH}=\mathrm{NP}$" and "$\Rightarrow\mathrm{PH}=\mathrm{P}^{\mathrm{NP}}$" (false relative to $A$ by 1–2). [BFT98] and [Santhanam07] show that non-relativizing fixed-polynomial bounds exist ($\mathrm{MA}_{\mathrm{EXP}}\not\subseteq\mathrm{P/poly}$, $\mathrm{MA}/_1\not\subseteq\mathrm{SIZE}[n^k]$), but nothing of this kind is known at or below $\mathrm{P}^{\mathrm{NP}}$; for NP the record is linear ($3.5n$, literature file 01). Verification caveat: Prop. 4 rests on Wilson's result as reproduced in [VW23]; the JCSS text was not accessible.

### 2(c). The $\mathrm{AM}\cap\mathrm{coAM}$ result

By [GLS26], if $\mathrm{NP}\subseteq\mathrm{BPP}^{\mathrm{Avoid}}$ (NP-hardness under randomized adaptive Turing reductions correct for every valid oracle) then $\mathrm{NP}\subseteq\mathrm{AM}\cap\mathrm{coAM}$, so $\mathrm{coNP}\subseteq\mathrm{AM}$ and $\mathrm{PH}=\mathrm{AM}$ [BHZ87]. Precisely why this blocks a route to $\mathrm P\ne\mathrm{NP}$:
- Direction. NP-hardness of Avoid is a tool for transferring hardness *onto* Avoid: it yields "Avoid $\in\mathrm{FP}\Rightarrow\mathrm P=\mathrm{NP}$" (or $\mathrm{NP}\subseteq\mathrm{BPP}$). But "Avoid $\notin\mathrm{FP}\Rightarrow\mathrm P\ne\mathrm{NP}$" already holds unconditionally ($\mathrm P=\mathrm{NP}\Rightarrow\mathrm{FP}^{\mathrm{NP}}=\mathrm{FP}\ni$ Avoid). So the lower bound "Avoid $\notin\mathrm{FP}$" is a *strengthening* of $\mathrm P\ne\mathrm{NP}$, and NP-hardness could only serve to derive it *from* $\mathrm P\ne\mathrm{NP}$ — circular for our purpose. The same holds for [ILW23]: under iO, $\mathrm{NP}\ne\mathrm{coNP}\Rightarrow$ Avoid $\notin\mathrm{FP}\Rightarrow\mathrm P\ne\mathrm{NP}$; hardness flows from a stronger separation.
- Cost. Any proof containing the lemma "Avoid is NP-hard" (even randomized, adaptive) proves $\mathrm{PH}=\mathrm{AM}$ along the way. There is no formal contradiction with $\mathrm P\ne\mathrm{NP}$, but the lemma is at least as hard as a collapse that is conjectured false, and [GLS26]'s TFNP result makes Avoid "extremely close" to TFNP, where NP-hardness is likewise believed false.
- Scope. The theorem covers every problem in $\mathrm{BPP}^{\mathrm{Avoid}}$; so no decision problem outside $\mathrm{AM}\cap\mathrm{coAM}$ (conjecturally: nothing NP-hard) can be shown hard *because* it reduces to Avoid. Only many-one/Turing reductions in the opposite direction (Avoid $\to$ something) are untouched.

---

## 3. Strongest known, weakest sufficient, and the gap

**[A] Strongest true and known.** (Unconditional; hypothesis is [Li24]'s theorem.) For every $k\in\mathbb N$ there is $L_k\in\mathrm{O_2P}\subseteq\mathrm{S_2P}\cap\mathrm{P/poly}$ with $L_k\notin\text{i.o.-}\mathrm{SIZE}[n^k]$ [GLV24]; hence also for $\mathrm{S_2P}$, $\mathrm{ZPP}^{\mathrm{NP}}$, $\Sigma_2\mathrm P\cap\Pi_2\mathrm P$. Conditional form at the exponential level: Avoid $\in\mathrm{FP}^{\mathrm{NP}}\Rightarrow\mathrm{E}^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[2^n/(2n)]$ [Kor21], which scales (padding $n\mapsto 2^{n/k}$) to: for every $k'$ some $L\in\mathrm{P}^{\mathrm{NP}}$ has $L\notin\mathrm{SIZE}[n^{k'}]$. **No** known statement has the literal form "Avoid-type algorithm in $X\Rightarrow\mathcal C\not\subseteq\mathrm{P/poly}$" with $\mathcal C\subseteq\mathrm{PH}$, and by Lemma 3 none can be proved for any $X$ containing $\mathrm{FP}$ unless $\mathrm P\ne\mathrm{NP}$ is proved.

**[B] Weakest sufficient for $\mathrm P\ne\mathrm{NP}$ in this format.** $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ in the i.o. sense, i.e. $\exists L\in\mathrm{NP}\ \forall k\ \exists^\infty n:\ L_n\notin\mathrm{SIZE}[n^k]$; by Lemma 2 equivalently $\exists L\in\mathrm{S_2P}$ (or $\mathrm{O_2P}\cap\mathrm{NP}$, or any class between NP and PH) with $L\notin\mathrm{SIZE}[n^k]$ for all $k$. Fixed-polynomial statements, even for NP, do not suffice (they follow from $\mathrm P=\mathrm{NP}$).

**[C] The gap, as an explicit open statement.**
$$[\mathrm C]:\qquad \exists L\in\mathrm{S_2P}\ \ \forall k\ \ L\notin\mathrm{SIZE}[n^k]\qquad(\text{known: }\forall k\ \exists L_k\in\mathrm{O_2P}\ \ L_k\notin\text{i.o.-}\mathrm{SIZE}[n^k]).$$
[C] is equivalent to $\mathrm{NP}\not\subseteq\mathrm{P/poly}$. By Proposition 1 the avoidance construction produces $L_k$ in time $n^{O(k)}$, and a single $L$ would require a superpolynomial-length hard string, so [C] is not reachable by scaling any Avoid algorithm; by Lemma 3 it is not reachable from any hypothesis implied by $\mathrm P=\mathrm{NP}$. A second, independent gap — lowering the *fixed-polynomial* statement from $\mathrm{O_2P}/\mathrm{S_2P}$ to $\mathrm{P}^{\mathrm{NP}}$ or $\mathrm{NP}$ — is open and relativization-blocked (Prop. 4), but closing it would not bear on $\mathrm P$ vs $\mathrm{NP}$.

---

## 4. The naive idea and why it stops at $\mathrm{S_2P}$ / $\mathrm{P}^{\mathrm{NP}}$

Claim under test: "a single-valued $\mathrm{FP}^{\mathrm{NP}}$ or $\mathrm{FS_2P}$ algorithm for Avoid with stretch $n\to n^2$ gives explicit hard strings, hence a language in $\mathrm{P}^{\mathrm{NP}}$ / $\mathrm{S_2P}$ without $n^k$ circuits for each $k$; a different stretch or a win-win lowers this to NP."

1. *The first half is correct and already done.* Larger stretch is trivially reducible to stretch $N+1$ (truncate the output; pad the answer with zeros), so [Li24] covers stretch $n\to n^2$; Proposition 1 with $\mathrm{PTT}$ is exactly [GLV24], giving $\mathrm{O_2P}$. The $\mathrm{FP}^{\mathrm{NP}}$ version is not available (it is the open $\mathrm{E}^{\mathrm{NP}}$ question, relativization-blocked).

2. *The class is the class of the algorithm, independently of the stretch.* Deciding $x\in L$ requires running the entire Avoid computation; $L\in\mathcal F$-P exactly when $\mathcal A\in\mathcal F$. The stretch only changes the parameter $N$ (for stretch $N\to N^2$ in the $\mathrm{PTT}$ form one outputs $N^2$ entries; the time stays $\mathrm{poly}(N)$ and $s\approx N/\log N$). Going from $N+1$ to larger stretch *costs* an NP oracle (Jeřábek–Korten: locate the first unavoided layer of the iterated composition by NP queries), never gains.

3. *To land in NP one needs a single-valued FNP algorithm, and single-valuedness is where the cost lies.* If $\mathrm{PTT}$-Avoid had a single-valued $\mathrm{FNP}$ algorithm (canonical $y_C$ with an NP-verifiable certificate of canonicity), then $L\in\mathrm{NP}\cap\mathrm{coNP}$ and $\mathrm{NP}\cap\mathrm{coNP}\not\subseteq\mathrm{SIZE}[n^k]$ — still only fixed-polynomial (Prop. 1), and the hypothesis is implied by $\mathrm P=\mathrm{NP}$ (Lemma 3). For general circuits, Avoid $\notin\mathrm{SearchNP}$ under cryptographic assumptions [CL24, RWZ26] (file 02), so the general hypothesis is conjecturally false. A *multi-valued* FNP algorithm is useless: **counterexample** — $C(x)=0x$ has solution set $\{1z\}$; the language "$x\in L$ iff some valid solution $y$ has $y_x=1$" is all of $\{0,1\}^n$, computed by a constant circuit; the hardness of individual solutions is not inherited by any language defined from the solution set. Canonicalizing by "lexicographically first solution" costs a $\Sigma_2$ oracle ("$\exists y\succeq p\ \forall x\ C(x)\ne y$"), which is the Miltersen–Vinodchandran–Watanabe $\Delta_3$ bound; [CHR24]/[Li24] reduce this to $\mathrm{S_2}$ by the iterative win-win, and reducing further to a single NP oracle ($\mathrm{E}^{\mathrm{NP}}$) is blocked by Wilson's oracle.

4. *Win-win cannot lower the class.* Kannan/Cai: either $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ (then SAT works) or $\mathrm{NP}\subseteq\mathrm{P/poly}$ and $\mathrm{PH}=\mathrm{S_2P}$; the collapse lands at $\mathrm{S_2P}$ (resp. $\mathrm{O_2P}$), not at NP, and the second branch *assumes NP has small circuits*, so it cannot output a hard NP language. A collapse "$\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\mathrm{PH}=\mathrm{NP}$" (or $=\mathrm{P}^{\mathrm{NP}}$) would be needed; both are false relative to Wilson's oracle (Prop. 4), while the Avoid algorithms relativize. A fixed-polynomial win-win ("either $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$ or $\mathrm{NP}\subseteq\mathrm{SIZE}[n^k]$") fails for the same reason: the second branch gives $\Sigma_2$ languages circuits of size $n^{c_L k}$ with language-dependent $c_L$ and no collapse to NP.

5. *Even success would be irrelevant to $\mathrm P\ne\mathrm{NP}$.* "$\forall k\ \mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$" is implied by $\mathrm P=\mathrm{NP}$ (§2(a)); only [C] matters, and [C] is blocked by Proposition 1 and Lemma 3.

---

## 5. Verdicts

- **Korten equivalence (Avoid $\in\mathrm{FP}^{\mathrm{NP}}\iff\mathrm{E}^{\mathrm{NP}}$ near-maximum).** NO GAP FOUND IN CHECKS {arXiv abstract; Thm 9/10, Cor 2}; remaining risk: i.o./a.e. quantifiers not re-read from the body.
- **CHR/Li ($\mathrm{S_2E}$ near-maximum; single-valued $\mathrm{FS_2P}$ Avoid; relativizes).** NO GAP FOUND IN CHECKS {arXiv abstracts; CHLR Remark 4.10}; no remaining risk identified.
- **GLS ($\mathrm{BPP}^{\mathrm{Avoid}}\subseteq\mathrm{AM}\cap\mathrm{coAM}$; NP-hard $\Rightarrow\mathrm{PH}=\mathrm{AM}$).** NO GAP FOUND IN CHECKS {Thm 1.1/5.2, §2.1 reduction notion, rev. 1 proof replacement noted}; remaining risk: the revised proof of rev. 1 was not re-derived here.
- **"$\mathrm{E}^{\mathrm{NP}}$ version faces a relativization barrier" via Wilson.** NO GAP FOUND IN CHECKS {CHLR §1.1.2 citation; VW23 reconstruction of the oracle}; remaining risk: Wilson's and Heller's original texts not accessible (UNPROVED DEPENDENCY on the secondary citation chain for Heller only).
- **"Naive idea gives a language in NP."** INVALID INFERENCE (class = algorithm's class; stretch irrelevant; multi-valued variant has the COUNTEREXAMPLE $C(x)=0x$).
- **"A win-win lowers $\mathrm{S_2P}$ to NP."** COUNTEREXAMPLE (relativized): Wilson's oracle has $\mathrm{NP}^A\subseteq\mathrm{SIZE}^A[O(n)]$ but $\Sigma_2\mathrm P^A\not\subseteq\mathrm{SIZE}^A[n^k]$, and the ingredients relativize.
- **"Fixed-polynomial NP bounds would be progress on $\mathrm P\ne\mathrm{NP}$."** INVALID INFERENCE: they are consequences of $\mathrm P=\mathrm{NP}$.
- **"Some Avoid-algorithm hypothesis $\Rightarrow\mathrm{NP}\not\subseteq\mathrm{P/poly}$."** UNPROVED DEPENDENCY, and by Lemma 3 provably at least as hard as $\mathrm P\ne\mathrm{NP}$ for every hypothesis implied by $\mathrm P=\mathrm{NP}$.
- **"Something in 2025–26 lowers the class below $\mathrm{S_2E}$ or reaches NP."** NO SUCH RESULT FOUND {ECCC keyword listing, TR26-068, TR26-118, TR26-233, blog 2026-05}; $\mathrm{E}^{\mathrm{prMA}}/_1$ [RW26] and $\mathrm{AMEXP}/_{2^{n^\varepsilon}}$ [CLL24] are incomparable with, not below, $\mathrm{S_2E}$.
