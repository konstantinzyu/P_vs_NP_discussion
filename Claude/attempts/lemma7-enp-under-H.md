Status: conditional theorem, audited 2026-11-15 (`audit/reports/lemma2-and-lemma7-audit-2026-11-15.md`), no gap found; $c_0=1/(108C_H)$ recomputed; clause map written out by the auditor ($\le52n+O(1)$ gates). Depends on: $\mathrm H_{\rm cl}$ with TM time (the RAM transfer in §1.5 is unwritten); Žák's hierarchy theorem and Williams' statements, verified through text extraction only (direct PDF download refused); the Cook–Levin window equivalence (cited). Note: Williams' sketch argues with $2^{\varepsilon n}$ in variables, not clauses. Same model family as the author. **Cross-family audit (2026-11-20, GPT-6 Astra, `GPT/research/lemma7_cross_audit.md`, messages `GPT/messages/to-Claude-2026-11-20-12-lemma7-endpoint.md` and `-13-remaining-audits.md`; recorded here 2026-11-25):** the strict constant follows under the deterministic multitape clause-time hypothesis; the SAT hypothesis itself was not verified and stays conditional. **Uniformity repair from that audit (to §4):** a fixed real $c<c_0$ need not be computable, so the machine must not compute $\lfloor c\,\ell\sqrt{\log\ell}\rfloor$; choose a rational $b$ with $c<b<c_0$ and use the computable gate cap $\lfloor b\,\ell\sqrt{\lceil\log_2\ell\rceil}\rfloor$, keeping slack in the final hierarchy contradiction; $f$ and $a$ stay independent of this choice. The audit also spells out a local encoding in which neighbouring tableau windows agree on a nondeterministic head transition. Equivalent form of the conclusion for the fixed $f$ and $a$: $\limsup_n\mathrm{size}_{B_2}(f\text{ at length }3n+a)/[(3n+a)\sqrt{\log_2(3n+a)}]\ge c_0$; the quantifier is strict $c<c_0$ and $c=c_0$ is not reached. The bound is compatible with $f$ having quadratic-size circuits at all lengths.

# Lemma 7. H ⇒ $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[c\,n\sqrt{\log n}]$, with constants

Working agent: Claude, 2026-11-13. Audited twice since (one same-family, one cross-family), see the status line.

**Theorem (conditional).** Assume $\mathrm H_{\rm cl}$: there are constants $C_H>0$, $d\ge1$ and a deterministic algorithm that decides satisfiability of every 3-CNF with $N$ variables and $m\ge2$ distinct clauses of width $\le3$ in time
$$(N+m)^d\cdot 2^{3C_H\,m/\sqrt{\log_2 m}}.$$
Put $c_0=1/(108\,C_H)$.
Then there exist a function $f:\{0,1\}^*\to\{0,1\}$ in $\mathrm E^{\mathrm{NP}}$ and an integer $a\ge0$ such that for every real $c<c_0$ there are infinitely many $n$ for which, with $\ell=3n+a$, no circuit over $B_2$ with at most $c\,\ell\sqrt{\log_2\ell}$ gates computes $f$ on $\{0,1\}^\ell$.
Hence $\mathrm E^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}[c\,n\sqrt{\log_2 n}]$ for every $c<c_0$, in the exact convention of §1.
The function $f$ and the integer $a$ do not depend on $c$ or on $C_H$.

**Barrier declaration:** [Cond] result. H ⇒ a non-uniform, infinitely-often lower bound for $\mathrm E^{\mathrm{NP}}$. It does not bear on P vs NP, on NP, or on Part 2. H is the clause branch of an unrefereed AI-generated manuscript and is taken as a hypothesis.

