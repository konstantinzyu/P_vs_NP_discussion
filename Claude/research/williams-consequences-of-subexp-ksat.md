**Audit notes (2026-11-02, after GPT-6 Astra's `GPT/research/measure_limits_cross_audit.md` §5–7).**
Retained: the count-preserving Tseitin reduction (four width-3 clauses per gate in general; $O(n+S)$ variables
and clauses) and the conditional implication H ⇒ $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}(O(n))$ via Williams
Thm 6.1. Withdrawn: all language promoting an upper bound into a lower bound or an exhaustive classification
("exactly as strong", "never", "nothing for NEXP/NQP/NP" as a theorem) — the correct statement is that the
displayed guarantee plus this reduction does not meet the hypotheses of the cited theorems. Omission: H's
clause branch gives $2^{O((S+1)/\sqrt{\log(S+2)})}$ for the circuit-counting reduction, stronger than the $n+S$
branch when $S\ge n$, so $S=o(n\sqrt{\log n})$ suffices for $2^{o(n)}$; carrying this through a lower-bound theorem
needs a constants audit and an exact SIZE convention (Proposition B's small-$c$ argument is unrepaired:
witness-index lengths mixed, SIZE$(ch)=$SIZE$(h)$ under the $O(\cdot)$ convention). Fixed-width $k$-CNF *is*
closed under conjunction; "vacuous" means only that the hypothesis is false under H; "untouched" claims
need their own implication audits.
Body updated to match on 2026-11-03.
Body updated to match on 2026-11-13.

# Consequences of a $2^{o(n)}$ #k-SAT algorithm through algorithms-to-lower-bounds connections

Checking agent: Claude, 2026-11-01. Companion to `audit/reports/eth-manuscript-audit.md` and `literature/02-algorithms-to-lower-bounds-range-avoidance.md`.

**Hypothesis H** (taken as given, not re-audited). There is a deterministic algorithm computing the number of satisfying assignments of a $k$-CNF with $n$ variables and $m$ clauses in time
$$T(n,m,k)=2^{O(\min\{k^2 n\log\log n/\sqrt{\log n},\ km/\sqrt{\log m}\})}.$$
The $O(\cdot)$ hides an absolute constant $C_H$ (manuscript Theorem 1; Verified: yes, read `paper.txt`).

Every citation below carries "Verified: yes (read primary PDF/abstract)", "partial (secondary source)" or "no".

---

## 0. The one lemma that explains everything

**Lemma A (H handles linear-size circuits, of any depth).** Under H there is a deterministic algorithm that, given a Boolean circuit $D$ (fan-in 2, any depth) with $n$ inputs and $S$ gates, computes $\#\{x: D(x)=1\}$ in time $2^{O((n+S)\log\log(n+S)/\sqrt{\log(n+S)})}$.

*Proof.* Tseitin: one new variable $y_g$ per gate, with at most four clauses of width $\le 3$ forcing $y_g$ to equal the gate's value (four in general for a binary gate; the pre-audit "$\le3$" holds only for some gate types), plus the unit clause $y_{\text{out}}$. Every $x$ extends uniquely to an assignment of the $y_g$ satisfying the gate clauses, so the number of satisfying assignments of the resulting 3-CNF (with $N=n+S$ variables, $O(S)$ clauses) equals $\#\{x:D(x)=1\}$. Apply H with $k=3$. (The manuscript uses exactly this count-preserving encoding in its Corollary 7 for "independent sets of size $s$"; Verified: yes, read.) $\square$

So the displayed guarantee of H plus this reduction gives "#SAT for circuits of size $S$ in time $2^{(n+S)^{1-o(1)}}$" (this is an upper bound; it says nothing about what H cannot do, so the pre-audit "exactly as strong as" and "useless once $S\ge n^{1+\varepsilon}$" are withdrawn). Via the $n$-branch, the displayed time exceeds $2^n$ once $S\ge n^{1+\varepsilon}$. The $m$-branch of H is also available: Tseitin gives $k=3$ and $m=O(S)$ clauses, so H yields $2^{O((S+1)/\sqrt{\log(S+2)})}$, stronger than the $n+S$ branch when $S\ge n$, and $S=o(n\sqrt{\log n})$ already suffices for $2^{o(n)}$ (carrying this through a lower-bound theorem needs a constants audit). All of the consequences below follow from this observation together with the displayed bound.

