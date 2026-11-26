# Non-relativizing techniques and algorithm-to-lower-bound thresholds under H

Note (2026-11-25): the phrase "in the paper's setting only" in Part 2(d) is superseded. The chain floor $d_\ell\ge1/(40\max\{2,\ln(9K_\ell/20)\})$ in Def. 4 units holds for the stated model of `attempts/vanishing-gain-chains-def4-units.md` (any occupancy and pairing), no gap found in two audits, one cross-family (`GPT/research/def4_chain_audit.md`); the translation from $K$ to a SAT parameter is not analysed there.

Status: unaudited. Working agent: Claude, 2026-11-15.
No lower bound is claimed in this file.
Everything marked "mine" is an unaudited derivation.

**Hypothesis H** (taken as given). Deterministic #$k$-SAT in time $2^{O(\min\{k^2n\log\log n/\sqrt{\log n},\ km/\sqrt{\log m}\})}$.
The clause branch for $k=3$ is $\mathrm H_{\rm cl}$ of `attempts/lemma7-enp-under-H.md`, with time $(N+m)^d2^{3C_Hm/\sqrt{\log_2m}}$.

**Verification key.** "yes (L0x)" means the statement was read at a primary source and recorded in `literature/0x`.
"yes (WC)", "yes (RA)", "yes (TWM)" refer to `research/williams-consequences-of-subexp-ksat.md`, `research/range-avoidance-toward-np.md`, `attempts/tc0-wires-magnification-gap.md`.
"yes (S)" means checked in this session at the URL given in §Sources.
"abs" means abstract only, "no" means not reached.
All web reading in this session went through a fetch tool that returns extracted text, not the PDF itself.

---

## Part 1. Inventory

Barrier letters. R = relativization, A = algebrization, N = natural proofs, L = locality.
"Evades X" means the proof is known or believed not to be subject to X.

