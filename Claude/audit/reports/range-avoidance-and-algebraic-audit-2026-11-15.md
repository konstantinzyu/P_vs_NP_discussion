# Audit: `range-avoidance-toward-np.md` and `algebraic-to-boolean-implications.md`

Date: 2026-11-15. Auditor: Claude (checking agent). First audit of both files.

Method: every statement re-derived by hand where it is an argument; every citation re-fetched in this session where reachable.
"Verified: yes (…)" means the text was read today at the named page. "Verified: no" means the page was unreachable from this session (the session's fetch allowlist blocked `hanlin-ren.github.io`, `sciencedirect.com`, `webusers.imj-prg.fr`, `ar5iv.labs.arxiv.org/html/cs/0610009`; HAL returned a bot wall).

## 0. Checklist applicability

Neither file claims a separation or a collapse; both are literature maps with a few elementary lemmas.
§0 (statement hygiene): applied; three quantifier/uniformity defects found (F1-e uniform constant, F1-f/[B] class error, F2 "strictly stronger").
§1 (barriers): relativization is the *subject* of File 1 §2(b) and is checked in F1-e; natural proofs, algebrization, locality, proof complexity: not applicable (no lower-bound argument is offered).
§2, §3: not applicable.
§4 (dependencies): applied item by item below.

---

# FILE 1: range avoidance

## F1-a. Quoted statements

**Korten 2021.** Verified: yes (arXiv abstract `arxiv.org/abs/2106.00875v1`; body via `ar5iv.labs.arxiv.org/html/2106.00875`, first 100k characters).
Theorem 10 ("There is a $\mathrm P^{\mathrm{NP}}$ algorithm for Empty iff $\mathrm E^{\mathrm{NP}}$ contains a language of circuit complexity $2^{\Omega(n)}$") and Corollary 2 ($2^{\Omega(n)}\iff 2^n/2n$) confirmed with those numbers.
The label "Thm 9" for APEPP-completeness was **not** confirmed (the statement appears unnumbered in the introduction in the portion read).
The file's open caveat on quantifiers is now resolved: Korten's §2 convention is that "requires circuits of size $s$" means all but finitely many $n$ (a.e.).
Verdict: NO GAP FOUND IN CHECKS {abstract, Thm 10, Cor 2, a.e. convention}; remaining risk: the number "Thm 9".

**Chen–Hirahara–Ren.** Verified: yes (`arxiv.org/abs/2309.12912` abstract; ar5iv body).
Abstract matches the file, including "Our proofs relativize."
Theorem 1.5 matches (constant $d$, infinitely many $n$, size $n^d$, probability $2/3$), and Theorems 1.2, 1.3, 1.5, Corollaries 1.4, 1.7 each carry "holds in every relativized world".
Verdict: NO GAP FOUND IN CHECKS {abstract, Thm 1.5, relativization clauses}.

**Li 2024.** Verified: yes (`arxiv.org/abs/2310.17762`; ECCC TR23-156 rev. 1).
Theorem 1.1 (single-valued $\mathrm{FS_2P}$ algorithm, all $n$), Theorem 1.2 ($\mathrm{S_2E}\not\subset$ i.o.-$\mathrm{SIZE}[2^n/n]$, "holds in every relativized world"), and Remark 4.9 ("it is not hard to verify that all our results above relativise") confirmed.
Verdict: NO GAP FOUND IN CHECKS {Thm 1.1, 1.2, Remark 4.9}.

**CHLR merged journal draft.** Verified: **no** (PDF unreachable).
The file's "Remark 4.10", the §1.1.2 sentence "relativisation barrier was known [Wil85, Hel86]" and "Open Problem 1.1" were not re-read.
The relativization claim itself does not depend on this draft: it is verified in both conference versions (CHR Thms 1.2–1.5; Li Remark **4.9**).
The CHR arXiv version contains Open Problem 1.1 but does **not** mention Wilson, and does not say an $\mathrm{FP}^{\mathrm{NP}}$ Avoid algorithm faces a relativization barrier.
Verdict: UNPROVED DEPENDENCY (citation not re-verifiable) for the three CHLR-specific quotes; the mathematical content survives via CHR + Li + Wilson.

**Ghentiyala–Li–Stephens-Davidowitz.** Verified: yes (ECCC TR25-210 page and rev. 1 PDF).
Theorem 1.1 = Theorem 5.2 ($\mathrm{BPP}^{\mathrm{Avoid}}\subseteq\mathrm{AM}\cap\mathrm{coAM}$, promise version), the §2.1 reduction notion, footnote 8, the collapse "to AM [BHZ87]", and the rev. 1 note ("Replaced the incorrect proof … with a correct one", 2026-09-20) all confirmed.
"STOC 2026" is **not** stated in the ECCC report; venue unverified.
Verdict: NO GAP FOUND IN CHECKS {Thm 1.1/5.2, §2.1, fn. 8, revision note}; remaining risk: venue; the replaced proof is seven weeks old and unrefereed in its corrected form.

## F1-b. Proposition 1 (scaling)

Part (i) is correct: a size-$s$ circuit for $L_n$ has an encoding $\langle C\rangle\in\{0,1\}^N$ with $\mathrm{PTT}_{n,s}(\langle C\rangle)=y$.
Part (ii) is correct.
The "proof of the dichotomy" contains a gap.

INVALID INFERENCE at "Any algorithm must write its $N+1$ output bits, so $T\ge N$".
This bounds only algorithms that output $y$ *explicitly*.
Deciding $x_i\in L$ needs one bit $y_i$, and nothing in Proposition 1 excludes a single-valued algorithm with *implicit* (locally computable) output: given $n$, $s=n^{\log n}$ and $i$, return bit $i$ of a canonical non-output of $\mathrm{PTT}_{n,s}$ in time $\mathrm{poly}(n)$.
Such an object is exactly a language witnessing [C], so its existence is as hard as the goal; but then the correct conclusion is "explicit-output Avoid algorithms cannot reach [C]", not "[C] is not reachable by scaling any Avoid algorithm".
The sentence "A single $L\in\mathrm{S_2P}$ outside every $\mathrm{SIZE}[n^k]$ would need … $N=n^{\omega(1)}$ bits of output, hence superpolynomial time" is false as a statement about $L$ and true only about this construction.

Minor: with the stated encoding constant $c$, the exponential case gives $s=2^n/(c'n)$ with $c'>c$, not $2^n/n$; the sharp constant in [CHR24, Li24] needs the tight circuit count, which the file does not reproduce.
The bound $s\approx t/\log t$ is an upper limit of the method; the actual loss is polynomial ($s\approx t^{1/d}$ for a degree-$d$ algorithm). The file says "only up to", which is accurate.

Verdict: INVALID INFERENCE at the dichotomy step (scope: explicit output only); parts (i), (ii) NO GAP FOUND.

## F1-c. Lemma 2

Checked in full; Karp–Lipton is not needed.
$\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\mathrm{NP/poly}\subseteq\mathrm{P/poly}$: the language $\{(x,a)\}$ is in NP, take its circuits at length $n+|a_n|$ and hard-wire $a_n$. Correct.
$\mathrm{NP}^{\mathrm{P/poly}}\subseteq\mathrm{NP/poly}$: advice = oracle circuits for all lengths $\le p(n)$; the NP machine evaluates them. Correct (polynomially many polynomial-size circuits).
Induction: $\Sigma_{i+1}\mathrm P=\mathrm{NP}^{\Sigma_i\mathrm P}\subseteq\mathrm{NP}^{\mathrm{P/poly}}\subseteq\mathrm{NP/poly}\subseteq\mathrm{P/poly}$. Correct; the advice composition is a single level per induction step, so sizes stay polynomial at each fixed level, which is all that "$\mathrm{PH}\subseteq\mathrm{P/poly}$" requires.
The converse direction uses only $\mathrm{NP}\subseteq\mathcal C$.
Verdict: NO GAP FOUND IN CHECKS {both inclusions, induction, advice sizes}; remaining risk: none identified.

## F1-d. Lemma 3

The lemma is valid propositional logic.
Each listed hypothesis is implied by $\mathrm P=\mathrm{NP}$: Avoid $\in\mathrm{FP}^{\Sigma_2\mathrm P}$ (lexicographically first non-output), which becomes FP; the $\mathrm{FS_2P}$/$\mathrm{FZPP}^{\mathrm{NP}}$ algorithms are theorems; Circuit-SAT becomes polynomial. Checked.

Two defects.
1. MISSTATED at §2(c) "Direction": "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{FP}^{\mathrm{NP}}=\mathrm{FP}\ni$ Avoid". Avoid $\in\mathrm{FP}^{\mathrm{NP}}$ is the open $\mathrm E^{\mathrm{NP}}$ question (the file says so itself in §4.1). The correct class is $\mathrm{FP}^{\Sigma_2\mathrm P}$; the conclusion is unaffected.
2. INVALID INFERENCE (as a *barrier* claim) at "[C] … by Lemma 3 it is not reachable from any hypothesis implied by $\mathrm P=\mathrm{NP}$", and §4.5 "blocked by … Lemma 3". Lemma 3 says that proving "$H\Rightarrow\mathrm{NP}\not\subseteq\mathrm{P/poly}$" proves $\mathrm P\ne\mathrm{NP}$. That is true of *every* proof of $\mathrm{NP}\not\subseteq\mathrm{P/poly}$, with or without $H$, and for $H$ a theorem the implication is just the conclusion. So Lemma 3 is not an obstacle specific to avoidance and blocks nothing; its only content is that an Avoid-type hypothesis cannot be the *sole* non-trivial input, since the proof must contain a step false under $\mathrm P=\mathrm{NP}$.

Verdict: Lemma 3 NO GAP FOUND IN CHECKS {logic, three hypotheses}; INVALID INFERENCE where it is used as a barrier.

## F1-e. Proposition 4 (Wilson's oracle)

Sources.
Wilson 1985 (JCSS): Verified: **no** (primary not reachable).
Vyas–Williams ITCS 2023: Verified: yes (`people.csail.mit.edu/rrw/itcs23-oracles.pdf`): "Wilson's [43] construction of an oracle $B$ such that $\mathrm E^{\mathrm{NP}^B}\subset\mathrm{SIZE}[O(n)]^B$"; "it is known ([43]) that there is an oracle $A$ such that $\mathrm{NE}^A\subset\mathrm{SIZE}^A(O(n))$"; circuit model = fan-in-two AND/OR, NOT, gates for the slices $A_k$, size = number of wires, "each copy of $A_k$ contributes $k$". Theorems 11 and 12 as quoted in the file.
Independent secondary source: Aaronson, "Oracles are subtle but not malicious" (arXiv:cs/0504048), Verified: yes: "Wilson [40] gave relativized worlds where NP and $\mathrm P^{\mathrm{NP}}$ have linear-size circuits", and "the results of Kannan [18] and Bshouty et al. [8] relativize".

So items 1–2 are consistent with two secondary sources and with each other.
Consistency re-derived: relative to $A$, $\mathrm{NP}^A\subseteq\mathrm P^A/\mathrm{poly}$, relativized Karp–Lipton gives $\mathrm{PH}^A=(\Sigma_2\mathrm P\cap\Pi_2\mathrm P)^A$, and relativized Kannan (counting wire-size-$n^k$ oracle circuits, still $2^{O(n^k\log n)}$) gives a $\Sigma_3^A$ language outside $\mathrm{SIZE}^A[n^k]$. No contradiction with $\mathrm E^{\mathrm{NP}^A}\subseteq\mathrm{SIZE}^A[O(n)]$: by padding, the latter only forces $\Sigma_2\mathrm{TIME}^A[n^c]\subseteq\mathrm{SIZE}^A[O(n^c)]$, and Kannan's language against $n^k$ uses time $n^{c}$ with $c>k$. Checked.

Defect.
UNPROVED DEPENDENCY at item 1: "$\subseteq\mathrm{SIZE}^A[cn]$ for some constant $c$ and all $n$" (a constant uniform over the class).
The sources give $\mathrm{SIZE}^A[O(n)]$, i.e. a constant per language. A uniform constant is plausible for $\mathrm P^{\mathrm{NP}^A}$ from the construction (time $n^k\le2^n$ eventually, so no padding) but only for $n\ge n_0(L)$, and it is not stated in either source.
Consequently "$\mathrm{NP}\not\subseteq\mathrm{SIZE}[cn]$ for all $c$" and "$\mathrm{NE}\not\subseteq\mathrm{SIZE}[cn]$" are not shown to be relativization-blocked as written. What *is* blocked, with the sourced statement: $\mathrm{NP}\not\subseteq\mathrm{SIZE}[O(n)]$ (existence of one NP language without linear circuits), hence $\mathrm{NP}\not\subseteq\mathrm{SIZE}[n^{1+\varepsilon}]$, $\mathrm P^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[n^2]$, $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[2^{\varepsilon n}]$, and the strengthened Karp–Lipton collapses. Those remaining claims: NO GAP FOUND.

Item 3 (Cai, CHLR relativize): $\mathrm{S_2E}^A$ verified via Li Thm 1.2; "Cai relativizes" is asserted, not sourced — but $\mathrm{S_2P}^A\not\subseteq\mathrm{SIZE}^A[n^k]$ also follows from relativized Li + Proposition 1, so no dependency remains.

Verdict: NO GAP FOUND IN CHECKS {VW23, Aaronson, internal consistency, padding check} for items 1 (with $O(n)$), 2, 3; UNPROVED DEPENDENCY for the uniform constant; Wilson primary and Heller unverified.

## F1-f. Statements [A], [B], [C]

[C] as displayed ($\exists L\in\mathrm{S_2P}\ \forall k\ L\notin\mathrm{SIZE}[n^k]$) is equivalent to $\mathrm{NP}\not\subseteq\mathrm{P/poly}$ by Lemma 2 with $\mathcal C=\mathrm{S_2P}$. Correct.

COUNTEREXAMPLE in [B]: "equivalently $\exists L\in\mathrm{S_2P}$ (or $\mathrm{O_2P}\cap\mathrm{NP}$, or any class between NP and PH)".
$\mathrm{O_2P}\cap\mathrm{NP}$ is not between NP and PH, and $\mathrm{O_2P}\subseteq\mathrm{P/poly}$ (the file quotes this from [GLV24]; proof: take the length-$n$ yes-witness $y^*$ and no-witness $z^*$ as advice and output $V(x,y^*,z^*)$).
So "$\exists L\in\mathrm{O_2P}\cap\mathrm{NP}$ with $L\notin\mathrm{SIZE}[n^k]$ for all $k$" is unconditionally false, not equivalent to $\mathrm{NP}\not\subseteq\mathrm{P/poly}$. Delete the parenthetical option.

The two "not reachable" clauses of [C] inherit F1-b and F1-d.
[A]: the downward scaling of Korten's conditional to $\mathrm P^{\mathrm{NP}}$ is correct (define $L'_m$ from $L_{c\log m}$); "padding $n\mapsto2^{n/k}$" is loosely worded.

Verdict: [C] equivalence NO GAP FOUND; [B] COUNTEREXAMPLE (the $\mathrm{O_2P}\cap\mathrm{NP}$ clause); [C] reachability clauses INVALID INFERENCE as in F1-b, F1-d.

## File 1 overall

Verdict: **INVALID INFERENCE** at Proposition 1 (dichotomy scope) and at the barrier use of Lemma 3; **COUNTEREXAMPLE** to one clause of [B]; **UNPROVED DEPENDENCY** for the uniform constant in Prop. 4 and for the CHLR-draft quotes. The literature statements (Korten, CHR, Li, GLS, Wilson via VW23/Aaronson), Lemma 2, Lemma 3 as logic, and the equivalence [C] $\iff\mathrm{NP}\not\subseteq\mathrm{P/poly}$ survive.

Recommended status line:
`Status: audited 2026-11-15 (audit/reports/range-avoidance-and-algebraic-audit-2026-11-15.md) — citations verified except Wilson/Heller primaries and the CHLR draft; Lemma 2 and [C]⟺NP⊄P/poly stand; REQUIRED FIXES: Prop. 1 dichotomy holds for explicit-output algorithms only; Lemma 3 is not a barrier; delete "O₂P∩NP" in [B]; Prop. 4 item 1 to SIZE^A[O(n)] (no uniform c); §2(c) FP^NP → FP^{Σ₂P}.`

---

# FILE 2: algebraic → Boolean

## F2-a. Bürgisser 2000

Verified: yes, secondary-at-source (ScienceDirect unreachable; abstract read in the zbMATH/MaRDI record for DOI 10.1016/S0304-3975(99)00183-8, which reproduces it).
Content matches the file's quotation: Boolean parts identified; failure of Valiant's hypothesis gives nonuniform NC = nonuniform PH; characteristic zero and finite fields; "in the first case we assume a generalized Riemann hypothesis"; elimination of constants via Koiran's method.
Volume/pages (235, 71–88) not shown on the page read.
GRH usage as described in the file (only for eliminating constants in characteristic $0$) is consistent with the abstract and with Bürgisser 2009 ("this implies $\mathrm{PP}\subseteq\mathrm{NC/poly}\subseteq\mathrm{PP/poly}$, assuming the generalized Riemann hypothesis") and Bürgisser 2026.
Mahajan arXiv:1307.3863 §3 item 5 ($\mathrm{NC}^3$ under GRH): Verified: yes.
The finite-field depth "$\mathrm{NC}^2$" is the file's own reconstruction and stays unverified (flagged there).
Verdict: NO GAP FOUND IN CHECKS {abstract, GRH role, Mahajan item}; remaining risk: body of the paper not read; the displayed chain $\mathrm{NC/poly}=\mathrm{P/poly}=\mathrm{NP/poly}=\mathrm{PH/poly}$ is the file's expansion of "NC and PH nonuniform equal" (harmless).

Minor MISSTATED (Cor. 1.2): "$\mathrm{NP}\not\subseteq\mathrm{P/poly}$, which is strictly stronger than $\mathrm P\ne\mathrm{NP}$". Strictness is not known; write "implies, and is not known to be implied by".

## F2-b. Bürgisser 2009

Verified: yes (ECCC TR06-113 PDF).
Theorem 1.1 (four hypotheses, conclusion "$\tau(\mathrm{Per}_n)$ is not polynomially bounded"), Lemma 2.12 ("$\tau(\mathrm{Per}_n)=n^{O(1)}$ implies $\mathrm{PP}\subseteq\mathrm{P/poly}$"), Cor. 4.2 with GRH only there, the definition of hard-to-compute integer sequences, and "Shub and Smale [20] proved that the $\tau$-conjecture implies $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$" all confirmed. No GRH in the main theorem.
Verdict: NO GAP FOUND IN CHECKS {Thm 1.1, Lem 2.12, Cor 4.2, definitions}.

## F2-c. Bürgisser 2026, arXiv:2606.25121

Verified: yes (`arxiv.org/pdf/2606.25121`): it exists, author Peter Bürgisser, dated June 25, 2026, title as cited.
Confirmed verbatim: Theorem 1.1 (both implications); Conjecture 1.1; Corollary 4.12 (1) and (2); "$\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$ is implied by $\mathrm{NP}\not\subseteq\mathrm{BPP}$ in the Turing model; see [CKK+95] and [ABKPM09, Prop. 2.1]"; "$\#\mathrm P\not\subseteq\mathrm{P/poly}$ implies $\mathrm{VP}^0\ne\mathrm{VNP}^0$"; equivalence of $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$ and $\mathrm P^0_{\mathbb C}\ne\mathrm{NP}^0_{\mathbb C}$; definition of $\mathrm{VP}^0(u)$; "trivial, but the converse is unclear".
Unrefereed; the file's tag [T-preprint] is the right one.
Verdict: NO GAP FOUND IN CHECKS {all quoted sentences}; remaining risk: preprint, proofs not audited.

## F2-d. Proposition 3.3

Reconstruction.
(1) $\mathrm{NP}\subseteq\mathrm{BP}(\mathrm{NP}^0_{\mathbb C})$: correct (guess $y\in\mathbb C^m$, test $y_i(y_i-1)=0$, arithmetize the verifier).
(2) If $\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}$ then $\mathrm{NP}\subseteq\mathrm{BP}(\mathrm P_{\mathbb C})$.
(3) ABKPM Proposition 2.1. Verified: yes (ECCC TR05-037 rev. 1): "Proposition 2.1 $\mathrm P^{\mathrm{EquSLP}}=\mathrm{BP}(\mathrm P_{\mathbb C})$", i.e. with **arbitrary constants**, justified by "$\mathrm P^{\mathrm{EquSLP}}=\mathrm{BP}(\mathrm P^0_{\mathbb C})$" plus "constants can be eliminated in this setting [8, 28], hence $\mathrm{BP}(\mathrm P_{\mathbb C})=\mathrm{BP}(\mathrm P^0_{\mathbb C})$". So no separate elimination of constants for the hypothesis $\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}$ is needed: step (2) lands in $\mathrm{BP}(\mathrm P_{\mathbb C})$ and Prop. 2.1 absorbs the constants.
(4) "Schönhage [36] showed that EquSLP is in coRP": Verified: yes (same source). $\mathrm P^{\mathrm{coRP}}\subseteq\mathrm P^{\mathrm{BPP}}=\mathrm{BPP}$.