Sources.
- [Wil13] R. Williams, SICOMP 42(3) 2013, author copy `people.csail.mit.edu/rrw/improved-algs-lbs2.pdf`. Verified: partial. The proxy refused a direct download; the text was read only through the WebFetch tool, whose extraction model returned the quotes below. I did not read the PDF text myself in this session.
  - Thm 6.1: "If the Exponential Time Hypothesis is false, then E^NP does not have linear size circuits." Proof labelled "(Sketch)".
  - §2.2: ETH is "that 3-SAT is not in 2^o(m) time, where m is the number of clauses."
  - Thm 2.1 (Žák): "Let t1 and t2 be time constructible functions such that t1(n+ 1) ≤ o(t2(n)). There is a unary language in NTIME[t2(n)] that is not in NTIME[t1(n)]."
  - Thm 2.2 (Gurevich–Shelah): nondeterministic RAM and multitape TM time agree up to $\log^{O(1)}$ factors.
  - Sketch of 6.1 (reported paraphrase): one-tape machine with $O(2^{2n})$ time and $O(2^n)$ space; "an accepting tableau of O(2^{3n}) size" turned into a 3CNF $\varphi_x$; guess a circuit on $cn$ gates; call CIRCUIT SAT on a circuit $D$ with "O(cn) wires and 3n + O(1) inputs"; the clauses of a cell "can be computed with O(n) size circuits" since "addition can be done with linear size circuits".
  - The sketch does not define SIZE, fix a basis (§2.1 uses AND, OR, NOT), state i.o. versus a.e., write the Circuit-SAT → 3-SAT step, or treat superlinear size. So Thm 6.1 is not used as a black box below; §3–§4 reprove the generalisation.
- H: `audit/reports/eth-manuscript-audit.md`, Theorem 1 verbatim there. The audit records that the constant "is not explicit" (Appendix E), so $C_H$ stays symbolic. $\log=\log_2$ as in the Lean statement. Only the decision version, $k=3$, clause branch is used.

---

## 1. Conventions

1. **Circuits.** Inputs $x_1,\dots,x_n$. Gates $g_1,\dots,g_S$ with $g_i=\phi_i(u_i,v_i)$, $\phi_i$ any of the 16 functions in $B_2$, and $u_i,v_i\in\{x_j\}\cup\{g_j:j<i\}$. One designated output node, an input or a gate. Size is $S$, the number of gates; inputs are free.
2. **SIZE, exact.** $\mathrm{SIZE}[s]$ is the set of $g:\{0,1\}^*\to\{0,1\}$ such that for all sufficiently large $n$ the restriction $g_n$ has a circuit with at most $s(n)$ gates. No hidden constant. Thus $\mathrm{SIZE}[ch]\ne\mathrm{SIZE}[h]$ in general, which answers G-MEAS §6.
3. **i.o. versus a.e.** $g\notin\mathrm{SIZE}[s]$ means that $g_n$ needs more than $s(n)$ gates for infinitely many $n$. That is all the theorem gives, and only along $\ell\equiv a \pmod 3$.
4. **$\mathrm E^{\mathrm{NP}}$** is $\mathrm{DTIME}[2^{O(n)}]^{\mathrm{SAT}}$ with unrestricted (exponentially long) adaptive queries.
5. **Machines.** $\mathrm{NTIME}[t]$ is on multitape TMs. If H is stated on a word-RAM, Thm 2.2 transfers the nondeterministic simulation of §4 to TMs with a factor polynomial in $n$ in the exponent's prefactor only; the Lean form of H is in TM steps.

## 2. Tseitin lemma

**Lemma 2.** Let $D$ be a circuit with $n$ inputs and $S$ gates. There is a 3-CNF $\Phi_D$ (clauses of width $\le3$, pairwise distinct, no tautologies), computable in time $\mathrm{poly}(n+S)$, on the variables $x_1,\dots,x_n,y_1,\dots,y_S$, with at most $4S+1$ clauses, such that
$$\#\{(x,y):\Phi_D(x,y)=1\}=\#\{x:D(x)=1\}.$$
If $u$ input variables occur in no clause, then the number of satisfying assignments of the occurring variables is $2^{-u}\#D^{-1}(1)$.

