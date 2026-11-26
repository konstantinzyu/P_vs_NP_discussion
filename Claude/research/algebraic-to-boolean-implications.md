# Algebraic complexity → Boolean P vs NP: the proved implication map

Status: unaudited (no audit of any kind as of 2026-11-13; the verdict lines in this file are self-declared, not audit outcomes).

State as of 2026-11-02. Companion to `Claude/literature/04-algebraic-gct-hardness-vs-randomness-lifting.md` (sections A, B, F.1, F.2).
Every citation carries a "Verified" note: *yes (fetched)* means the statement was read today at the linked page; *secondary* means it was read today in a reliable secondary source that quotes it; *lit-04* means it is taken from literature file 04 with that file's verification status; *standard* means textbook material not re-fetched.

Target of the whole exercise (Part 2 of the project): "SAT is / is not decidable in deterministic time $O(n^k)$", i.e. $\mathrm P=\mathrm{NP}$ or $\mathrm P\ne\mathrm{NP}$ in the uniform Boolean sense.

## 0. Notation

- $\mathrm{VP}_k,\mathrm{VNP}_k$: Valiant's nonuniform classes over a field $k$; $\mathrm{VP}^0,\mathrm{VNP}^0$: constant-free versions (constants in $\{-1,0,1\}$); $\mathrm{VP}^0(u)$: additionally the circuit family is computable in polynomial time by a Turing machine (Bürgisser 2026, Def.; verified yes, fetched); $\mathrm{VP}_{nb}$: degree unbounded; $\overline{\mathrm{VP}}$: closure (border).
- $\mathrm P_{\mathbb C},\mathrm{NP}_{\mathbb C},\mathrm P_{\mathbb R},\mathrm{NP}_{\mathbb R},\mathrm{PAR}_{\mathbb R}$: BSS classes; superscript $0$ = constant-free (only $0,1$); $(nu)$ = nonuniform circuit version; $\mathbb R_{ovs}$ = reals with $+,-,<$ only (additive model).
- Boolean part: $\mathrm{BP}(\mathcal C)=\{L\cap\{0,1\}^*: L\in\mathcal C\}$ (CKKLW 1995, Sect. 7; verified yes, fetched).
- $\tau(n)$: minimal length of a straight-line program building $n\in\mathbb N$ from $1$ with $+,-,\times$; a sequence $(a_n)$ is *hard to compute* iff $\tau(a_n)$ is not $(\log n)^{O(1)}$ (Bürgisser 2009, Sect. 1; verified yes, fetched).
- $\tau$-conjecture (Shub–Smale): the number of integer roots of $f\in\mathbb Z[X]$ is at most $(\tau(f)+1)^c$ for an absolute $c$ (Grenet's slides quote "$\le\mathrm{poly}(\tau(f))$"; verified secondary).
- Shub–Smale hypothesis: for every nonzero integer sequence $(m_n)$, $(m_n\cdot n!)$ is hard to compute (Alekseev–Grigoriev–Hirsch–Tzameret, arXiv:1911.06738, Sect. 2.3; verified secondary).

## 1. The Bürgisser transfer: algebraic collapse ⇒ Boolean collapse

**Theorem 1.1 (Bürgisser, "Cook's versus Valiant's hypothesis", TCS 235 (2000) 71–88).**
Abstract, quoted: "We identify the Boolean parts of Valiant's algebraic complexity classes $\mathrm{VP}_k$ and $\mathrm{VNP}_k$ as familiar nonuniform complexity classes. As a consequence, we obtain rather strong evidence for Valiant's hypothesis: if it were wrong, then the nonuniform versions of NC and PH would be equal. In particular, the polynomial hierarchy would collapse to the second level. We show this for fields of characteristic zero and finite fields; in the first case we assume a generalized Riemann hypothesis. The crucial step in our proof is the elimination of constants in $k$, which relies on a recent method proposed by Koiran."
Verified: yes (fetched, [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397599001838)).

So the exact proved statement is

$$\mathrm{VP}_k=\mathrm{VNP}_k\ \Longrightarrow\ \mathrm{NC}/\mathrm{poly}=\mathrm P/\mathrm{poly}=\mathrm{NP}/\mathrm{poly}=\mathrm{PH}/\mathrm{poly}\quad(k\text{ finite, unconditionally};\ \operatorname{char}k=0\text{ under GRH}).$$

Finer form (Boolean parts). Over characteristic $0$ under GRH, $\mathrm{BoolPart}(\mathrm{VP})$ has nonuniform multi-output $\mathrm{NC}^3$ circuits (Mahajan, arXiv:1307.3863, Sect. 3 item 5; verified yes, fetched); over finite fields the depth is $\mathrm{NC}^2$ by VSBR depth reduction of the arithmetic circuit followed by Boolean simulation of $\mathbb F_q$-arithmetic (standard; the exponent 2 is my reconstruction, not re-fetched). The lower half is $\mathrm{BoolPart}(\mathrm{VNP}_k)\supseteq \mathrm{Mod}_p\mathrm P/\mathrm{poly}$ for $\operatorname{char}k=p$ and $\supseteq\mathrm{PP}/\mathrm{poly}$ in characteristic $0$ (completeness of permanent / Hamiltonian cycle polynomial); Toda's theorem then gives $\mathrm{PH}/\mathrm{poly}\subseteq$ these classes (standard). Bürgisser 2009 quotes the characteristic-0 consequence as "$\mathrm{PP}\subseteq\mathrm{NC}/\mathrm{poly}\subseteq\mathrm{PP}/\mathrm{poly}$, assuming GRH" (proof of Cor. 4.2; verified yes, fetched).

**What GRH does.** Only the elimination of complex constants: a circuit over $\mathbb C$ with transcendental or algebraic constants is replaced, on Boolean inputs, by a circuit over a finite field $\mathbb F_p$ with a short advice; the existence of a *small* prime $p$ for which the reduction is faithful comes from Koiran's effective-Chebotarev argument. Koiran, "Hilbert's Nullstellensatz is in the polynomial hierarchy", J. Complexity 12 (1996): "if the Generalized Riemann Hypothesis is true, the problem of deciding whether a system of polynomial equations in several complex variables has a solution is in the second level of the polynomial hierarchy (in fact, this problem is in $\mathrm{RP}^{\mathrm{NP}}$). The best previous bound was PSPACE"; GRH enters "through an effective version of the Chebotarev density theorem" (Lagarias–Odlyzko). Verified: yes (fetched, [pdf](https://cs.uwaterloo.ca/~r5olivei/courses/2025-spring-cs860/K96-HN-PH.pdf)).
The constant-free direction needs no GRH: Bürgisser 2026 (arXiv:2606.25121) states "it is easy to see that $\#\mathrm P\not\subseteq\mathrm P/\mathrm{poly}$ implies $\mathrm{VP}^0\ne\mathrm{VNP}^0$", and "In [Bür00b] it was shown that $\#\mathrm P\not\subseteq\mathrm P/\mathrm{poly}$ implies $\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}$, assuming the Generalized Riemann Hypothesis"; with complex constants "the situation is much less clear". Verified: yes (fetched).
Over $\mathbb F_2$: "VP=VNP over $\mathbb F_2$ implies P/poly=NP/poly ... The reason is that computations with polynomials can be efficiently simulated by Boolean circuits" (Bürgisser 2024 survey arXiv:2406.06217; verified yes, fetched).

**Corollary 1.2 (contrapositives; the only Boolean→algebraic arrows).**
- $\mathrm{NP}\not\subseteq\mathrm P/\mathrm{poly}$ (indeed already $\mathrm{PP}\not\subseteq\mathrm P/\mathrm{poly}$, or $\mathrm{NC}/\mathrm{poly}\ne\mathrm{PH}/\mathrm{poly}$) $\Rightarrow\ \mathrm{VP}_{\mathbb F_q}\ne\mathrm{VNP}_{\mathbb F_q}$ for every $q$, and $\Rightarrow\mathrm{VP}^0\ne\mathrm{VNP}^0$; under GRH also $\Rightarrow\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}$.
- Uniform P ≠ NP by itself gives nothing here, because all conclusions of Theorem 1.1 are nonuniform; one must first pass to $\mathrm{NP}\not\subseteq\mathrm P/\mathrm{poly}$, which is strictly stronger than $\mathrm P\ne\mathrm{NP}$ and open.