The argument is correct. The conclusion is two-sided BPP as stated, and can be strengthened for free: $\mathrm{NP}\subseteq\mathrm{BPP}\Rightarrow\mathrm{NP}=\mathrm{RP}$ (Ko 1982, standard, not re-fetched).

Attribution.
Not a new result: Bürgisser 2026 calls it an "observation" and cites [CKK+95] and [ABKPM09, Prop. 2.1].
I could **not** confirm that CKKLW 1995 states "$\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}\Rightarrow\mathrm{NP}\subseteq\mathrm{BPP}$" explicitly: in the Bonn PDF read today no such sentence was found (it has Theorem 12, Cor. 6, and attributes $\mathrm{BP}(\mathrm P^=_{\mathbb R})\subseteq\mathrm{BPP}$ to Koiran); ABKPM does not mention $\mathrm{NP}_{\mathbb C}$ either.
So the file's label "elementary; assembled from the above" plus the pointer to Bürgisser 2026 is accurate. It should say "known observation (Bürgisser 2026 §1.3)" rather than read as a derivation, and the map's tag "= CKKLW95 + …" should drop CKKLW, which the written proof does not use.

Verdict: NO GAP FOUND IN CHECKS {steps 1–4, constants, error type}; remaining risk: the elimination of constants [BCSS96, Koiran97] is taken on the authority of ABKPM and Bürgisser 2026, primaries not read.