| # | Technique | Theorem proved (source; Verified) | Evades, and why | Step needed for NP / P vs NP, and why it is not known |
|---|---|---|---|---|
| 1 | Arithmetization, sum-check | $\mathrm{IP}=\mathrm{PSPACE}$ (Shamir, JACM 1992; partial, L05). $\mathrm{MIP}=\mathrm{NEXP}$ (Babai–Fortnow–Lund 1991; no) | R (oracle with $\mathrm{coNP}^A\not\subseteq\mathrm{IP}^A$, Fortnow–Sipser; no). Not A (Aaronson–Wigderson; yes, abs, L05/L06) | These are inclusions. A separation needs a collapse hypothesis to contradict. AW give $A,\tilde A$ with $\mathrm{NP}^{\tilde A}\subseteq\mathrm P^A$, so arithmetization plus relativizing steps cannot separate P from NP |
| 2 | Karp–Lipton via interactive proofs, then diagonalization | $\mathrm{MA}_{\mathrm{EXP}}\not\subseteq\mathrm{P/poly}$ (Buhrman–Fortnow–Thierauf, CCC 1998; yes, L05) | R (BFT Thm 4.1 gives an oracle with $\mathrm{MA}_{\mathrm{EXP}}^A\subseteq\mathrm P^A/\mathrm{poly}$). N (diagonalization, no large property). Not A | Replace $\mathrm{MA}_{\mathrm{EXP}}$ by NEXP. That is derandomization of MA, which by IKW02 (yes, L02) already implies $\mathrm{NEXP}\not\subseteq\mathrm{P/poly}$, a non-algebrizing statement (AW) |
| 3 | Same, with function-restricted proofs and one advice bit | $\mathrm{MA}/1\not\subseteq\mathrm{SIZE}[n^k]$, $\mathrm{PromiseMA}\not\subseteq\mathrm{SIZE}[n^k]$ (Santhanam, ECCC TR07-005; yes, L06). $\mathrm{PP}\not\subseteq\mathrm{SIZE}[n^k]$ (Vinodchandran; yes, L05) | R, N ("neither relativize nor naturalize", Santhanam). Not A | Remove Merlin–Arthur and the advice. Wilson's oracle has $\mathrm{NP}^B\subseteq\mathrm{E}^{\mathrm{NP}^B}\subseteq\mathrm{SIZE}^B[O(n)]$ (partial, via Vyas–Williams, RA). AW's abstract says algebrization explains "PromiseMA but not NP" |
| 4 | Algorithmic method (SAT algorithm + easy witnesses + NTIME hierarchy) | $\mathrm{NEXP}\not\subseteq\mathrm{ACC}^0$; $\mathrm E^{\mathrm{NP}}$ has no depth-$d$ $\mathrm{ACC}[m]$ circuits of size $2^{n^\delta}$ (Williams, JACM 2014, Thms 1.1, 1.2; yes, L02) | R (IKW connection fails relative to an oracle, Vyas–Williams ITCS 2023 Thm 11; yes, RA). N (no largeness; Williams STOC 2013 "Natural proofs versus derandomization"; yes, L05). A (believed; Williams SICOMP 2013 App. C says "we believe"; yes, S) | (i) A SAT/CAPP algorithm with savings $n^{\omega(1)}$ for a class containing depth-3 $\mathrm{TC}^0$; none is known (lacker.io frontier page; S, secondary). (ii) Lowering NEXP to NP, see row 5 |
| 5 | Easy witness lemma for NP and NQP | $\mathrm{NQP}\not\subseteq\mathrm{ACC}^0\circ\mathrm{THR}$ of size $n^{\log^kn}$ (Murray–Williams, STOC 2018; yes, L02) | as row 4 | MW18 Thm 1.1 reaches NP only as $\mathrm{NTIME}[n^{ck^4/\varepsilon}]\not\subseteq\mathcal C\text{-}\mathrm{SIZE}[n^k]$, and needs Gap-UNSAT for size $2^{\varepsilon n}$ in time $2^{(1-\varepsilon)n}$. The ACC algorithm saves only $2^{n^\varepsilon}$ at size $2^{n^\varepsilon}$. No theorem of this family concludes $\mathrm{NP}\not\subseteq\mathcal C$ for all polynomial sizes |
| 6 | Refuters, PCPs of proximity, CAPP | A.e. average-case: some $f\in\mathrm E^{\mathrm{NP}}$ is not $(\tfrac12+2^{-n^\varepsilon})$-computed by $\mathrm{ACC}^0$ of size $2^{n^\varepsilon}$ for all large $n$ (Chen–Lyu–Williams, FOCS 2020; yes, L02). Chen–Ren STOC 2020 (yes, L02). $\mathrm E^{\mathrm{NP}}$ needs $\mathrm{THR}\circ\mathrm{THR}$ of size $n^{2.5-\varepsilon}$ (Chen–Tal–Wang, ECCC TR26-039; abs, S) | as row 4 | Same two steps as rows 4 and 5. The class stays at $\mathrm E^{\mathrm{NP}}$ or NQP |
| 7 | $\mathrm E^{\mathrm{NP}}$ from subexponential SAT | ETH false $\Rightarrow\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}(O(n))$ (Williams SICOMP 2013 Thm 6.1; yes, S). Variants from SETH/NSETH false (JMV15 Cor 3, yes, WC; CGIMPS16) | R for the conclusion (Wilson). Conditional | The conclusion is non-uniform and for $\mathrm E^{\mathrm{NP}}$. Lemma 7 is the quantitative form under H |
| 8 | Iterated win-win, range avoidance | $\mathrm S_2\mathrm E\not\subseteq\text{i.o.-}\mathrm{SIZE}[2^n/n]$ (Chen–Hirahara–Ren, Li, STOC 2024; yes, L02). $\mathrm E^{\mathrm{prMA}}/_1\not\subseteq\mathrm{SIZE}[\Omega(2^n/n)]$ (Ren–Williams TR26-118; yes, L02) | CHR/Li **relativize** (authors' statement). N only (no large constructive property is exhibited). Ren–Williams uses PCP | $\mathrm{Avoid}\in\mathrm{FP}^{\mathrm{NP}}$ would give $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[2^n/n]$ (Korten). This is blocked for relativizing proofs by Wilson's oracle. Reaching NP needs a superpolynomially long hard string, not obtainable by scaling (RA) |
| 9 | Non-black-box and oracle-instantiated reductions in meta-complexity | Random oracle $O$: NP-hard problem $\le\mathrm{MCSP}^O$ (Ilango FOCS 2023; abs, L03). Partial MCSP is NP-hard (Hirahara FOCS 2022; abs, L03). Worst-to-average for $K^t$/MCSP approximation (Hirahara FOCS 2018; abs, L03) | R for Hirahara 2022 (Ko's oracle, as cited there). Hirahara 2018 is non-black-box | NP-hardness of total, oracle-free MCSP is open (L03). If proved it gives equivalences and the exclusion of Heuristica, not a lower bound. An unconditional hardness proof for MCSP is still required |
| 10 | Pseudodeterministic constructions | Canonical $n$-bit prime in randomized polynomial time for infinitely many $n$ (Chen–Lu–Oliveira–Ren–Santhanam, FOCS 2023; abs, L06) | Not a lower bound. Relativization status not stated in the abstract. L06 lists the win-win step as relativizing without a source | Produces algorithms. Its separations are of BPP-versus-EXP type. No step toward NP is formulated |
| 11 | Alternation trading | $\mathrm{SAT}\notin\mathrm{DTISP}[n^c,n^{o(1)}]$ for $c<2\cos(\pi/7)$ (Williams 2008; secondary, L02) | **Disputed.** L06 found no primary source saying the proofs relativize. Williams' 2018 lecture notes give an oracle with $\mathrm{NTIME}^A[n]\subseteq\mathrm{TS}^A[n^{1.1},\log n]$ when the oracle tape is not charged to space, and record that the conclusion "is evidently not widely accepted". L06's own reading is that the proofs relativize in the query-bounded model | Buss–Williams: the rule set stops exactly at $2\cos(\pi/7)$ (yes, L06). Sublinear space only. No space-unrestricted statement follows |
| 12 | Restriction arguments for threshold circuits, with magnification | Parity needs $n^{1+c^{-d}}$ wires in depth-$d$ $\mathrm{TC}^0$, $c\approx2.41$ (Impagliazzo–Paturi–Saks 1997; secondary, L01) | N: no (it is natural). L: the argument does not localize (TWM Lemmas L1–L2, audited once) | Chen–Tell (abs, L01) need $n^{1+c^{-d}}$ for every $c>1$ for an $\mathrm{NC}^1$-complete function. Existential restrictions say nothing about MCSP-type or sparse targets, which are trivial on large subcubes (TWM Lemma T) |

Observation.
Every row whose proof is non-relativizing either uses arithmetization (rows 1–3, algebrizing) or uses the structure of a specific weak circuit class through an algorithm (rows 4–7).
Rows 8 and 10 relativize or are not lower bounds.
No row has an NP conclusion.

---

## Part 2. Thresholds

### (a) What the theorems require

Here $n$ is the number of circuit inputs.

| Theorem (Verified) | Algorithm required | Conclusion |
|---|---|---|
| Wil13 Thm 1.1 (yes, S) | Circuit-SAT, $n^k$ gates, time $2^n\mathrm{poly}(n^k)/s(n)$, $s$ superpolynomial, every $k$, (co-non)deterministic | $\mathrm{NEXP}\not\subseteq\mathrm{P/poly}$ |
| Wil13 Thm 1.2 (yes, S) | Circuit-SAT, $m$ gates, time $O(2^{(1-\delta)n}\mathrm{poly}(m))$ | $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[2^{\varepsilon n}]$ |
| Wil13 Thm 3.5 (yes, S) | $\mathcal C$-SAT, $n^c$ gates, time $2^{n/3}\mathrm{poly}(n^c)/s(n)$ | $\mathrm E^{\mathrm{NP}}$ has no poly-size $\mathcal C$-circuits |
| Wil13 Thm 6.1 (yes, S) | 3-SAT in $2^{\varepsilon n}$ for every $\varepsilon$ | $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}(O(n))$ |
| Wil14 Thm 3.2 (yes, WC) | $\mathcal C$-SAT on $n+c\log n$ inputs, depth $2d+b$, size $O(nS(2n)+S(3n))$, time $O(2^n/n^c)$ | $\mathrm E^{\mathrm{NP}}$ has no depth-$d$ size-$S$ $\mathcal C$-circuits |
| MW18 Thm 1.1 (yes, WC) | Gap-$\mathcal C$-UNSAT, size $2^{\varepsilon n}$, nondeterministic time $O(2^{(1-\varepsilon)n})$ | $\forall k$: $\mathrm{NTIME}[n^{ck^4/\varepsilon}]\not\subseteq\mathcal C\text{-}\mathrm{SIZE}[n^k]$ |
| MW18 Thm 1.2 (yes, WC) | same, size $2^{n^\varepsilon}$, time $O(2^{n-n^\varepsilon})$ | $\mathrm{NQP}\not\subseteq\mathcal C\text{-}\mathrm{SIZE}[2^{\log^kn}]$ |
| JMV15 Cor 2 (yes, WC) | $\mathcal C$-SAT in $2^n/n^{\omega(1)}$, $\mathcal C$ = linear size, linear-size series-parallel, linear-size log-depth, quasi-poly $\mathrm{SYM}\circ\mathrm{AND}$ | $\mathrm E^{\mathrm{NP}}\not\subseteq\mathcal C$ |
| Chen–Williams CCC 2019 Thm 5, Thm 8, Cor 10 (yes, S, full text through extraction) | CAPP with constant error $\delta$ for poly-size $\mathrm{AND}_2\circ\mathcal C$, $\mathrm{OR}_2\circ\mathcal C$ or $\oplus_2\circ\mathcal C$, or Gap-UNSAT for $\mathrm{AND}_3\circ\mathcal C$, in $2^n/n^{\omega(1)}$ for every polynomial size. For $\mathrm{THR}\circ\mathrm{THR}$: SAT or CAPP in $2^n/n^{\omega(1)}$; SAT for $\mathrm{THR}\circ\mathrm{MAJ}$ or $1/\mathrm{poly}$-error CAPP for $\mathrm{MAJ}\circ\mathrm{MAJ}$ suffices | $\mathrm{NEXP}\not\subseteq\mathcal C$, resp. $\mathrm{NEXP}\not\subseteq\mathrm{THR}\circ\mathrm{THR}$. Thm 6: time $2^{n-\delta n}$ gives $\mathrm{NP}\not\subseteq\mathcal C\text{-}\mathrm{SIZE}[n^k]$ for each $k$ |
| Chen–Tell STOC 2019 (abs, L01) | Quantified derandomization of depth-$d$ $\mathrm{TC}^0$ with $n^{1+1.61^{-d}}$ wires in time $2^{n^{o(1)}}$ | $\mathrm{NEXP}\not\subseteq\mathrm{TC}^0$ |

The $\mathrm E^{\mathrm{NP}}$ theorems need the least savings ($n^{c}$ in Wil14 Thm 3.2), but the circuit fed to the algorithm has size $nS$, or $3S+O(n)$ in the construction of Thm 6.1 and Lemma 7.

### (b) What H provides, and where it lies

By Lemma 7, Cor. 2′ (audited), H gives Circuit-SAT (indeed #SAT) for $S$ gates over $B_2$ in time
$$\mathrm{poly}(n+S)\cdot2^{12C_H(S+1)/\sqrt{\log_2(4S+1)}},$$
independently of $n$.
This is below $2^{(1-\delta)n}$ exactly when $S\le c\,n\sqrt{\log n}$ for a suitable constant $c$.
The variable branch of H instead tolerates $A\le c\,n\sqrt{\log n}/\log\log n$ auxiliary variables with any polynomial number of clauses of width $k\le c'(\log n)^{1/4}/\sqrt{\log\log n}$.

**Is Lemma 7 new relative to the unconditional state of the art? Yes, as a size bound; no, as an implication type.**
- Best unconditional bound for an explicit function over $B_2$: $3.5n-O(\log n)$ for a function in P (Mishra–Santhanam, ECCC TR26-260, unrefereed; yes, L01), before that $3.1n-o(n)$ (Li–Yang STOC 2022; secondary, L01).
- Belova–Kulikov–Mihajlin–Ratseeva–Reznikov–Sharipov, arXiv:2205.07709 §1.1: the $3.1n-o(n)$ bound "remains the best known even for the much larger class of functions from $\mathrm E^{\mathrm{NP}}$" and even for series-parallel circuits; their Open Problem 2 asks for $\omega(n)$ for series-parallel circuits and $\mathrm E^{\mathrm{NP}}$ (yes, S).
- Williams SICOMP 2013, footnote 5: "linear size circuit lower bounds are not known for this class" (yes, S).
- The near-maximum bounds are for $\mathrm S_2\mathrm E$, $\mathrm{ZPE}^{\mathrm{NP}}$, $\mathrm E^{\mathrm{prMA}}/_1$, not $\mathrm E^{\mathrm{NP}}$, and Wilson's oracle gives $\mathrm E^{\mathrm{NP}^B}\subseteq\mathrm{SIZE}^B[O(n)]$.
- So no unconditional $\omega(n)$ bound is known for $\mathrm E^{\mathrm{NP}}$, and $c\,n\sqrt{\log n}$ exceeds every known unconditional bound.
The implication "ETH false $\Rightarrow$ superlinear" is Williams' Thm 6.1; Lemma 7 adds the rate and the constants.

**Candidate classes with better encodings.**
For a size-$s$ circuit of class $\mathcal C$ the columns give the cost of a count-preserving bounded-width CNF and the largest size at which H is non-trivial.

| Class | Encoding cost | H non-trivial up to | Best unconditional bound | Gain |
|---|---|---|---|---|
| General $B_2$ circuits | $4S+1$ clauses, $S$ aux | $S\le c\,n\sqrt{\log n}$ | $3.5n$ (P), nothing more for $\mathrm E^{\mathrm{NP}}$ | **yes (Lemma 7)** |
| Series-parallel, linear-size log-depth | same | same | $\omega(n)$ open for $\mathrm E^{\mathrm{NP}}$ (2205.07709) | yes, as special cases of Lemma 7 only |
| $B_2$ formulas, $L$ leaves | $L-1$ gates | $L\le c\,n\sqrt{\log n}$ | $n^2/\log n$ in P (Nechiporuk; standard, L01) | none |
| De Morgan formulas | same | same | $n^{3-o(1)}$ (Håstad, as cited in Wil13 fn 5; S) | none |
| Branching programs, size $s$ | $O(s)$ gates (mine) | $s\le c\,n\sqrt{\log n}$ | $n^2/\log^2n$ in P (L01) | none |
| $\mathrm{SYM}\circ\mathrm{AND}_k$, $s$ gates | $O(ks)$ gates (WC) | $ks\le c\,n\sqrt{\log n}$ | $2^{\Omega(n/(k4^k))}$ in P (HG91+BNS92; yes/partial, WC) | none |
| $\mathrm{ACC}^0$, sparse or not | Tseitin | linear wires | $2^{n^\delta}$ for $\mathrm E^{\mathrm{NP}}$ (row 4) | none |
| $\mathrm{THR}\circ\mathrm{THR}$, $w$ wires | $\Theta(w)$ clauses for majority gates (mine) | $w\le c\,n\sqrt{\log n}$, less than $\sqrt{\log n}$ full gates | $\tilde\Omega(n^{1.5})$ gates, $\tilde\Omega(n^{2.5})$ wires in P (Kane–Williams; abs, L01). Size $n^{2.5-\varepsilon}$ for $\mathrm E^{\mathrm{NP}}$ (Chen–Tal–Wang) | none |
| Depth-$d$ $\mathrm{TC}^0$, $w$ wires, fixed $d$ | $\Theta(w)$ | $w\le c\,n\sqrt{\log n}$ | $n^{1+2.41^{-d}}$ wires for parity (IPS97) | none |
| Depth $\ge3$ threshold circuits, counted in gates | $\ge$ wires$/k$ clauses (mine) | see below | no superlinear gate bound for general depth 3 (L01) | not established |

The last line is the only place where a gain is not excluded.
The clause branch needs clauses $\ge$ wires$/k$, since every relevant wire variable must occur in a clause, so it never beats the wire bounds above.
The variable branch ignores the clause count.
A gain would need a bounded-width count-preserving (or satisfiability-preserving) definition of a fan-in-$f$ threshold gate with $o(f)$ auxiliary variables, so that an $s$-gate depth-3 circuit costs $\le c\,n\sqrt{\log n}/\log\log n$ auxiliary variables at some $s>n$.
I know no such encoding.
The only lower bound I can prove on the number $a$ of auxiliary variables for $\mathrm{AND}_f$ or $\mathrm{OR}_f$ in width $k$ is $a\ge\log_2(f/k)$ (mine, unaudited; all clauses falsified at $(1^f,0,z)$ must contain $x_i$ for each $i$ whose witness is $z$).
The standard chain encoding uses $\Theta(f/k)$.
The gap between these is open here.
Width-3 CNFs alone are not usable as the class $\mathcal C$, because they are not closed under negation at small cost and their lower bounds are trivial (WC §1.2).
Nondeterministic circuits gain nothing either: the witness check needs both $f$ and $\neg f$, and certifying totality of the guessed pair is a $\Pi_2$ statement (mine).

**Answer to (b).** No class was found in which H, through any encoding considered, beats the required threshold at a size with no known lower bound, except general circuits at $S\le c\,n\sqrt{\log n}$ and its subclasses.

### (c) Weakest improvements, as targets on the exponent

Write the hypothesis as "3-SAT (or #3-SAT) with $m$ clauses in time $\mathrm{poly}(m)\cdot2^{\mu(m)}$", $\mu$ increasing.
H has $\mu_H(m)=3C_Hm/\sqrt{\log_2m}$.

*Generalised Lemma 7 (mine; same proof, not written out or audited).*
With $\ell=3n+a$ and $\kappa$ the clause-map constant, if
$$\mu\big(12\,s(\ell)+4\kappa\ell/3+O(1)\big)\le(1-\delta)\,\ell/3\quad\text{for some }\delta>0\text{ and all large }\ell,$$
then $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[s]$ (i.o.).
For $\mu=\mu_H$ this is $s=c\,n\sqrt{\log n}$, $c<1/(108C_H)$, as in Lemma 7.
For $\mu(m)=Cm/g(m)$ with $g$ slowly varying it gives $s\approx n\,g(n)/(36C)$.

| Target | Existing theorem used | Required exponent | Distance from H |
|---|---|---|---|
| (i) $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[n^{1+\varepsilon}]$, general circuits | Wil13 Thm 3.5 read at one fixed exponent, or the generalised Lemma 7 (both readings are mine) | $\mu(m)\le\tfrac{1-\delta}{3}(m/12)^{1/(1+\varepsilon)}$, i.e. time $2^{O(m^{1-\varepsilon/(1+\varepsilon)})}$ with a small constant | H has $m^{1-o(1)}$. A polynomial saving in the exponent is missing |
| (i′) any $\mathrm E^{\mathrm{NP}}$ bound beyond Lemma 7 | generalised Lemma 7 | $\mu(m)=Cm/g(m)$ with $g=\omega(\sqrt{\log m})$ gives $\mathrm{SIZE}[\Theta(n\,g(n))]$ | Continuous. Every improvement of the $\sqrt{\log}$ moves the bound |
| (ii-a) $\mathrm{NEXP}\not\subseteq$ poly-size $\mathrm{THR}\circ\mathrm{THR}$ | Chen–Williams Cor 10 via #SAT for $\mathrm{MAJ}\circ\mathrm{MAJ}$ | Size $n^k$ has $\le n^{k'}$ wires, $m=O(n^{k'})$. Need $\mu(m)\le(m/C)^{1/k'}-\omega(\log m)$ for every $k'$ | Same as (iii) |
| (ii-b) depth-2, size $n^{1+\varepsilon}$ | — | — | Not a target. Already known in P up to $\tilde\Omega(n^{1.5})$ gates, and $n^{2.5-\varepsilon}$ for $\mathrm E^{\mathrm{NP}}$ |
| (ii-c) $\mathrm E^{\mathrm{NP}}$ vs depth-3 threshold circuits with $n^{1+\varepsilon}$ gates | Wil14 Thm 3.2 | Thm 3.2 multiplies the gate count by $n$, and each gate has fan-in $\ge n$ in the worst case, so $m\ge n^{3+\varepsilon}$. Need $\mu(m)\le m^{1/(3+\varepsilon)}-\omega(\log m)$ or smaller (mine, rough) | Polynomial saving in the exponent missing |
| (ii-d) $\mathrm{NEXP}\not\subseteq\mathrm{TC}^0$ | Chen–Tell | #SAT for $w=n^{1+1.61^{-d}}$ wires in $2^{n^{o(1)}}$, i.e. $\mu(m)=m^{o(1)}$ | H has $m^{1-o(1)}$ |
| (iii) $\mathrm{NEXP}\not\subseteq\mathrm{P/poly}$ | Wil13 Thm 1.1 with Tseitin, $m\le4n^k+1$ | For every $k$ an algorithm with $\mu_k(m)\le(m/4)^{1/k}-\omega(\log m)$. This is $\mathrm{NP}\subseteq\bigcap_\varepsilon\mathrm{DTIME}[2^{n^\varepsilon}]$ in clause form | H has $m/\sqrt{\log m}$. ETH must fail in the strongest subexponential form |
| (iv) $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^k]$, each $k$ | MW18 Thm 1.1 | Circuits with $n$ inputs and $m\approx2^{\varepsilon n}$ gates in time $2^{(1-\varepsilon)n}=m^{(1-\varepsilon)/\varepsilon}$. Via Tseitin this is polynomial-time 3-SAT on such instances | H gives $2^{m/\sqrt{\log m}}$ |

These are sufficient conditions through the stated reductions, not necessary ones.
A direct algorithm for a circuit class could meet a theorem without passing through 3-SAT.

### (d) Can either 2026 method cross a threshold within its formalised scheme?

Floors on record.
Anthropic grid scheme $\mathcal A$: certified time $\ge2^{\Omega(m/\log m)}$, in the paper's setting only (square grid, occupancy $\equiv1$); this is the auditor's repair of Corollary 5, ledger status [H], not audited by a second agent; the general-occupancy version is refuted as an inference (`sat-scheme-exponent-limit.md`, `beyond-scheme-floor.md`).
OpenAI routes $\mathcal O_1$, $\mathcal O_2$: floors of the form $2^{n/(C\log n)^{1/2}}$ under listed structural assumptions (`common-sqrtlog-barrier.md`, Props 3.3–3.4, one audit, 3.3 after an unaudited repair).

| Target | $\mathcal A$ | $\mathcal O_1,\mathcal O_2$ |
|---|---|---|
| (i) $n^{1+\varepsilon}$ for $\mathrm E^{\mathrm{NP}}$ | No. Needs $\mu=O(m^{1-\varepsilon'})$; floor is $m/\log m$ | No |
| (i′) beyond $c\,n\sqrt{\log n}$ | At most $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[c\,n\log n]$, and only if the floor $\rho\to\tfrac12$ is attained, which is open | No. The exponent $\tfrac12$ of the logarithm is the route floor; constants only |
| (ii-a), (ii-c), (ii-d) | No | No |
| (iii), (iv) | No | No |

All "No" entries are relative to the formalised schemes and inherit the audit status of the floors.
They are not statements about all algorithms.

---

## Part 3. Conclusion for the project

No row of Part 1 has a formulated step toward NP that is within reach.
The non-relativizing rows stop at MA-type classes (arithmetization, algebrizing) or at $\mathrm E^{\mathrm{NP}}$/NQP against classes with a known SAT algorithm.
On the threshold side, every target except one needs a polynomial saving in the exponent of 3-SAT, which both 2026 schemes exclude for themselves.
The one movable item is (i′).
It is conditional on H, concerns $\mathrm E^{\mathrm{NP}}$, and says nothing about NP or P vs NP.
The exact statement to prove has two parts.
First, an algorithmic one inside scheme $\mathcal A$: a crossing decomposition $\sum_{i\in I}A_i=d\,[x=v][y=u]$ on $\lambda$-bit strings with $|I|=\lambda^{O(1)}$ and ratio $\rho=2^{\alpha-1}$ for some $\alpha<\tfrac12$ (by `common-sqrtlog-barrier.md` Prop. 3.2 this needs a graded algebra with the duality of the manuscript's Lemmas 9(c) and 10 and growth exponent $\alpha$; conditional, existence open), which would give 3-SAT in time $2^{O(m/(\log m)^{1-\alpha})}$.
Second, the generalised Lemma 7 displayed in (c), written out and audited, which would turn this into
$$\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}\big[c\,n(\log n)^{1-\alpha}\big],$$
with ceiling $c\,n\log n$ for the scheme.
A secondary open point, of unknown difficulty and probably negative, is the encoding question of (b): whether fan-in-$f$ threshold gates admit bounded-width definitions with $o(f)$ auxiliary variables.

---

## Sources checked in this session (S)

- Williams, SICOMP 2013, author copy, `people.csail.mit.edu/rrw/improved-algs-lbs2.pdf`: Thms 1.1, 1.2, 3.5, 6.1, footnote 5, Appendix C.
- Belova et al., `arxiv.org/pdf/2205.07709`: §1.1, §2.1, Open Problem 2 (first 100000 characters only).
- Chen–Williams, CCC 2019, LIPIcs.CCC.2019.19 (record at drops.dagstuhl.de) and full text at `core.ac.uk/download/225000525.pdf` (first 100000 characters): Thms 1, 3, 5, 6, 8, Cor 10.
- Chen–Tal–Wang, `eccc.weizmann.ac.il/report/2026/039/`: abstract. The abstract says "size", not gates.
- `lacker.io/complexity/problems/b2-circuit-lower-bound-3-1n.html` and `.../circuit-sat-frontier-beyond-acc0-thr.html`: secondary, used only for "no superlinear bound for $\mathrm E^{\mathrm{NP}}$" and "no SAT algorithm for poly-size depth-3 $\mathrm{TC}^0$".

Not verified anywhere in the project: Babai–Fortnow–Lund, Fortnow–Sipser oracle, Ko's oracle, CGIMPS16 beyond WC's reading, the exact hypotheses of Chen–Lyu–Williams for the a.e. $\mathrm E^{\mathrm{NP}}$ bound, the relativization status of row 10.
Babai–Fortnow–Lund and the Fortnow–Sipser oracle are stated as standard knowledge, without any source check.