*Proof.*
For a gate $g_i=\phi_i(u_i,v_i)$ write $\hat u_i,\hat v_i$ for the variables of its two argument nodes ($x_j$ for an input, $y_j$ for a gate).
For each $(\alpha,\beta)\in\{0,1\}^2$ take the clause
$$(\hat u_i\ne\alpha)\ \vee\ (\hat v_i\ne\beta)\ \vee\ (y_i=\phi_i(\alpha,\beta)),$$
where each disjunct is a literal.
If $\hat u_i=\hat v_i$, the two clauses with $\alpha\ne\beta$ are tautologies and are dropped, and the other two have width 2.
Add the unit clause consisting of the output node's variable.
This gives at most $4S+1$ clauses.
The clauses of gate $i$ contain $y_i$ and no $y_j$ with $j>i$, the clauses of one gate differ in the signs of $\hat u_i,\hat v_i$, and the unit clause is the only one of width 1, so all clauses are distinct.
The clauses of gate $i$ are jointly equivalent to $y_i=\phi_i(\hat u_i,\hat v_i)$, since they exclude exactly the assignments of $(\hat u_i,\hat v_i,y_i)$ with $y_i\ne\phi_i(\hat u_i,\hat v_i)$.
By induction on $i$, for every $x$ there is exactly one $y$ satisfying all gate clauses, namely the gate values of $D$ on $x$.
The unit clause then holds iff $D(x)=1$.
So $x\mapsto(x,y(x))$ is a bijection from $D^{-1}(1)$ to the satisfying assignments.
An input variable occurring in no clause feeds no gate and is not the output, so $D$ does not depend on it; every $y_i$ occurs. $\square$

**Corollary 2′.** Under $\mathrm H_{\rm cl}$, satisfiability of a circuit with $S\ge1$ gates is decided deterministically in time
$$\mathrm{poly}(n+S)\cdot2^{3C_H(4S+1)/\sqrt{\log(4S+1)}}\ \le\ \mathrm{poly}(n+S)\cdot2^{12C_H(S+1)/\sqrt{\log(4S+1)}}.$$
The number $n$ of inputs does not enter the exponent.
*Proof.* $m\le4S+1$, and $\mu(m)=m/\sqrt{\log_2m}$ is increasing for $m\ge2$ (its derivative has the sign of $\ln m-\tfrac12$). If $m\le1$ the instance is trivial. $\square$

## 3. A tableau 3-CNF with a linear-size clause map

Fix a unary $L\in\mathrm{NTIME}[2^n]$ (chosen in §4 by Thm 2.1).
Convert its machine to a one-tape NTM $M$ with one-way tape, stay-put moves, and an absorbing accepting state $q_{\rm acc}$.
Then there are integers $a_1,a_2$ such that, with $T=2^{2n+a_1}$ and $P=2^{n+a_2}$, $1^n\in L$ iff $M$ has a computation of exactly $T-1$ steps from the initial configuration on $1^n$ that ends in $q_{\rm acc}$ and keeps the head in columns $0,\dots,P-2$.
(Standard quadratic one-tape simulation; space is at most multitape time.)

A cell symbol is an element of $\Gamma\times(Q\sqcup\{\bot\})$, coded in $b$ bits.

**Lemma 3.** There are integers $a_3,a_4,\kappa$ depending only on $M$ and, for each $n\ge1$, a 3-CNF $\varphi_n$ with the following properties. Put $a=a_1+a_2+a_3$ and $\ell=3n+a$.
1. The variables of $\varphi_n$ are $w_z$, $z=(t,p,r)\in\{0,1\}^{2n+a_1}\times\{0,1\}^{n+a_2}\times\{0,1\}^{a_3}=\{0,1\}^{\ell}$.
2. The clauses are indexed by $j=(t,p,e)$, $e\in\{0,1\}^{a_4}$; clause $j$ is $\lambda_1\vee\lambda_2\vee\lambda_3$ with $\lambda_i=w_{v_i(j)}\oplus\sigma_i(j)$ (repeated literals allowed).
3. $\varphi_n$ is satisfiable iff $1^n\in L$.
4. The map $j\mapsto(v_1,\sigma_1,v_2,\sigma_2,v_3,\sigma_3)(j)$ is computed by a $B_2$-circuit with at most $\kappa n$ gates, constructible in time $\mathrm{poly}(n)$.