## F2-e. Fournier–Koiran 2000

Verified: partially (Springer page for LNCS 1853, pp. 832–843): "all NP problems over the reals with addition and order can be solved in polynomial time with the help of a boolean NP oracle. As a consequence, the 'P = NP?' question over the reals with addition and order is equivalent to the classical question."
The theorem numbers (Thm 1, Cor 1, Thm 3) and the constant-free / with-constants split ($\mathrm P=\mathrm{NP}$ vs $\mathrm{P/poly}=\mathrm{NP/poly}$) were **not** re-read (author PDF and HAL unreachable). The STOC 1998 statements likewise.
Verdict: NO GAP FOUND IN CHECKS {abstract}; UNPROVED DEPENDENCY (unverified today) for numbering and for the precise uniform/nonuniform split.

## F2-f. Koiran–Perifel

*Interpolation in Valiant's theory* (arXiv:0710.0360). Verified: yes for content, **no for numbering** (ar5iv).
Found: Lemma 2 ($\mathrm{VP}^0=\mathrm{VNP}^0\Rightarrow\mathrm{CH/poly}=\mathrm{P/poly}$) as cited.
Theorem 3 in the arXiv text: "$\mathrm{VP}^0=\mathrm{VNP}^0$ implies $\mathrm{VP}^0_{nb}=\mathrm{VNP}^0_{nb}$ and $\mathrm{VP}^0_{nb}=\mathrm{V\Pi P}^0$" — the file attributes the $nb$ statement to Theorem 5 and gives Theorem 3 a different content ("CH/poly at integer points"), which was not found.
Theorem 5 in the arXiv text is the $\mathrm{NP}(K,+,-,=)\subseteq\mathrm P(K,+,-,\times,=)$ statement (char. $0$, nonuniform, no GRH) — the file calls it Theorem 7.
Theorem 7 in the arXiv text: a negative answer to (*) implies $\tau(\mathrm{PER}_n)$ not polynomially bounded — the file calls it Theorem 8; no Theorem 8 was found.
Verdict: MISQUOTED (theorem numbers, and the stated content of "Theorem 3"), relative to the arXiv version; the journal numbering may differ and was not checked.
Also MISQUOTED in §4: "the transfer $\mathrm{FP}=\#\mathrm P\Rightarrow\mathrm{VP}=\mathrm{VNP}$ is itself open, *equivalent to* their interpolation question". The paper says only that a positive answer to (*) would give the transfer; no equivalence. §2.3 of the file states this correctly; §4 and the final sentence of §7 overstate it.