---

## 1. Williams' theorems

### 1.1 What the theorems say (verified statements)

**[Wil13] Williams, "Improving exhaustive search implies superpolynomial lower bounds", STOC 2010 / SICOMP 42(3) 2013** (not JACM 2014, as the task statement had it; the JACM 2014 paper is the ACC paper). Verified: yes (https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf).

- Thm 1.1: if for every $k$ CIRCUIT SAT on $n$ inputs and $n^k$ gates is in $2^n\mathrm{poly}(n^k)/s(n)$ (co-non)deterministic time for a superpolynomial $s$, then $\mathrm{NEXP}\not\subseteq\mathrm{P/poly}$.
- Thm 1.2: if CIRCUIT SAT on $n$ inputs, $m$ gates is in $O(2^{(1-\delta)n}\mathrm{poly}(m))$ (co-non)deterministic time, then some language in $\mathrm{E^{NP}}$ has no $2^{\varepsilon n}$-size circuits.
- Thm 3.5: if $\mathcal C$-SAT on $n$ inputs, $n^c$ gates is in $2^{n/3}\mathrm{poly}(n^c)/s(n)$ time, then $\mathrm{E^{NP}}$ has no poly-size $\mathcal C$-circuits.
- Thm 3.6: if CIRCUIT SAT on $cn$ inputs and $O(2^n\mathrm{poly}(n))$ gates is in $O(2^{cn}/s(n))$ time, then $\mathrm{P^{NP}}$ has no linear-size circuits.
- **Thm 6.1: if ETH is false, then $\mathrm{E^{NP}}$ does not have linear-size circuits.** Proof sketch (§6, read in full): if $\mathrm{E^{NP}}\subseteq\mathrm{SIZE}(O(n))$ then $\mathrm{NTIME}[2^n]$ has $O(n)$-size universal witness circuits (the lex-first witness bit is an $\mathrm{E^{NP}}$ function); simulate $L\in\mathrm{NTIME}[2^n]$ by guessing a $cn$-gate witness circuit and calling CIRCUIT SAT on a circuit $D$ with $O(cn)$ wires and $3n+O(1)$ inputs ($D(i)=1$ iff the $i$-th clause of the tableau 3-CNF is violated; the clause map is $O(n)$-size because it is "addition of indices"); "if 3SAT is in $2^{\varepsilon n}$ time for all $\varepsilon>0$, the CIRCUIT SAT call can be simulated in $2^{\varepsilon n}$ time regardless of $c$", contradicting $\mathrm{NTIME}[2^n]\not\subseteq\mathrm{NTIME}[2^{\varepsilon n}]$. Footnote 6 of §1.1.1 says explicitly that no CNF-SAT analogue of Thm 1.2 is known.

**[Wil14] "Nonuniform ACC circuit lower bounds", JACM 61(1).** Verified: yes (https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf). Thm 3.2: let $S(n)\le 2^{n/4}$; if $\mathcal C$-CIRCUIT SAT on $n+c\log n$ inputs, depth $2d(3n)+b$, size $O(nS(2n)+S(3n))$ is in $O(2^n/n^c)$ time, then $\mathrm{E^{NP}}$ has no $\mathcal C$-circuits of depth $d(n)$, size $S(n)$. Thm 4.5: depth-$d$ $\mathrm{ACC}[m]$ SAT for size $2^{n^\varepsilon}$ in $2^{n-\Omega(n^\delta)}$ time. Lemma 4.1 (Yao/Beigel–Tarui): ACC size $s$ $\to$ SYM$\circ$AND of size $s^{O(\log^{f}s)}$ with AND fan-in $O(\log^{f}s)$. Lemma 4.2: a SYM$\circ$AND circuit of size $s\le 2^{0.1n}$ can be evaluated on all $2^n$ inputs in $(2^n+\mathrm{poly}(s))\mathrm{poly}(n)$ time.