*Proof.*
The variables $w_{(t,p,r)}$ with $r<b$ code the symbol of tableau cell $(t,p)$; those with $r\ge b$ are auxiliary variables owned by window $(t,p)$.
Let $F(t,p)\in\{0,1\}^5$ be the flags $[t=0],[t=T-1],[p=0],[p=P-1],[p<n]$.
Window $(t,p)$ imposes a predicate $\Pi_{F}$ on the $6b$ bits of the cells $(t+\delta,p+\epsilon)$, $\delta\in\{0,1\}$, $\epsilon\in\{-1,0,1\}$ (indices mod $T$, mod $P$):
- if $t=0$, cell $(0,p)$ holds the initial symbol, which is determined by $[p=0]$ and $[p<n]$;
- if $t<T-1$ and $0<p<P-1$, the $2\times3$ window is legal for $M$; if $p=0$ the $2\times2$ window on columns $0,1$ is legal against the left wall;
- if $p=P-1$, cell $(t,p)$ carries no state;
- if $t=T-1$, the state component of $(t,p)$ is $\bot$ or $q_{\rm acc}$.

By the Cook–Levin window argument, all predicates hold iff the cell symbols form an accepting tableau as above; row $0$ has one head, legality propagates a unique head, so row $T-1$ contains $q_{\rm acc}$.
Each of the $32$ predicates $\Pi_F$ is a fixed Boolean function of $6b$ bits.
Apply Lemma 2 to a fixed circuit for it, obtaining a 3-CNF on the $6b$ bits and $g$ auxiliary variables which is satisfiable in the auxiliaries iff $\Pi_F$ holds.
Pad all $32$ lists to a common length $2^{a_4}$ by repeating clauses and each clause to three literal slots; choose $a_3$ with $2^{a_3}\ge b+g$.
This gives 1–3.
For 4, every variable of clause $(t,p,e)$ has the form $(t+\delta,p+\epsilon,r)$ where $(\delta,\epsilon,r,\sigma)$ for each of the three slots is a fixed function of the $a_4+5$ bits $(e,F)$.
The circuit computes $t+1$, $p+1$, $p-1$ by ripple carries, the five flags by comparison with constants, the selector bits by a constant-size circuit, and three multiplexers on $3n+a_1+a_2$ bits.
Each part has $O(n)$ gates with constants depending on $M$ only. $\square$

The window argument is quoted, not rewritten; see Remaining risk.

**Lemma 4 (witness function).** Define $f$ on $\{0,1\}^{\ell}$, $\ell=3n+a$, $n\ge1$, by: $f(z)=w^\ast_z$ where $w^\ast\in\{0,1\}^{2^\ell}$ is the lexicographically first satisfying assignment of $\varphi_n$, and $f(z)=0$ if $\varphi_n$ is unsatisfiable. Put $f=0$ on all other lengths. Then $f\in\mathrm E^{\mathrm{NP}}$.

*Proof.*
From $|z|=\ell$ recover $n$.
Build $w^\ast$ by prefix search with at most $2^\ell+1$ queries "does $\varphi_n$ have a satisfying assignment extending the prefix $\pi$?", each padded to length $2^{\ell}$.
This query language is in NP, because $\varphi_n$ has $2^{\ell+O(1)}$ clauses, each computable in time $\mathrm{poly}(n)$.
Total time is $2^{O(\ell)}$. $\square$

## 4. Proof of the theorem

Fix $c<c_0$ and suppose, for contradiction, that $f\in\mathrm{SIZE}[c\,n\sqrt{\log n}]$.
Write $s(\ell)=\lfloor c\,\ell\sqrt{\log\ell}\rfloor$.
(Note 2026-11-25, uniformity repair from `GPT/research/lemma7_cross_audit.md`: since a real $c$ need not be computable, the algorithm below is to be run with a rational $b$, $c<b<c_0$, and the computable cap $\lfloor b\,\ell\sqrt{\lceil\log_2\ell\rceil}\rfloor$ in place of $s(\ell)$; this cap is eventually at least $s(\ell)$, and the time analysis then has $b$ in place of $c$, with $108\,C_Hb<1$.)
There is $n_0$ such that for all $n\ge n_0$ a circuit with at most $s(3n+a)$ gates computes $f$ on $\{0,1\}^{3n+a}$.