*VPSPACE and a transfer theorem over the reals* (arXiv:cs/0610009). Verified: partially (v1 PDF only).
v1 has the transfer theorem as **Theorem 2** and the GRH equivalence as **Proposition 6**, both with the cited content.
v1 Proposition 7 reads "Uniform $\mathrm{VPSPACE}^0$ = uniform $\mathrm{VP}^0_{nb}\Rightarrow\mathrm{PSPACE}=\mathrm P$-uniform NC", which is **not** the file's "Proposition 4: iff ($\mathrm P=\mathrm{PSPACE}$ and uniform $\mathrm{VP}^0_{nb}$ = uniform $\mathrm{VNP}^0_{nb}$)".
The file's numbers (6.1, Prop 3, Prop 4) presumably come from a later version, unreachable today.
The displayed disjunction in §3.4 uses the direction "$\mathrm P=\mathrm{PSPACE}\wedge$ uniform $\mathrm{VP}^0_{nb}=\mathrm{VNP}^0_{nb}\Rightarrow$ uniform $\mathrm{VPSPACE}^0=\mathrm{VP}^0_{nb}$", which is exactly the part I could not confirm.
Verdict: UNPROVED DEPENDENCY at the §3.4 disjunction (rests on "Proposition 4", unverified); transfer theorem and GRH equivalence NO GAP FOUND (v1).