**[MW18] Murray–Williams, STOC 2018, ECCC TR17-188.** Verified: yes (PDF). Thm 1.1: $\mathcal C$ typical, GAP-$\mathcal C$-UNSAT on $n$ inputs, $2^{\varepsilon n}$ size in nondeterministic $O(2^{(1-\varepsilon)n})$ time $\Rightarrow$ $\exists c\,\forall k$: $\mathrm{NTIME}[n^{ck^4/\varepsilon}]\not\subseteq\mathcal C$-$\mathrm{SIZE}(n^k)$. Thm 1.2: same with $2^{n^\varepsilon}$ size, $O(2^{n-n^\varepsilon})$ time $\Rightarrow$ $\mathrm{NTIME}[2^{\log^{ck^4/\varepsilon}n}]\not\subseteq\mathcal C$-$\mathrm{SIZE}(2^{\log^k n})$. "Typical" = evaluatable, closed under negation, closed under conjunction of $n$ circuits (poly-time constructively).

**[JMV15] Jahanjou–Miles–Viola, "Local reductions", ICALP 2015, arXiv:1311.3171.** Verified: yes (arXiv PDF). Reduction of $\mathrm{NTIME}[T]$ to 3SAT of size $T\log^{O(1)}T$ whose clause map is an explicit circuit each of whose output bits depends on $O(1)$ input bits. Cor 2: if $\mathcal C$-SAT is in $2^n/n^{\omega(1)}$ time then some $f\in\mathrm{E^{NP}}$ is not in $\mathcal C$, for $\mathcal C$ = (1) linear-size circuits, (2) linear-size series-parallel circuits, (3) linear-size log-depth circuits, (4) quasi-polynomial-size SYM$\circ$AND. Cor 3: in (1)–(3) one may instead assume (1$'$) ETH false, i.e. 3SAT in $2^{\varepsilon n}$ for every $\varepsilon$; (2$'$) SETH false, i.e. $\exists\varepsilon<1\ \forall k$: $k$-SAT in $2^{\varepsilon n}$; (3$'$) $\exists\alpha>0$: $n^\alpha$-SAT in $2^{n-\omega(n/\log\log n)}$.

### 1.2 What H yields

**Proposition B.** H implies $\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(O(n))$. The sharpening claimed in the pre-audit text, that there is $c>0$ (depending only on $C_H$) with
$$\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}\!\left(c\,n\sqrt{\log n}/\log\log n\right),$$
is UNREPAIRED after audit: the argument below mixes witness-index lengths ($n$ versus $3n+O(1)$ bits), does not fix the SIZE convention (under the $O(\cdot)$ convention $\mathrm{SIZE}(ch)=\mathrm{SIZE}(h)$, so choosing $c$ small does nothing), and omits constants; it is retained as a sketch only.