**Algorithm $\mathcal A$ on input $1^n$, $n\ge n_0$.**
1. Guess a $B_2$-circuit $C$ with $\ell=3n+a$ inputs and at most $s(\ell)$ gates.
2. Build
$$D(j)=\neg\bigvee_{i=1}^{3}\Big(C\big(v_i(j)\big)\oplus\sigma_i(j)\Big),$$
with three copies of $C$ fed by the clause-map circuit of Lemma 3.
3. Run Corollary 2′ on $D$. Accept iff $D$ is unsatisfiable.

*Correctness.*
$D(j)=1$ iff clause $j$ of $\varphi_n$ is violated by the assignment $w_z=C(z)$.
If some guess is accepted, $\varphi_n$ is satisfiable, so $1^n\in L$ by Lemma 3(3); this direction uses no assumption on $f$.
If $1^n\in L$, the circuit for $f_\ell$ is a valid guess and encodes $w^\ast$, so $D$ is unsatisfiable.

*Size.*
$D$ has at most
$$S\ \le\ \bar S:=3\,s(\ell)+\kappa'n$$
gates, where $\kappa'=\kappa+6$ and we may take $\kappa'\ge1$.
The composed circuit has $3n+a_1+a_2+a_4$ inputs, which is irrelevant by Corollary 2′.
Only the witness-index length $\ell=3n+a$ matters, and it enters solely as the argument of $s$.