## F2-g. "Verified absence"

Spot-checks. Bürgisser 2024 survey (arXiv:2406.06217): Verified: yes: "It is easy to show that VP=VNP over $\mathbb F_2$ implies P/poly=NP/poly", "if we want to prove P≠NP nonuniformly, we need to show VP≠VNP first"; no arrow from $\mathrm{VP}\ne\mathrm{VNP}$ to a Boolean separation. Mahajan 2013: Verified: yes, none; its only mixed statement is the disjunction "$\mathrm{VP}^0\ne\mathrm{VNP}^0$ or $\mathrm P\ne\mathrm{PSPACE}$" from a hypothesis on $n!$. Bürgisser 2026: yes, none.
An absence claim is not provable by spot-check; three of the four cited sources confirm it, and GCT surveys remain unchecked (as the file admits).
Verdict: NO GAP FOUND IN CHECKS {three surveys}; remaining risk: literature not exhausted; "verified absence" should read "none found in {list}".

## F2-h. $\mathrm P=\mathrm{NP}\Rightarrow\mathrm P=\mathrm{PP}$, and the converse link

Open, correctly stated.
One line: $\mathrm P=\mathrm{NP}$ collapses $\mathrm{PH}$ to $\mathrm P$, but $\mathrm{PP}$ is not known to lie in $\mathrm{PH}$, and Toda's theorem $\mathrm{PH}\subseteq\mathrm P^{\mathrm{PP}}$ bounds $\mathrm{PH}$ by $\mathrm{PP}$, not the reverse.
$\mathrm P=\mathrm{PP}\iff\mathrm{FP}=\#\mathrm P$ is standard and correct.

