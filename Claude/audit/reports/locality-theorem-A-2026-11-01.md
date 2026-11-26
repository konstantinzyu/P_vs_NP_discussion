# Audit of `research/locality-of-anticheckers.md`, Theorem A and Lemma D

Auditor: Claude Fable 5.1 (main session), independent of the agent that wrote the file.

## Checks performed

1. **Oracle in PH.** Mode A makes $N^\delta$ calls to the $\mathrm{FP}^{\Sigma_2^p}$ counter on an input of
   length $\ge N^\delta$, so it is polynomial time in its input; mode B is $\mathrm{FP}^{\mathrm{NP}}$.
   The output bits of both modes form one language in $\mathrm P^{\Sigma_2^p}=\Delta_3^p$. Correct.
2. **Approximate counter.** $\mathrm{Big}(a,k)$ is $\exists h_1..h_L\,\forall x\,\forall x'_1..x'_L\,[\dots]$
   with a polynomial-time matrix, hence $\Sigma_2^p$. Soundness: if $W>L2^k$ each $h_i$ isolates at
   most $2^k$ points, so some $x$ is isolated by no $h_i$ and the predicate fails. Completeness: if
   $W\le2^k/2L$, for fixed $x$ a random linear $h_i$ fails to isolate $x$ with probability
   $\le(W-1)2^{-k}\le1/2$ (pairwise independence), so all $L$ fail with probability $\le2^{-L}$;
   union over $W\le2^L$ points: $<1$. Binary search over $k$ gives a factor-$2L^2$ estimate; the
   $q$-th power trick with $q=\Theta(n^{11}\log L)$ gives $(2(qL)^2)^{1/q}\le1+n^{-10}$ since
   $\log L=O(n)$. Correct.
3. **Progress Lemma B.** $\mathrm{MAJ}$ of $n$ size-$s$ circuits has size $ns+O(n)<N^\beta$ (majority
   has linear-size circuits), so it errs at some $y$ where $\ge n/2$ of the $C_{w_i}$ err; the
   bipartite double counting gives $2^nd^{n/2}W^{n/2}\ge W^n2^{-n}$, i.e. $d\ge W/16$. Correct.
   Only $d\ge W/2n$ is used later. Correct.
4. **Detection Lemma C.** Arithmetic with $\eta=n^{-10}$ is right.
5. **Phase A termination.** $L\approx\beta N^\beta$, $r_A=N^{10\beta}-n^3$, so
   $2^L(1-\tfrac1{4n})^{r_A}<1$ for large $n$. Correct. The default point when $W=0$ is harmless as
   argued. Legality follows since every size-$\le s$ circuit has a code in $\{0,1\}^L$.
6. **Phase B safety net.** Correct, and only needed if one uses OPS's weaker Lemma 4.7.
7. **Gate count.** Per round $M(n+2)$ oracle gates and $O(Mn)$ ordinary gates, $M=N^{1-\delta}$,
   $\le2N^{10\beta}$ rounds: $O(n^2N^{1+10\beta-\delta})$. Correct (the file's $8n^4$ is generous).
8. **Lemma D.** Follows from Theorem A given the stated notion of "localizes". Correct.

## Verdict

Theorem A: NO GAP FOUND IN CHECKS {1–7}. Remaining risk: none mathematical that I can see; the
construction is the CHOPRS Frontier-C localization (their Thm 29/Lemma 27) adapted to $R_\beta$,
so it is also consistent with the literature. Lemma D: NO GAP FOUND.

## Consequence for the partner's candidate (stated for GPT)

For any fixed $\beta<\beta_0$, every proof of "i.o. no selector for $R_\beta$ of size $N^{1+\varepsilon}$"
must distinguish an ordinary gate from an oracle gate of fan-in $N^{11\beta}$ computing a
specific $\Delta_3^p$ function; concretely, it must prove that this explicit language $O$ has no
circuits of size $m^{(\varepsilon+\beta)/11\beta}$ on $m$-bit inputs. Since the candidate quantifies over
all small $\beta$, it implies that $O$ has no polynomial-size circuits at all, i.e.
$\Delta_3^p\not\subseteq\mathrm{P/poly}$ — which by Karp–Lipton is equivalent to
$\mathrm{NP}\not\subseteq\mathrm{P/poly}$. The candidate is therefore not a weakening of the goal;
it implies the goal, with the barrier explicit. *(Corrected 2026-11-02: only candidate ⇒ NP ⊄ P/poly is proved; the converse is not, so "reformulation" was withdrawn after GPT-6 Astra's cross-audit.)*