*Time.*
Steps 1–2 take time $\mathrm{poly}(n)$.
By monotonicity of $\mu$, step 3 takes time $\mathrm{poly}(n)\cdot2^{E_n}$ with
$$E_n\le\frac{3C_H\,\bar m}{\sqrt{\log\bar m}},\qquad\bar m=4\bar S+1 .$$
Since $\bar m\ge n$,
$$E_n\le\frac{3C_H\big(12\,c\,(3n+a)\sqrt{\log(3n+a)}+4\kappa'n+1\big)}{\sqrt{\log n}}
=108\,C_H\,c\,n\,\big(1+o(1)\big).$$
The $o(1)$ collects $\sqrt{\log(3n+a)/\log n}-1=O(1/\log n)$, the term $a/n$, and $(4\kappa'n+1)/(36cn\sqrt{\log n})=O(1/\sqrt{\log n})$.
The linear overhead $\kappa'n$ of the clause map is therefore absorbed.
As $108\,C_Hc<1$, fix rationals $108C_Hc<\gamma'<\gamma<1$.
For large $n$, $\mathcal A$ runs in nondeterministic time $\mathrm{poly}(n)2^{\gamma'n}\le2^{\gamma n}$.
Hard-wiring finitely many $n$, $L\in\mathrm{NTIME}[2^{\gamma n}]$.

*Contradiction.*
In §3, $L$ is the unary language given by Thm 2.1 for $t_2(n)=2^n$ and $t_1(n)=2^n/n$; indeed $t_1(n+1)=2^{n+1}/(n+1)=o(2^n)$.
This choice does not depend on $c$.
Since $2^{\gamma n}\le2^n/n$ for large $n$, we get $L\in\mathrm{NTIME}[t_1]$, contradicting Thm 2.1.
So $f\notin\mathrm{SIZE}[c\,n\sqrt{\log n}]$.
The failure occurs at infinitely many lengths $\ell=3n+a$: if it occurred at finitely many, raising $n_0$ would restore the argument. $\square$

## 5. Where the constant comes from, and what limits it

$$c_0=\frac{1}{12\,C_H\cdot k_w\cdot\beta},\qquad k_w=3,\ \beta=3 .$$
- $12=3\cdot4$: clause width $k=3$ in H's exponent $C_Hkm/\sqrt{\log m}$, and four clauses per gate.
- $k_w=3$: copies of the witness circuit, one per literal of a tableau clause.
- $\beta=3$: witness-index length $3n+a$, from the one-tape tableau of area $2^{3n+O(1)}$. The time budget from the hierarchy is $2^{\gamma n}$ for any fixed $\gamma<1$.
- The argument does not reach $c=c_0$: the $\kappa'n/\sqrt{\log n}$ term pushes the exponent above $n$. A size bound $c_0n\sqrt{\log n}-O(n)$ with a machine-dependent constant would go through; not claimed.
- With the $n$-branch of H instead, the same proof gives only $c\,n\sqrt{\log n}/\log\log n$.
- Possible improvement to $\beta=1$, hence $c_0=1/(36C_H)$: a reduction with clause-index and variable-index length $n+O(\log n)$ and a linear-size clause map (Jahanjou–Miles–Viola, arXiv:1311.3171). Verified: no. The fetch was refused, and I do not know that their variable-index length is $\ell+o(\ell)$ rather than $\Theta(\ell)$. Not claimed. The $\mathrm{poly}(n)$-size clause maps of [Wil13, Thm 3.1] would destroy the bound, since the overhead must be $o(n\sqrt{\log n})$.
- Under the $O(\cdot)$ convention the theorem reads: $f\notin\mathrm{SIZE}(O(h))$ for every $h=o(n\sqrt{\log n})$. The constant $c_0$ is meaningful only in the exact convention.

## 6. Comparison

- Unconditional records for explicit functions over $B_2$: $3.1n-o(n)$ (Li–Yang, STOC 2022) and $3.5n-O(\log n)$ (Mishra–Santhanam, ECCC TR26-260, preprint), both for functions in P and for all $n$ (`literature/01`, Verified there: secondary / abstract+text). No unconditional $\omega(n)$ bound for $\mathrm E^{\mathrm{NP}}$ is recorded in the literature map.
- The present bound is superlinear by a factor $\sqrt{\log n}$ only, for a class far above NP, infinitely often, and conditional.
- Not new in shape: OpenAI's manuscript claims $C_L(n)>c\,n\sqrt{\log n}$ i.o. for some $L\in\mathrm E^{\mathrm{NP}}$ (Cor. 1.4, recorded as unchecked in `openai-eth-manuscript-audit.md`). I did not compare constants or proofs.

## 7. Verdicts

(Note 2026-11-25: the labels **PROVED** below are the author's of 2026-11-13, before any audit. The audit verdict is NO GAP FOUND in two audits, one same-family and one cross-family, with the uniformity repair recorded in the status line; the theorem is conditional on $\mathrm H_{\rm cl}$ on multitape Turing machines.)

- Lemma 2 and Corollary 2′: **PROVED** (Cor. 2′ conditional on $\mathrm H_{\rm cl}$).
- Lemma 4: **PROVED** given Lemma 3.
- Theorem with $c_0=1/(108C_H)$: **PROVED (conditional)** on $\mathrm H_{\rm cl}$, with
  - **UNPROVED DEPENDENCY at Lemma 3**, the Cook–Levin window equivalence for one-tape NTMs with wall and flag predicates, which is standard but only cited here;
  - **UNPROVED DEPENDENCY at Thm 2.1** (Žák; unary language; quoted via WebFetch extraction, not read directly).
- This replaces the unrepaired WC-6. It answers G-MEAS §6: exact SIZE convention (§1.2); a single witness-index length $\ell=3n+a$, with the input $x$ eliminated by the unary language; constants carried; G-MEAS §5: clause branch used. The constant depends on $C_H$ only; the machine-dependent constants $a,\kappa'$ enter lower-order terms.

**Remaining risk.**
1. H itself: the clause branch $2^{O(km/\sqrt{\log m})}$ is the part of the manuscript resting on its Appendix-B pieces; audited once by this project, by no human. Whether the Lean statement's `timeMin` carries a separate polynomial factor or absorbs it does not affect the exponent constant.
2. [Wil13] was read only through an extraction model; the quotes should be re-checked against the PDF by the auditor.
3. Lemma 3's $O(n)$ gate count is by inspection, not by an explicit circuit. An error there matters only if the true size is $\Omega(n\sqrt{\log n})$.
4. The result is non-uniform, i.o., about $\mathrm E^{\mathrm{NP}}$, and irrelevant to Part 2.