The open converse link, precisely: "$\mathrm{VP}\ne\mathrm{VNP}\Rightarrow\mathrm P\ne\mathrm{NP}$", i.e. "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{VP}=\mathrm{VNP}$".
The file's "single missing link … decomposes into" two steps needs qualification.
Step 1 is *necessary* in a suitable form: by Cor. 4.12(2), "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{VP}^0(u)=\mathrm{VNP}^0(u)$" implies "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{CH}=\mathrm P$", hence step 1; for $\mathrm{VP}_{\mathbb C}$ under GRH it implies "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{PP}\subseteq\mathrm{NC/poly}$".
Step 2 (interpolation) is *sufficient* given step 1, not shown necessary.
So "decomposes into" should be "would follow from"; INVALID INFERENCE only in the word "single"/"decomposes" (§7 final sentence).
The remark "even granting (2) one gets at best $\mathrm{VP}\ne\mathrm{VNP}\Rightarrow\mathrm P\ne\mathrm{PP}$" is correct.

## File 2 overall

Verdict: **MISQUOTED** (Koiran–Perifel 2011 numbering and "equivalent to (*)"); **UNPROVED DEPENDENCY** at the §3.4 disjunction and for Fournier–Koiran's numbered statements; everything else, including Proposition 3.3, the Bürgisser 2000/2009/2026 statements, and the implication map's direction of arrows: **NO GAP FOUND IN CHECKS** {abstracts and theorem statements at ECCC/arXiv/zbMATH; hand re-derivation of Prop. 3.3, Cor. 1.2, the §2 uniform consequence, §4 steps 1–2}; remaining risk: Bürgisser 2026 is unrefereed; primaries for Shub–Smale 1995, BCSS96/Koiran97 constant elimination, Fournier–Koiran bodies, and the later Koiran–Perifel VPSPACE version were not read.