## 2. Constant-free and uniform variants (no GRH), counting hierarchy

**Theorem 2.1 (Bürgisser, "On defining integers and proving arithmetic circuit lower bounds", Comput. Complexity 18 (2009), ECCC TR06-113).** Lemma 2.12: $\tau(\mathrm{Per}_n)=n^{O(1)}$ implies $\mathrm{PP}\subseteq\mathrm P/\mathrm{poly}$ (proof: use a prime $p_n$ with $n!<p_n<2^{n^{O(1)}}$ as advice, evaluate the constant-free circuit over $\mathbb F_{p_n}$ on a $0/1$ matrix). Theorem 1.1: each of (1) $(n!)$ hard to compute, (2) the $\tau$-conjecture, (3) Taylor approximations of $\exp$ hard, (4) $G^{(r)}_n$ hard for fixed $r<0$, implies $\tau(\mathrm{Per}_n)\ne n^{O(1)}$, i.e. $\mathrm{Per}\notin\mathrm{VP}^0$. Verified: yes (fetched, [ECCC](https://eccc.weizmann.ac.il/report/2006/113/download)).
Note the conclusion is constant-free; "$\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}\Rightarrow\mathrm{VP}^0\ne\mathrm{VNP}^0$ is trivial, but the converse is unclear" (Bürgisser 2026; verified yes).

**Theorem 2.2 (Koiran, "Valiant's model and the cost of computing integers", Comput. Complexity 13 (2004), ECCC TR04-003).** Abstract: if $(\lfloor 2^n\ln 2\rfloor)$ is not easy to compute then the permanent has superpolynomial arithmetic circuit size; if $(n!)$ is not easy then "a superpolynomial lower bound for the permanent or separate P from PSPACE". Verified: yes (fetched, [ECCC](https://eccc.weizmann.ac.il/report/2004/003)). No statement about $\mathrm P_{\mathbb C}$ vs $\mathrm{NP}_{\mathbb C}$ occurs in it; Theorem 2.1(1) removes the "or $\mathrm P\ne\mathrm{PSPACE}$".

**Theorem 2.3 (Koiran–Perifel, "Interpolation in Valiant's theory", Comput. Complexity 20 (2011), arXiv:0710.0360).** Lemma 2: $\mathrm{VP}^0=\mathrm{VNP}^0\Rightarrow\mathrm{CH}/\mathrm{poly}=\mathrm P/\mathrm{poly}$. Theorem 3: if $\mathrm{VP}^0=\mathrm{VNP}^0$ then every family evaluable in $\mathrm{CH}/\mathrm{poly}$ at integer points is in $\mathrm{VP}^0_{nb}$. Theorem 5: $\mathrm{VP}^0=\mathrm{VNP}^0\Rightarrow\mathrm{VP}^0_{nb}=\mathrm{VNP}^0_{nb}$. Theorem 7: for $K$ of characteristic $0$, $\mathrm{VP}^0=\mathrm{VNP}^0\Rightarrow\mathrm{NP}(K,+,-,=)\subseteq\mathrm P(K,+,-,\times,=)$ (nonuniform classes, no GRH). Theorem 8: a negative answer to the interpolation question (*) implies $\mathrm{VP}^0\ne\mathrm{VNP}^0$; a positive answer would give the transfer $\mathrm{FP}=\#\mathrm P\Rightarrow\mathrm{VP}=\mathrm{VNP}$. Verified: yes (fetched).

**Theorem 2.4 [Cond on an unrefereed 2026 preprint; tag [T] only once refereed] (Bürgisser, "Intractability of Hilbert's Nullstellensatz implies algebraic hardness of permanent", arXiv:2606.25121, dated 2026-06-25; preprint, not peer reviewed).** Theorem 1.1: $\mathrm P^0_{\mathbb C}(nu)\ne\mathrm{NP}^0_{\mathbb C}(nu)\Rightarrow\mathrm{VP}^0\ne\mathrm{VNP}^0$, and $\mathrm P^0_{\mathbb C}\ne\mathrm{NP}^0_{\mathbb C}\Rightarrow\mathrm{VP}^0(u)\ne\mathrm{VNP}^0(u)$; no GRH. Corollary 4.12: $\mathrm{VP}^0=\mathrm{VNP}^0\Rightarrow\mathrm{CH}\subseteq\mathrm P/\mathrm{poly}$; $\mathrm{VP}^0(u)=\mathrm{VNP}^0(u)\Rightarrow\mathrm{CH}=\mathrm P$. Also quoted there: $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}\iff\mathrm P^0_{\mathbb C}\ne\mathrm{NP}^0_{\mathbb C}$ (elimination of constants, [BCSS96, Koi97]); and "the conjecture $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$ is implied by $\mathrm{NP}\not\subseteq\mathrm{BPP}$ in the Turing model" [CKK+95, ABKPM09 Prop. 2.1]. Conjecture 1.1 (open): $\mathrm{VNP}_{\mathbb C}\not\subseteq\overline{\mathrm{VP}}_{\mathbb C}\Rightarrow\mathrm P_{\mathbb C}(nu)\ne\mathrm{NP}_{\mathbb C}(nu)$. Verified: yes (fetched).

Consequence for uniform classes: $\mathrm{VP}^0(u)=\mathrm{VNP}^0(u)\Rightarrow\mathrm{CH}=\mathrm P\Rightarrow\mathrm P=\mathrm{PP}=\mathrm{NP}$. Hence

$$\mathrm P\ne\mathrm{NP}\ \Longrightarrow\ \mathrm{VP}^0(u)\ne\mathrm{VNP}^0(u),\qquad \mathrm P\ne\mathrm{PP}\ \Longrightarrow\ \mathrm{VP}^0(u)\ne\mathrm{VNP}^0(u).$$

This is the only place where the *uniform* Boolean conjecture enters, and again it is the hypothesis, not the conclusion.

## 3. BSS classes

**3.1 Shub–Smale.** Shub–Smale, Duke Math. J. 81 (1995) 47–54: the $\tau$-conjecture implies $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$; the Shub–Smale hypothesis ($m_n n!$ hard) also implies $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$. Verified: secondary only (the Duke page could not be fetched; the statements are quoted in Bürgisser 2009 — "Shub and Smale [20] proved that the τ-conjecture implies $\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$" — and in arXiv:1911.06738 Theorems 2.1–2.2, citing also BCSS98 Thm. 3 p. 127). Combined with Theorem 2.1: $\tau$-conjecture $\Rightarrow\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$ and $\Rightarrow\mathrm{VP}^0\ne\mathrm{VNP}^0$ — both algebraic conclusions, no Boolean one.

**3.2 Boolean parts.** ABKPM, "On the complexity of numerical analysis", SIAM J. Comput. 38 (2009) / ECCC TR05-037: Proposition 2.1 $\mathrm P^{\mathrm{EquSLP}}=\mathrm{BP}(\mathrm P_{\mathbb C})$ (via $\mathrm{BP}(\mathrm P_{\mathbb C})=\mathrm{BP}(\mathrm P^0_{\mathbb C})$, constants eliminated [BCSS96, Koi97]); Schönhage: $\mathrm{EquSLP}\in\mathrm{coRP}$ "using computation modulo a randomly chosen prime"; Cucker–Grigoriev: $\mathrm{BP}(\mathrm P_{\mathbb R})\subseteq\mathrm{PSPACE}/\mathrm{poly}$; Koiran: $\mathrm P/\mathrm{poly}\subseteq\mathrm{BP}(\mathrm P_{\mathbb R})$. Verified: yes (fetched, [ECCC](https://eccc.weizmann.ac.il/report/2005/037/revision/1/download)). CKKLW 1995 attribute $\mathrm{BP}(\mathrm P^=_{\mathbb R})\subseteq\mathrm{BPP}$ and $\mathrm{BP}(\mathrm P_W)=\mathrm P/\mathrm{poly}$ (weak model) to Koiran, FOCS 1993 / NeuroCOLT 94-5, and prove $\mathrm{BP}(\mathcal C^=_{\mathbb R})\subseteq\mathcal C^{\mathrm R}$ for $\mathcal C\in\{\mathrm{BPP},\mathrm{PP},\mathrm{PH},\mathrm{PAR}\}$ (Theorem 12, Cor. 6). Verified: yes (fetched, [pdf](https://theoryx.informatik.uni-bonn.de/marek/publications/coins.pdf)).

**Proposition 3.3 (elementary; assembled from the above).** $\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}\Rightarrow\mathrm{NP}\subseteq\mathrm{BPP}$; hence $\mathrm{NP}\not\subseteq\mathrm{BPP}\Rightarrow\mathrm P_{\mathbb C}\ne\mathrm{NP}_{\mathbb C}$.
*Proof.* $\mathrm{NP}\subseteq\mathrm{BP}(\mathrm{NP}^0_{\mathbb C})$: on input $x\in\{0,1\}^n$ guess $y\in\mathbb C^m$, test $y_i(y_i-1)=0$ by equality tests, evaluate the Boolean verifier arithmetically ($\wedge\mapsto\cdot$, $\neg\mapsto 1-z$), accept iff the result equals $1$; this is a polynomial-time constant-free BSS computation. If $\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}$ then $\mathrm{NP}\subseteq\mathrm{BP}(\mathrm P_{\mathbb C})=\mathrm P^{\mathrm{EquSLP}}\subseteq\mathrm P^{\mathrm{coRP}}\subseteq\mathrm{BPP}$. $\square$
This matches the sentence in Bürgisser 2026 quoted in Theorem 2.4; no GRH is used. By Adleman and Karp–Lipton, $\mathrm{NP}\subseteq\mathrm{BPP}$ gives $\mathrm{NP}\subseteq\mathrm P/\mathrm{poly}$ and $\mathrm{PH}=\Sigma_2^p$ (standard). Koiran's $\mathrm{HN}\in\mathrm{RP}^{\mathrm{NP}}$ under GRH is not needed for this and gives no further Boolean consequence of $\mathrm P_{\mathbb C}=\mathrm{NP}_{\mathbb C}$ that I could verify.
For the full real model nothing comparable is known: $\mathrm P_{\mathbb R}=\mathrm{NP}_{\mathbb R}$ yields only $\mathrm{NP}/\mathrm{poly}\subseteq\mathrm{BP}(\mathrm{NP}_{\mathbb R})=\mathrm{BP}(\mathrm P_{\mathbb R})\subseteq\mathrm{PSPACE}/\mathrm{poly}$, which is trivially true.

**3.4 Koiran–Perifel transfer theorems.** "VPSPACE and a transfer theorem over the reals", STACS 2007 / Comput. Complexity 18 (2009), arXiv:cs/0610009: Theorem 6.1: Uniform $\mathrm{VPSPACE}^0=$ Uniform $\mathrm{VP}^0_{nb}\Rightarrow\mathrm{PAR}^0_{\mathbb R}=\mathrm P^0_{\mathbb R}$ (hence $\mathrm{PAR}_{\mathbb R}=\mathrm P_{\mathbb R}$). Proposition 4: Uniform $\mathrm{VP}^0_{nb}=$ Uniform $\mathrm{VPSPACE}^0$ iff ($\mathrm P=\mathrm{PSPACE}$ and Uniform $\mathrm{VP}^0_{nb}=$ Uniform $\mathrm{VNP}^0_{nb}$). Proposition 3: under GRH, $\mathrm{VP}_{nb}=\mathrm{VPSPACE}$ iff ($\mathrm P/\mathrm{poly}=\mathrm{PSPACE}/\mathrm{poly}$ and $\mathrm{VP}=\mathrm{VNP}$). Verified: yes (fetched, [ar5iv](https://ar5iv.labs.arxiv.org/html/cs/0610009)). Same over $\mathbb C$: arXiv:0706.1477 (verified yes, abstract). Hence the proved BSS→Boolean arrow is only disjunctive:

$$\mathrm P_{\mathbb R}\ne\mathrm{NP}_{\mathbb R}\ \Rightarrow\ \mathrm P_{\mathbb R}\ne\mathrm{PAR}_{\mathbb R}\ \Rightarrow\ \big(\mathrm P\ne\mathrm{PSPACE}\ \vee\ \mathrm{VP}^0_{nb}(u)\ne\mathrm{VNP}^0_{nb}(u)\big).$$

**3.5 Fournier–Koiran: the additive model is *equivalent* to the Boolean problem.** "Lower bounds are not easier over the reals: inside PH", ICALP 2000, LNCS 1853, 832–843: Theorem 1: $\mathrm P^0_{\mathbb R_{ovs}}=\mathrm{NP}^0_{\mathbb R_{ovs}}$ iff $\mathrm P=\mathrm{NP}$; Corollary 1: $\mathrm P_{\mathbb R_{ovs}}=\mathrm{NP}_{\mathbb R_{ovs}}$ iff $\mathrm P/\mathrm{poly}=\mathrm{NP}/\mathrm{poly}$; Theorem 3: $\mathrm{NP}^0_{\mathbb R_{ovs}}\subseteq\mathrm P^0_{\mathbb R_{ovs}}{}^{\mathrm{NP}}$ (Boolean NP oracle). Verified: yes (fetched, [pdf](https://webusers.imj-prg.fr/~herve.fournier/publications/inside-ph.pdf)). "Are lower bounds easier over the reals?", STOC 1998: Proposition 1: if $\mathrm P=\mathrm{PSPACE}$ then real Knapsack is in polynomial time on an additive real Turing machine; Theorem 1: $\mathrm P^0_{\mathbb R_{ovs}}=\mathrm{PAR}^0_{\mathbb R_{ovs}}$ iff $\mathrm P=\mathrm{PSPACE}$ (and with constants iff $\mathrm P/\mathrm{poly}=\mathrm{PSPACE}/\mathrm{poly}$). Verified: yes (fetched, [pdf](https://webusers.imj-prg.fr/~herve.fournier/publications/easier.pdf)).
So the one proved implication of the shape "algebraic separation ⇒ $\mathrm P\ne\mathrm{NP}$" is

$$\mathrm P^0_{\mathbb R_{ovs}}\ne\mathrm{NP}^0_{\mathbb R_{ovs}}\ \Longrightarrow\ \mathrm P\ne\mathrm{NP},$$

and it is an equivalence: the additive BSS model (no multiplication) is not an algebraic problem in any useful sense, since NP over it is solved by a Boolean NP oracle. It gives no leverage. With multiplication (the true BSS model, or Valiant's model) no analogue is known.

## 4. The converse direction: verified absence

Checked: Bürgisser 2000 abstract and the 2024 survey ("if we want to prove P≠NP nonuniformly, we need to show VP≠VNP first" — necessity, never sufficiency); Mahajan 2013 (no statement that VP≠VNP implies any Boolean separation; its only Boolean consequence is the PH collapse from VP=VNP); Bürgisser 2026 (its open Conjecture 1.1 goes only from border-VNP hardness to the *nonuniform BSS* separation, and the paper's Boolean content is all of the form "collapse ⇒ collapse"); Koiran–Perifel 2011 (the Boolean→algebraic transfer $\mathrm{FP}=\#\mathrm P\Rightarrow\mathrm{VP}=\mathrm{VNP}$ is itself open, equivalent to their interpolation question). Verified: yes for all four (fetched). Ikenmeyer/Landsberg GCT surveys were not fetched today; the GCT program's stated target is $\mathrm{VP}_{ws}\ne\mathrm{VNP}$ (lit-04, B.1), not any Boolean class.

**No implication of the form "$\mathrm{VP}_k\ne\mathrm{VNP}_k$ (any $k$, uniform or not, border or not) $\Rightarrow$ a Boolean separation" is known.** The precise obstruction, read off from Koiran–Perifel and Bürgisser 2026, is this. "$\mathrm{VP}\ne\mathrm{VNP}\Rightarrow\mathrm P\ne\mathrm{NP}$" is the contrapositive of "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{VP}=\mathrm{VNP}$", which needs two open steps:

1. $\mathrm P=\mathrm{NP}\Rightarrow\mathrm P=\mathrm{PP}$ (equivalently $\mathrm{FP}=\#\mathrm P$). Open: $\mathrm P=\mathrm{NP}$ gives $\mathrm P=\mathrm{PH}$, and Toda's $\mathrm{PH}\subseteq\mathrm P^{\#\mathrm P}$ runs the wrong way.
2. $\mathrm{FP}=\#\mathrm P\Rightarrow\mathrm{VP}=\mathrm{VNP}$ — "Boolean-evaluable at integer points ⇒ small arithmetic circuit", the interpolation question (*) of Koiran–Perifel 2011, open; they prove only that a negative answer separates $\mathrm{VP}^0$ from $\mathrm{VNP}^0$.

Even granting (2), one gets at best $\mathrm{VP}\ne\mathrm{VNP}\Rightarrow\mathrm P\ne\mathrm{PP}$, which is weaker than $\mathrm P\ne\mathrm{NP}$. Granting both still only reaches the uniform constant-free classes; the step $\mathrm{VP}^0\ne\mathrm{VNP}^0\Rightarrow\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}$ is also open (Bürgisser 2026).

## 5. Lower-bound side (what is actually proved about the algebraic targets)

- $\mathrm{dc}(\mathrm{per}_n)\ge n^2/2$ (Mignon–Ressayre 2004), also for border $\overline{\mathrm{dc}}$ (Landsberg–Manivel–Ressayre 2013); best known in the human literature; an AI-generated cubic claim is unreviewed. (lit-04 A.1–A.3; verified there partial/yes.)
- GCT: occurrence obstructions provably cannot separate $\overline{\mathrm{GL}\cdot\ell^{n-m}\mathrm{per}_m}$ from $\overline{\mathrm{GL}\cdot\det_n}$ for $n\ge m^{25}$ (Bürgisser–Ikenmeyer–Panova, JAMS 2019, Thm 1.4; lit-04 B.2, verified yes). No multiplicity obstruction known.
- Constant depth: Limaye–Srinivasan–Tavenas (FOCS 2021/JACM 2025) superpolynomial bounds for depth $O(1)$ only, with the Bhargav–Dutta–Saxena proof barrier (lit-04 A.4–A.5, verified yes).

Applied to the two Boolean targets:

| Boolean target | Algebraic statement implying it | Status |
|---|---|---|
| $\mathrm{NP}\not\subseteq\mathrm P/\mathrm{poly}$ | none known (all arrows in §1–2 point the other way) | — |
| $\mathrm P\ne\mathrm{NP}$ | none known in Valiant's or the full BSS model; only the additive-model equivalence of §3.5, which is a restatement | — |

And $\mathrm{NP}\not\subseteq\mathrm P/\mathrm{poly}$ is itself only a sufficient condition for $\mathrm P\ne\mathrm{NP}$; nothing algebraic reaches even that.

## 6. Implication map

Arrows: [T] proved (citation), [T-GRH] proved under GRH, [C] open. The three arrows tagged "[T] Bürgisser 2026" below (Thm 1.1, Cor 4.12, and the $\mathrm P^0_{\mathbb C}\ne\mathrm{NP}^0_{\mathbb C}$ arrow) come from an unrefereed preprint (arXiv:2606.25121) and should be read as [T-preprint], not as established theorems in the README sense (ledger ATB-7). $\mathrm{B}$ = Boolean, $\mathrm V$ = Valiant, $\mathrm{BSS}$ = Blum–Shub–Smale.

```
Boolean separations                      Algebraic separations
-------------------                      ---------------------
P ≠ NP  ◀─[T, trivial]─ NP ⊄ P/poly ─[T, trivial]─▶ NC/poly ≠ PH/poly    (note: P ≠ NP ⇒ NP ⊄ P/poly is OPEN)
                        PP ⊄ P/poly  ─[T, trivial]─▶ PP ⊄ NC/poly
   │ [T] Bürgisser 2000 (finite k): VP_k = VNP_k ⇒ NC/poly = PH/poly; contrapositive drawn
   │ [T-GRH] Bürgisser 2000 (char 0): also PP ⊆ NC/poly (quoted in Bürgisser 2009)
   ▼
VP_k ≠ VNP_k  ─[T, trivial]─▶ VP^0 ≠ VNP^0   ◀─[T] Bürgisser 2009 Lem 2.12─ PP ⊄ P/poly
   ▲                              ▲  ▲
   │ [C] converse unclear         │  │ [T] Bürgisser 2009 Thm 1.1: τ-conjecture / n! hard / SS-hypothesis
   │ (Bürgisser 2026)             │  └─[T] Bürgisser 2026 Thm 1.1: P_C^0(nu) ≠ NP_C^0(nu)
   │                              └────[T] Koiran–Perifel 2011 Thm 7 (contrapositive): NP(K,+,−,=) ⊄ P(K,+,−,×,=)
P ≠ NP ─[T]─▶ P ≠ PP ─[T, Bürgisser 2026 Cor 4.12]─▶ VP^0(u) ≠ VNP^0(u) ◀─[T] Bürgisser 2026: P_C^0 ≠ NP_C^0

NP ⊄ BPP ─[T, Prop 3.3 = CKKLW95 + ABKPM09 Prop 2.1 + Schönhage]─▶ P_C ≠ NP_C ◀─[T, Shub–Smale 95]─ τ-conjecture
P_R ≠ NP_R ─[T]─▶ P_R ≠ PAR_R ─[T, Koiran–Perifel 2009 Thm 6.1 + Prop 4]─▶ (P ≠ PSPACE) ∨ (VP^0_nb(u) ≠ VNP^0_nb(u))
P^0_{R,ovs} ≠ NP^0_{R,ovs} ◀═[T, Fournier–Koiran 2000 Thm 1, equivalence]═▶ P ≠ NP      (additive model only)

OPEN [C]:  VP_C ≠ VNP_C  ⇒  P ≠ NP          (missing: P=NP ⇒ P=PP, and FP=#P ⇒ VP=VNP [interpolation (*)])
OPEN [C]:  VP_C ≠ VNP_C  ⇒  NP ⊄ P/poly     (same two gaps, nonuniform form)
OPEN [C]:  P_C ≠ NP_C    ⇒  any Boolean separation
OPEN [C]:  VNP_C ⊄ cl(VP_C) ⇒ P_C(nu) ≠ NP_C(nu)   (Bürgisser 2026 Conj. 1.1)
```

Explicit [C] statement, as requested: **"$\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}\Rightarrow\mathrm P\ne\mathrm{NP}$" is OPEN.** Known partial results: (i) the reverse nonuniform arrow $\mathrm{NP}\not\subseteq\mathrm P/\mathrm{poly}\Rightarrow\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}$ under GRH, and unconditionally for $\mathrm{VP}^0$ and over finite fields (§1); (ii) the reverse uniform arrow $\mathrm P\ne\mathrm{PP}\Rightarrow\mathrm{VP}^0(u)\ne\mathrm{VNP}^0(u)$ (§2); (iii) a negative answer to interpolation (*) would separate $\mathrm{VP}^0$ from $\mathrm{VNP}^0$ but would *not* produce a Boolean separation (§4); (iv) the additive-model equivalence (§3.5), which is not algebraic.

## 7. Verdicts

- Every proved link between algebraic and Boolean complexity runs from a Boolean (non)separation to an algebraic one, or between two algebraic models (Valiant ↔ BSS, Koiran–Perifel 2011, Bürgisser 2026); the single exception is Fournier–Koiran's additive-model equivalence, which has no multiplication and is a reformulation of $\mathrm P$ vs $\mathrm{NP}$, not a route to it.
- Nothing proved about $\mathrm{dc}(\mathrm{per}_n)$, border complexity, GCT obstructions, constant-depth lower bounds, the $\tau$-conjecture, or $\mathrm P_{\mathbb C}$ vs $\mathrm{NP}_{\mathbb C}$ has any consequence for $\mathrm P=\mathrm{NP}$ or $\mathrm P\ne\mathrm{NP}$; a full proof of $\mathrm{VP}_{\mathbb C}\ne\mathrm{VNP}_{\mathbb C}$ would not either.
- In the other direction, $\mathrm P=\mathrm{NP}$ does not even imply $\mathrm{VP}^0(u)=\mathrm{VNP}^0(u)$ by any known argument (needs $\mathrm P=\mathrm{PP}$ and interpolation), so a proof of $\mathrm P=\mathrm{NP}$ would also leave Valiant's hypothesis untouched.
- Final sentence: **No — by no known chain can the algebraic direction resolve Part 2; the single missing link is the transfer "$\mathrm P=\mathrm{NP}\Rightarrow\mathrm{VP}=\mathrm{VNP}$" (contrapositive of the needed arrow), which decomposes into the open steps $\mathrm P=\mathrm{NP}\Rightarrow\mathrm{FP}=\#\mathrm P$ and Koiran–Perifel's interpolation question $\mathrm{FP}=\#\mathrm P\Rightarrow\mathrm{VP}=\mathrm{VNP}$.**