*Proof.* The first statement is [Wil13, Thm 6.1] and [JMV15, Cor 3(1$'$)] (H gives $s_3=0$; it also gives the clause-parametrised form $2^{o(m)}$ used in Williams' §2.2 definition of ETH, via the $m$-bound). For the quantitative form, run Williams' sketch with the H constant. Suppose $\mathrm{E^{NP}}\subseteq\mathrm{SIZE}(s)$, $s(n)=c\,n\sqrt{\log n}/\log\log n$. The lex-first-witness function $W_L(x,i)$ for $L\in\mathrm{NTIME}[2^n]$ is in $\mathrm{E^{NP}}$ (input length $2n+O(\log n)$; $2^n\mathrm{poly}(n)$ adaptive NP queries "is there a witness extending prefix $p$", each verifiable in time polynomial in $|(x,p)|\le 2^n\mathrm{poly}(n)$). Hence for each $x$ a circuit $C_x$ of size $s(3n)$ encodes a witness. The simulation guesses $C_x$ and must certify that $D=\neg\text{clause}_i\circ(C_x,C_x,C_x)$ is unsatisfiable; $D$ has $3n+O(1)$ inputs and $O(s(3n))$ gates. By Lemma A (deterministic, so it runs inside the nondeterministic simulation) this costs $2^{C_H N\log\log N/\sqrt{\log N}}$ with $N=O(s(3n))$; choosing $c$ so that $C_H N\log\log N/\sqrt{\log N}\le n/2$ gives a simulation of $\mathrm{NTIME}[2^n]$ in $\mathrm{NTIME}[2^{n/2}\mathrm{poly}(n)]$, contradicting Žák's nondeterministic time hierarchy ($f(n+1)=o(g(n))\Rightarrow\mathrm{NTIME}[f]\subsetneq\mathrm{NTIME}[g]$). $\square$

Is this new? The manuscript states (p. 3, Verified: yes, read): "The best lower bound known before for a language in $\mathrm{E^{NP}}$, over the full binary basis, was $3.1n-o(n)$ [LY22]". I found no unconditional $\omega(n)$ general-circuit lower bound for $\mathrm{E^{NP}}$ in the literature map; the $2^n/n$ bounds [CHR24, Li24] are for $\mathrm{S_2E}\supseteq\mathrm{E^{NP}}$ and relativize, and [RSW22] frames $\mathrm{E^{NP}}$ lower bounds as equivalent to algorithms with $\mathrm{E^{NP}}$ preprocessing. So the first statement of Proposition B (H ⇒ $\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(O(n))$) is a conditional lower bound whose novelty I have not verified; the slightly superlinear sharpening is my own derivation and is unrepaired after audit (see the statement), so it is not claimed.

**Proposition C (the displayed guarantee does not meet the NEXP/NQP hypotheses).** For the hypotheses of [Wil13, Thm 1.1], [Wil14, Thm 3.2] with $S(n)=2^{n^\varepsilon}$, or [MW18, Thm 1.1/1.2], a CNF-SAT algorithm is used by the Tseitin route of Lemma A on circuits of size $n^k$ (every $k$), $2^{n^\varepsilon}$ or $2^{\varepsilon n}$. The 3-CNF then has $N\ge n^k$ (resp. $2^{n^\varepsilon}$) variables and the displayed time $2^{N^{1-o(1)}}$ exceeds $2^n$. To obtain even $\mathrm{NEXP}\not\subseteq\mathrm{P/poly}$ through Thm 1.1 one would need 3-SAT in time $2^{N^{1/k}}$ for every $k$, i.e. $2^{N^{o(1)}}$; the displayed bound gives $2^{N^{1-o(1)}}$ and the manuscript says the method cannot reach $2^{n^{1-\varepsilon}}$ for any fixed $\varepsilon$ (audit §6b). Hence the displayed guarantee of H together with this reduction does not meet the hypotheses of Wil13 Thm 1.1, Wil14 Thm 3.2 or MW18 Thm 1.1/1.2; this is not a theorem that H gives no lower bound for NEXP, NQP, NP, or for $\mathrm{E^{NP}}$ against size $n^{1+\varepsilon}$ (the pre-audit sentence to that effect promoted an upper bound to a lower bound and is withdrawn). Verified: yes (statements above; the arithmetic is mine).

**Depth-2 classes are irrelevant.** Williams' NEXP connection for a class $\mathcal C$ needs a SAT algorithm for $\mathcal C$-circuits *containing the witness circuits*, and yields $\mathrm{NEXP}\not\subseteq\mathcal C$. For $\mathcal C$ = poly-size CNFs (or $k$-CNFs, or depth-2 with bottom fan-in $k(n)<n$) the conclusion is trivial: PARITY on $n$ variables needs every clause of a CNF to contain all $n$ variables (else flip a missing variable in a falsifying assignment of that clause), so it needs $2^{n-1}$ clauses and is not a $k$-CNF for $k<n$. Moreover $k$-CNF is not "typical" in the sense of [MW18] (not closed under negation; fixed-width $k$-CNF *is* closed under conjunction), and for fixed $k$ a $k$-CNF has at most $(2n+1)^k$ clauses, so the $2^{\varepsilon n}$- or $2^{n^\varepsilon}$-size regimes required by [MW18] and [Wil14, Thm 3.2] are redundant for normalized formulas (a maximum clause count makes the size promise automatic). The only non-trivial content of H for lower bounds found in this calculation comes from Lemma A (size, not depth); $\mathrm{E^{NP}}$ vs linear size is what this calculation yields, not a proof that nothing else follows.

**Range of $k=k(n)$.** From the exponent $C_Hk^2n\log\log n/\sqrt{\log n}$:
- $2^{o(n)}$ iff $k=o\big((\log n)^{1/4}/\sqrt{\log\log n}\big)$;
- $2^{n-\omega(\log n)}$ iff $k\le c_0(\log n)^{1/4}/\sqrt{\log\log n}$ for a constant $c_0<C_H^{-1/2}$;
- $2^{n^{1-\varepsilon}}$: not given by the displayed bound, for any $k\ge1$ and any fixed $\varepsilon>0$ (already $k=3$ gives $n^{1-o(1)}$, not $n^{1-\varepsilon}$); this says nothing about whether such a bound could hold otherwise.
- For sparse instances ($m=O(n)$) the $m$-bound allows $k=o(\sqrt{\log n})$.
For unbounded width ($k\approx n$, $m=\mathrm{poly}(n)$) H gives nothing beyond brute force; in particular [JMV15, Cor 3(3$'$)] ($n^\alpha$-SAT in $2^{n-\omega(n/\log\log n)}$, which would give $\mathrm{E^{NP}}\not\subseteq$ linear-size log-depth) is **not** satisfied by H. However, by [CIP06, Thm 13] ($s_\infty=\sigma_\infty$, the $k$-SAT exponent limit equals the clause-density exponent limit; Verified: partial, the equation was garbled in extraction, the prose "converge to the same limit (theorems 13, 14)" was read) H implies that CNF-SAT of *any* width with $m\le\Delta n$ clauses is in $2^{o(n)}$ for every fixed $\Delta$.

**Verdict 1.** H $\Rightarrow\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(O(n))$ (via Wil13 Thm 6.1 / JMV15 Cor. 3(1$'$)); the sharpening to $\mathrm{SIZE}(c\,n\sqrt{\log n}/\log\log n)$ is unrepaired and not claimed. The displayed guarantee of H plus Lemma A does not meet the hypotheses of the cited theorems for NEXP, NQP, NP or $\mathrm{E^{NP}}$ vs $n^{1+\varepsilon}$, and gives no non-trivial depth-2 statement; no theorem that H yields nothing there is claimed.

---

## 2. Counting and SYM$\circ$AND

**What the manuscript states.** Theorem 1 is for #$k$-CNF only; the Lean statement `MainTheorem` covers only `numSat` of a CNF (audit §3). The recursion is set up for "$Z=\sum_z\prod_aW_a(z_a)\prod\Psi_{a,b}$ where every $\Psi_{a,b}$ is an equality test, as before, but the $W_a$ are arbitrary integer-valued functions, negative values included" (§2, Verified: yes, read). Corollary 7 counts independent sets of size exactly $s$ by encoding an $O(n)$-gate cardinality circuit with new variables (Verified: yes). No SYM$\circ$AND statement appears in the paper.

**Does H give SYM$\circ$AND$_k$ #SAT?** Yes, trivially by Lemma A, but only at linear size: a SYM$\circ$AND$_k$ circuit with $S$ AND gates is a circuit with $O(kS)$ fan-in-2 gates (ANDs plus an $O(S)$-size counter and an $O(S)$-size table for the symmetric function), so $\#\mathrm{SAT}$ is computable in time $2^{O((n+kS)\log\log/\sqrt{\log})}$. This is $2^{o(n)}$ when $kS=o(n\sqrt{\log n}/\log\log n)$ and worse than $2^n$ once $S\ge n^{1+\varepsilon}$. Williams' ACC argument [Wil14, Lemma 4.1–4.2, Thm 3.2] needs SYM$\circ$AND circuits of size $2^{n^\varepsilon}$ with AND fan-in $\mathrm{polylog}$, evaluated in $2^{n-n^{\varepsilon}}$ time; H is irrelevant there, and in any case Williams' Lemma 4.2 already evaluates such circuits in $2^n\mathrm{poly}(n)$ time by rectangular matrix multiplication, which is what the ACC bound actually uses. Whether the tensor-network recursion handles weights $w^{[\text{gate true}]}$ directly (generating polynomial, then interpolation) is plausible from the "arbitrary integer $W_a$" setup, but it buys nothing beyond Lemma A because the $O(S)$ extra variables are the bottleneck either way.

**What would follow and what is already known.** Lemma A plus Williams' argument gives, for linear-size SYM$\circ$AND$_k$, only the $\mathrm{E^{NP}}$ linear-size statement already in Proposition B (SYM$\circ$AND$_k$ of linear size is a special case of linear-size circuits). Known unconditional bounds are far stronger: [HG91, Lemma 4] (Verified: yes, https://www.csc.kth.se/~johanh/montresholdcircuit.pdf) turns a depth-2 circuit with symmetric/unweighted-threshold top gate, size $R$ and bottom fan-in $\le s$ into an $(s+1)$-party NOF protocol with $1+s\log R$ bits; [BNS92] gives $\Omega(n/4^p)$ for $p$-party GIP (Verified: partial, as cited in HG91 Lemma 1 and in KTH lecture notes). Hence GIP, a function in P, needs SYM$\circ$AND$_k$ size $2^{\Omega(n/(k4^k))}$ (combination is mine, standard), exponential for every fixed $k$ and superpolynomial up to $k\approx\frac12\log_2 n$; MAJ$\circ$AND$_k$ for $k<n$ cannot compute PARITY at all (Minsky–Papert sign-degree; Verified: no, textbook fact not re-fetched). Beyond $k=\mathrm{polylog}$, SYM$\circ$AND$_{\mathrm{polylog}}$ of quasi-polynomial size contains $\mathrm{ACC^0}$ [Wil14, Lemma 4.1], where [Wil14]/[MW18] are the only known bounds and H contributes nothing.

**Verdict 2.** H gives #SAT for SYM$\circ$AND$_k$ (indeed for any circuit) of linear size in $2^{o(n)}$, nothing at the quasi-polynomial size needed for ACC-type arguments; the lower bounds that would follow are already known unconditionally and are far weaker than [HG91]+[BNS92].

---

## 3. Fine-grained hypotheses

**Falsified by H** (all one-directional implications collapse to "hypothesis false"):

- **ETH** ($s_3>0$): H gives $s_3=0$ (manuscript Cor 5; Verified: yes). Vacuous: [CHKX06, JCSS 72(8) 2006] $k$-Clique not in $f(k)n^{o(k)}$ "unless an unlikely collapse occurs in parameterized complexity theory" (Verified: partial, abstract via secondary page; the collapse is $\mathrm{W[1]=FPT}$, which implies ETH false). Consequence (not audited as an implication; it concerns only the support coming through ETH): the ETH-based evidence that $k$-Clique is not in $f(k)n^{o(k)}$, and that $\mathrm{FPT}\ne\mathrm{W[1]}$, is lost; whether other standard hypotheses support them was not checked (H does not give $f(k)n^{o(k)}$ for Clique: its $2^{o(n)}$ is in the number of vertices).
- **SETH** ($s_\infty=1$): H gives $s_k=0$ for every fixed $k$, hence $s_\infty=\lim_k s_k=0$. Confirmed; the argument in the task statement is correct and is exactly the manuscript's proof of Cor 5 (which also notes $s_3=0\Rightarrow s_k=0$ via [IPZ01, Thm 3], unnecessary given H's own $k$-dependence). Vacuous: Backurs–Indyk (STOC 2015 / SICOMP 2018; abstract Verified: yes, arXiv:1412.0348): "if the edit distance can be computed in time $O(n^{2-\delta})$ ... then CNF satisfiability with $N$ variables and $M$ clauses can be solved in time $M^{O(1)}2^{(1-\varepsilon)N}$ ... would violate SETH". The implication is still true, but its conclusion is now known to be true for every fixed width, so it carries no information; the OV-based version of their reduction survives. Note that H does **not** give a $2^{(1-\varepsilon)N}\mathrm{poly}(M)$ algorithm for CNF-SAT of unbounded width (§1.2), so the "CNF-SAT hypothesis" in the width-unbounded, $M=\mathrm{poly}(N)$ form used by Backurs–Indyk's conclusion is *not* refuted by H as stated; only its $k$-SAT form (SETH proper) is.
- **#ETH** [DHMTW14, ECCC TR10-078; Verified: yes, abstract]: counting assignments of 3-CNFs not in $\exp(o(n))$. H refutes it (manuscript Cor 6). Vacuous: their lower bounds for #2-SAT, #IndependentSets (both now in $2^{o(n)}$ by H), the $n\times n$ 0/1 permanent and the Tutte polynomial. The permanent and Tutte bounds are vacuous but H gives no $2^{o(n)}$ algorithm for them (the reductions go from #SAT to permanent, not back).
- **Gap-ETH** [Dinur ECCC TR16-128; Manurangsi–Raghavendra ECCC TR17-063, Assumption 1.1; Verified: yes, abstract/PDF]: no $2^{\beta n}$ algorithm distinguishes satisfiable 3-CNFs from those where every assignment violates a $\gamma$-fraction. H decides satisfiability exactly in $2^{o(n)}$, so Gap-ETH is false. Vacuous: Dinur's Label-Cover hardness and all "Gap-ETH-hardness" of approximation results.
- **NSETH** [CGIMPS16, ECCC TR15-148; Verified: yes, PDF]: "for every $\varepsilon>0$ there is $k$ so that $k$-TAUT $\notin\mathrm{NTIME}[2^{(1-\varepsilon)n}]$". A deterministic $2^{o(n)}$ $k$-SAT algorithm decides $k$-TAUT, so NSETH is false. Their Thm 4.1(2): NSETH false $\Rightarrow$ $\mathrm{E^{NP}}$ has no linear-size series-parallel circuits (subsumed by Proposition B). Their non-reducibility theorems (Thm 5.1, 5.3: no deterministic fine-grained reductions from SAT to 3SUM/APSP under NSETH) become vacuous, but so does the notion "SETH-hard".

**No implication from H found in this calculation (each such "untouched" claim needs its own implication audit):** Orthogonal Vectors (the manuscript says so; the Williams 2005 split-and-OV reduction is one-way), 3SUM, Strong 3SUM, APSP, $k$-Clique and $k$-OV hypotheses, the Set Cover Conjecture (not known to follow from SETH), and the NC-SETH/BMM-type matrix hypotheses. If so, these would remain as the base of fine-grained complexity.

**Verdict 3.** H refutes ETH, SETH, #ETH, Gap-ETH, NSETH (and NETH, rETH as special cases); no implication from H to OV/3SUM/APSP/$k$-Clique/SeCoCo was found in this calculation (not audited); it does not refute unbounded-width CNF-SAT hardness in the $M=\mathrm{poly}(N)$ form.

---

## 4. P vs NP and uniform classes

- **P vs NP: no implication either way.** In input bits $\ell$ ($n\le\ell$, $m\le(2n+1)^3$), H gives 3-SAT $\in\mathrm{DTIME}(2^{\ell\log\log\ell/\sqrt{\log\ell}})\subseteq\mathrm{DTIME}(2^{\ell^{1-o(1)}})$. This is consistent with $\mathrm{P=NP}$ (then 3-SAT is in poly time) and with $\mathrm{P\ne NP}$, even with $\mathrm{NP}\not\subseteq\mathrm{DTIME}(2^{\ell^{0.99}})$. A separation would need a time-hierarchy argument, and $\mathrm{DTIME}(2^{\ell^{1-o(1)}})\subsetneq\mathrm{E}$ only says: **3-SAT (and #3-SAT) is not hard for $\mathrm{E}$ under reductions producing $O(\ell)$ variables**, since some $L\in\mathrm{E}\setminus\mathrm{DTIME}(2^{o(\ell)})$ exists. This is the only unconditional "separation" and it is trivial.
- **NP-complete problems:** polynomial-time reductions to 3-SAT blow $\ell$ up to $\ell^c$ variables, so H gives $\mathrm{NP}\subseteq\mathrm{DTIME}(2^{\mathrm{poly}})$ only, which is known. Even $\mathrm{NTIME}[n]$ gains nothing: the local reduction gives $N=n\log^{O(1)}n$ variables and $2^{N^{1-o(1)}}\gg 2^{O(n)}$.
- **NP vs coNP, PH:** H is deterministic and symmetric under complement; it changes no polynomial-time class. No implication.
- **BPP, derandomization:** $\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(n^{1+o(1)})$ is far below the $2^{\Omega(n)}$-size hardness for $\mathrm{E}$ needed by Impagliazzo–Wigderson. No implication.
- **E vs NE, EXP vs NEXP:** none (these concern $2^{O(n)}$ versus nondeterministic $2^{O(n)}$ time; H is a $2^{o(n)}$ bound on a specific NP problem in its own parameter).
- **SNP:** by [IPZ01, Thm 3–5] (SERF reductions; Verified: partial, as cited in manuscript Cor 7) every SNP problem has a $2^{o(n)}$ algorithm in its natural parameter. Not a separation.
- **#P:** #3-SAT $\in\mathrm{FDTIME}(2^{\ell^{1-o(1)}})$, but #P-hardness reductions are polynomial, so only $\#\mathrm{P}\subseteq\mathrm{FEXP}$ (known) follows.

**Verdict 4.** No consequence for P vs NP, NP vs coNP, PH, BPP, E vs NE; the only separation-flavoured statement is the trivial "3-SAT is not E-hard under linear-size reductions".

---

## 5. Verdict lines

1. Williams/JMV route: **H ⇒ $\mathrm{E^{NP}}\not\subseteq\mathrm{SIZE}(O(n))$** (Prop B, via Wil13 Thm 6.1 / JMV15 Cor. 3(1$'$); novelty not verified); the sharpening to $\mathrm{SIZE}(c\,n\sqrt{\log n}/\log\log n)$ is unrepaired after audit and not claimed. The displayed guarantee of H plus Lemma A does not meet the hypotheses of the cited theorems for NEXP/NQP/NP (Prop C); this is not a theorem that H yields nothing there. Depth-2/bounded-width classes give only trivial lower bounds in this calculation. $k$ may grow to $c_0(\log n)^{1/4}/\sqrt{\log\log n}$; $2^{n^{1-\varepsilon}}$ is not given by the displayed bound.
2. Counting: H gives linear-size SYM$\circ$AND$_k$ (indeed any linear-size circuit) #SAT in $2^{o(n)}$; irrelevant to the ACC argument; implied lower bounds already known and much weaker than [HG91]+[BNS92].
3. Fine-grained: ETH, SETH, #ETH, Gap-ETH, NSETH false; for OV, 3SUM, APSP, $k$-Clique, SeCoCo no implication from H was found (not audited); unbounded-width CNF-SAT hardness ($M=\mathrm{poly}(N)$) not refuted.
4. P vs NP: nothing; no uniform separation beyond a trivial one.
5. Caveats: Proposition B's sharpening (unrepaired, not claimed) and the SYM$\circ$AND reduction are my derivations; [CIP06] and [BNS92] verified only partially; [IPZ01] and [CHKX06] via secondary citations.

## Sources
- https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf · https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf · https://eccc.weizmann.ac.il/report/2017/188/download · https://arxiv.org/pdf/1311.3171 · https://eccc.weizmann.ac.il/report/2013/099
- https://www.csc.kth.se/~johanh/montresholdcircuit.pdf · https://www.csc.kth.se/utbildning/kth/kurser/DD2441/semteo12/lecturenotes/NotesLec13.pdf · https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoPaturi_2006_ccc.pdf
- https://arxiv.org/abs/1412.0348v1 · https://eccc.weizmann.ac.il/report/2010/078 · https://eccc.weizmann.ac.il/report/2015/148/download · https://eccc.weizmann.ac.il/report/2016/128 · https://eccc.weizmann.ac.il/report/2017/063/download · https://www.datalearner.com/academic/journal-papers/0022-0000/volumes-and-issues/245/paper-detail/113545
- Manuscript text: local `paper.txt` extracted from hexagonmath.org/pdf/2610.00577v1 (lines 60–160, 296–315, 1137–1205 read).