Recommended status line:
`Status: audited 2026-11-15 (audit/reports/range-avoidance-and-algebraic-audit-2026-11-15.md) — map direction and Prop. 3.3 stand (Prop. 3.3 is a known observation, Bürgisser 2026 §1.3; conclusion strengthens to NP = RP); REQUIRED FIXES: Koiran–Perifel 2011 theorem numbers (arXiv: Lemma 2, Thm 3, Thm 5, Thm 7) and remove "equivalent to (*)"; re-verify Koiran–Perifel VPSPACE "Prop. 4" and Fournier–Koiran Thm 1/Cor 1/Thm 3 at source; "strictly stronger" → "not known to be implied"; "single missing link … decomposes" → "would follow from"; "verified absence" → "none found in {list}".`

---

## Sources fetched in this session

Korten arXiv:2106.00875 (abs, ar5iv); CHR arXiv:2309.12912 (abs, ar5iv); Li arXiv:2310.17762, ECCC TR23-156 rev. 1; GLS ECCC TR25-210 (page, rev. 1 PDF); Vyas–Williams ITCS 2023 PDF (MIT); Aaronson arXiv:cs/0504048; Bürgisser 2000 (zbMATH/MaRDI record Q1978701); Bürgisser ECCC TR06-113; Bürgisser arXiv:2606.25121; Bürgisser arXiv:2406.06217; ABKPM ECCC TR05-037 rev. 1; CKKLW (Bonn PDF); Mahajan arXiv:1307.3863; Koiran–Perifel arXiv:0710.0360 (ar5iv), arXiv:cs/0610009v1; Fournier–Koiran (Springer abstract page).
Not reachable: Wilson 1985, Heller 1986, CHLR journal draft, ScienceDirect, Fournier–Koiran PDFs, later versions of cs/0610009, Shub–Smale 1995.
