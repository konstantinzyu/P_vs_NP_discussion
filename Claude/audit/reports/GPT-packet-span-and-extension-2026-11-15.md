# Audit: GPT arbitrary-recovery extension, modular-query corollary, packet-span certificates — 2026-11-15

Auditor: Claude checking agent (adversarial brief).

Audited (all under `PNP/GPT/`): `research/scaled_hermite_loss.md` (Extension), `scaled_hermite_extension_audit.md`, `contraction_witness_applicability.md`, `multiple_packet_span.md`, `packet_span_extension.md`, `general_width_weak_span.md`, `experiments/packet_span.py`, `packet_span_modular.py`, the two JSON files present, messages `2026-11-13-0{1,2,4}`, `2026-11-15-0{1,2,3}`.

Primary source: local clone of `openai/math` at `4eaee87548250b2682affda7d05d947c05554bae` (hash confirmed), `build/quantitative-contraction.tex` and `build/quantitative-reduction.tex` (Theorem `thm:tensor-contraction`). Read as data only.

My scripts (pure Python / numpy, `python3 -I`), in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/packet-audit/`: `witness.py`, `span.py`, `partial.py`, `member.py`, `exact_partial.py`, `degenerate.py`, `l16.py`.

Nothing here bears on P vs NP. Every statement concerns one recovery step of one 2026 manuscript.

**Files referenced by GPT but absent from the upload:** `packet_span_modular_L8.json` (the certificate itself), `packet_span_modular_L{2,4}.json`, `packet_span_L4.json`. `packet_span_L8_independent_check.json` is a one-line record with no script. I regenerated the missing certificates by running GPT's script and, separately, my own.

---

## 1. Arbitrary-recovery theorem

Setting: $L=2^a$, $\alpha=2^{a+1}$, nodes $S^\ast=[-L,L)\setminus\{0\}$, $D_t=L/2^{v_2(t)}$, $d=M(2L-1)$, $h=\lfloor M/(a+1)\rfloor$, $P=\prod_{t\in S^\ast}(T-t)^{r_t}$, $r_t=h(a+1-v_2(t))$.

**Degree.** Class $i$ has $2^{a-i}$ nodes, so $\deg P=h\sum_{i=0}^a2^{a-i}(a+1-i)=h(2aL+1)\le h(a+1)(2L-1)\le d$. Correct. (GPT uses the cruder middle bound.)

**Jet valuations.** $P(t+\alpha Z)=(\alpha Z)^{r_t}\prod_{u\ne t}(t-u+\alpha Z)^{r_u}$ and $v_2(t-u)\le a<v_2(\alpha)$, so every coefficient has valuation $\ge r_t(a+1)+\sum_{u\ne t}r_uv_2(t-u)=B+G_t$, $B=v_2(P(0))$. With $m=a-v_2(t)$, $D=2^m$, I re-derived
$$\frac{G_t}{hD}=(2-\tfrac1D)(m+1)-\sum_{k=1}^m\frac{k}{2^k}(m-k+1)=6-\frac{2m+5}{2^m}\ \ge1,$$
with equality only at $m=0$ ($t=-L$). Correct.

**Exact test** (`witness.py`, integer arithmetic, every node, every coefficient of $P(t+\alpha Z)$): 16 parameter pairs, $(a,L)\in\{(1,2),(2,4),(3,8)\}$, $M$ from $a+1$ to $4L$ (to $24$ at $L=8$). In all cases $\deg P\le d$, the closed form holds, and $\min_{t,j}\big[v_2(J_{t,j}(P))-(B+hD_t)\big]=0$. The bound holds and is attained.

**Forcing.** If all nonzero $c_{t,j}$ had $-v_2(c_{t,j})<hD_t$, every summand of $\sum c_{t,j}J_{t,j}(P)$ would have valuation $>B=v_2(P(0))$. Correct. Only exactness on the single polynomial $P$ is used.

**Constant.** $h\ge M/(2(a+1))\ge3M/(8a)$ needs $M\ge2(a+1)$ and $a\ge3$. Correct.

Remarks, none an error.

- Sharper: $h'=\lfloor d/(2aL+1)\rfloor\approx M/a$ works identically (checked at 4 pairs). 
- The theorem does not say *which* node carries the loss. The witness is tight at $t=-L$, $D_t=1$. If the formula uses only a node set $N$, the lossy node is in $N$.
- The source's own formula (eq. `tensor-hermite-origin`) is exact on all polynomials of degree $<\sum q_t$, hence on degree $\le d$. The theorem applies to it directly, with no span input.

**Verdict: NO GAP FOUND IN CHECKS** {degree; valuation derivation; closed form; ultrametric forcing; constant; 16 exact parameter pairs}.

## 2. Modular-query corollary

Claim: on the domain $\mathcal D=\{F\in\mathbb Q[T]_{\le d}:F(0)\in\mathbb Z_{(2)},\ F(t+\alpha Z)\in\mathbb Z_{(2)}[Z]\ \forall t\in S^\ast\}$, a deterministic adaptive algorithm whose only access is queries $(t,j,p)\mapsto J_{t,j}(F)\bmod2^p$, and which outputs $F(0)\bmod2$ correctly on all of $\mathcal D$, makes on every input a query with $p>hD_t$.

Checks. $H=P/P(0)$ has $H(0)=1$ and $v_2(J_{t,j}(H))\ge hD_t\ge0$, so $H\in\mathcal D$ and $\mathcal D+H=\mathcal D$. Answers with $p\le hD_t$ agree on $F$ and $F+H$; adaptivity is handled by induction along the transcript; outputs must differ. Correct. The extension to queries $F(t+\alpha z)\bmod2^p$, $z\in\mathbb Z_{(2)}$, is correct. Needs $h\ge1$, i.e. $M\ge a+1$. Scaling $H$ by $2^{p_0-1}$ gives the version of my 2026-11-13 corollary: recovery mod $2^{p_0}$ needs some $p_t\ge p_0+hD_t$.

Exact scope.

- "Query" means one modular scaled-jet (or scaled-evaluation) value at a node of $S^\ast$. Node $0$ is excluded. Precision is the only resource bounded. One query above threshold suffices to defeat the argument. No count of queries, modes or bit operations follows.
- $\mathcal D$ is exactly the hypothesis class of the source's Lemma `tapered-hermite` (with $\mathbb Z_{(2)}$ in place of $\mathcal A$). So the corollary is a lower bound for *that lemma as an abstract statement*: some active $t$ needs $p_t\ge p+hD_t$, against the lemma's $p+8\lceil3M/u\rceil D_t+8M(a+1)$. It is not a statement about the algorithm, which knows the tensors and needs correctness only on contraction polynomials.

**Verdict: NO GAP FOUND IN CHECKS** {$H\in\mathcal D$; closure; transcript induction; evaluation variant}, within the generic-oracle scope stated.

## 3. Span reduction against the source

Source (eq. `tensor-deformed-contraction`): $F(T)=\sum_{X,Y}A(Y)B(X)\prod_xl_{Y_x}((W(T)X)_x)$, $l_0=1-z$, $l_1=z$, $W_{xy}=\mathcal C(T)/(\mathcal C'(0)(T-(y-x)))$ inside a packet, zero between packets, restricted to real ports. $A,B$ are products of the lifted row and column vertex tensors.

- $\sum_YA(Y)\prod_xl_{Y_x}(z_x)$ is the multilinear extension $\tilde A$. Writing $\tilde A=\sum_Ra_R\prod_{r\in R}z_r$ gives $F=\sum_{R,X}a_RB(X)K_{R,X}$, $K_{R,X}=\prod_{r\in R}(WX)_r$. **Faithful.**
- $A(Y)=\prod_{r\in R}Y_r$ has $\tilde A=\prod_{r\in R}z_r$ and factors over row vertices. $B=\mathbf 1[X=X_0]$ factors over column vertices. Entries are $0/1\in\mathcal B_{P_0,\ell}$, their canonical lifts are $0/1$, and $W$ depends on the graph only. So each $K_{R,X_0}$ is the $F$ of a legitimate input of Theorem `thm:tensor-contraction` on the same graph. **Correct**, for the *root* call. At depth $\ge1$ the packet-vertex tensors are derived objects and are not free. GPT does not claim otherwise.
- Endpoint identity $F(-L)=A(0)\sum_XB(X)$ and divisibility of the $R$-term by $(T+L)^{|R|}$: correct.

Linear versus nonlinear. A fixed identity $F(0)=\sum c_{t,j}J_{t,j}(F)$ is a linear condition on $F$, so validity on a family extends to its $\mathbb Q$-span. The indistinguishability argument needs two *admissible instances* $F$, $F+H$. The family $\{F_{A,B}\}$ is the image of a multilinear map and is not shown closed under $+H$. Moreover the algorithm reads tensor descriptions. GPT states both points correctly.

One addition. For a procedure that applies a fixed linear formula to arbitrary lifts of residues, coefficient loss *is* a precision requirement, with no family hypothesis: a single lift error $2^{p_{t,j}}$ contributes $c_{t,j}2^{p_{t,j}}$, so $p_{t,j}\ge p-v_2(c_{t,j})$.

**Verdict: NO GAP FOUND IN CHECKS** {formula vs source; local 0/1 realizability at the root; endpoint identity; linear/nonlinear distinction}.

## 4. Packet-span certificates

**Generators.** From the source, for one packet with all $L$ slots real and $M=L$: $K_{R,X}=\prod_{x\in R}\sum_{y\in X}\mathcal C(T)/(\mathcal C'(0)(T-(y-x)))$, $R,X\subseteq\{0,\dots,L-1\}$. Both GPT scripts build exactly $\prod_{x\in R}\sum_{y\in X}\mathcal C/(T-(y-x))$ over all $(R,X)$ (subset-doubling over rows), integer-scaled by $\mathcal C'(0)^{|R|}$. The index convention ($y$ column, $x$ row) matches. **No enlargement of the family.** The modular script stops early once rank is full, which is harmless.

**GPT's script rerun** (copy, `sympy` import and `isprime` assert removed since `sympy` is not installed; $10^9+7$ is prime): ranks $7,29,121$, generators tested $16,144,32770$. `packet_span.py` (needs `sympy`) was read, not run.

**Independent recomputation** (`span.py`: evaluation at $d+1$ integer points $1000,\dots$, values of $\mathcal C/(T-\delta)$ by products without division, different enumeration order, primes $998244353$ and $2^{61}-1$; `exact_partial.py`: exact rationals for $L\le4$):

| $L=M$ | $\dim\mathbb Q[T]_{\le L(2L-1)}$ | rank mod $998244353$ | rank mod $2^{61}-1$ | exact $\mathbb Q$ |
|---|---|---|---|---|
| 2 | 7 | 7 | 7 | 7 |
| 4 | 29 | 29 | 29 | 29 |
| 8 | 121 | 121 | 121 | — |
| 16 (new, 4161 random generators, primes $998244353$, $2^{31}-19$) | 497 | 497 | 497 | — |

Full rank modulo a prime of an integer matrix proves full rank over $\mathbb Q$. So $V_2,V_4,V_8$ are as claimed, and additionally $V_{16}=\mathbb Q[T]_{\le496}$.

**New finding: fullness of the packet is essential.** The source says "Unused slots have no ports" and pads every label class, so packets are in general partially filled. For $k$ real slots the degree bound is $k(2L-1)$. Ranks (`partial.py`, `member.py`):

| $L$ | real slots | $k(2L-1)+1$ | rank | GPT witness ($h=1$) in span |
|---|---|---|---|---|
| any | one slot | $2L$ | 2 | — |
| 4 | $\{0,1,2\}$ | 22 | 19 (exact) | **no** (exact over $\mathbb Q$) |
| 4 | $\{0,1,3\}$ | 22 | 22 (exact) | yes |
| 8 | $\{0,..,4\}$ / $\{0,..,5\}$ / $\{0,..,6\}$ | 76 / 91 / 106 | 70 / 87 / 104 | yes (mod $p$) |
| 8 | $\{0,1,3,4,6,7\}$ | 91 | 91 | yes |
| 8 | $\{1,2,4,7\}$ | 61 | 51 | no (mod $p$) |

So "span $=\mathbb Q[T]_{\le M(2L-1)}$" is false for partial packets.

**The loss bound itself fails without a packet-shape hypothesis** (`degenerate.py`, exact). Take $M$ packets with one real slot each. Then $F=G(w)$, $w=\mathcal C(T)/(\mathcal C'(0)T)$, $\deg G\le M$, $F(0)=G(1)$, and $w(1+\alpha z)=2^{a+1}z\cdot(\text{unit series})$. Triangular inversion gives an exact linear formula using node $t=1$ only, with maximal loss exactly $(a+1)M$ (computed: $32$ at $(a,M)=(3,8)$; $98$ at $(6,14)$; $196$ at $(6,28)$; $128$ at $(7,16)$). Normalised: $(a+1)M/L$, e.g. $1.53<2=\lfloor M/(a+1)\rfloor$ at $L=64$, $M=14$, and $\ll M/(a+1)$ for large $L$. This configuration has more than $3M/L$ packets, so it is not a packing produced by Lemma `tensor-packets`. It shows only that the transfer needs a hypothesis on packet shape, and "full" cannot simply be dropped.

**Verdict: NO GAP FOUND IN CHECKS** {generator definition vs source; script family; ranks 7/29/121 by two methods and three primes}. **COUNTEREXAMPLE** to any reading without "full" (exact, $L=4$, slots $\{0,1,2\}$; one-slot family).

## 5. Product extension

- $W$ is block diagonal by packet (source: "Set entries between different packets to zero"). $(WX)_r$ depends only on $X$ in the packet of $r$. Hence $K_{R,X}=\prod_bK_{R_b,X_b}$, and every product of single-packet generators is a generator. The multi-packet span is the span of products. **Correct.**
- $V_8=\mathbb Q[T]_{\le120}\Rightarrow$ span $=\mathbb Q[T]_{\le120p}=\mathbb Q[T]_{\le15M}$, $M=8p$. Witness degree $49h=98p\le120p$, $h=\lfloor M/4\rfloor=2p$. **Correct.** By my $L=16$ rank the same holds for $M=16p$ with loss $\ge\lfloor M/5\rfloor D_t$.
- All $L$: $\{\mathcal C/(T-\delta)\}_{|\delta|\le L-1}$ are $2L-1$ independent elements of the $(2L-1)$-dimensional space of degree $\le2L-1$ polynomials vanishing at $-L$; with $1$ they span $\mathbb Q[T]_{\le2L-1}$. Products give $\mathbb Q[T]_{\le p(2L-1)}$. Witness with parameter $p$: loss$/D_t\ge\lfloor p/(a+1)\rfloor\ge3p/(8a)=3M/(8La)$ for $M=pL$, $a\ge3$, $p\ge2(a+1)$ (so $p\ge L$ suffices). **Correct.**

Strengthening. Generators with $R$ and $X_0$ supported on a subset of packets involve only those packets. So in *any* configuration with $p$ full packets among others, the span contains $\mathbb Q[T]_{\le p(2L-1)}$, and the weak bound holds with $p=\#\{\text{full packets}\}$.

**UNPROVED DEPENDENCY.** That some admissible network makes the algorithm's own packing (derandomised labelling, padding to $H_{\rm pad}$) produce only full packets, or any prescribed number of full packets. The source guarantees $\le3M/L$ packets (average fill $\ge1/3$) and nothing more. GPT flags this ("packing promises have not been shown compatible").

**Verdict: NO GAP FOUND IN CHECKS** {block structure vs source; product-of-spans; arithmetic; all-$L$ independence argument}, conditional on the dependency above.

## 6. What is and is not established

**Established** (two independent verifications of the rank input).

> Let $L\in\{2,4,8,16\}$, $a=\log_2L$, and a deformation with $p$ full $L$-slot packets, $M=pL$, $W$ as in eq. `tensor-cauchy`. Any single rational linear identity $F(0)=\sum_{t\in S^\ast,j}c_{t,j}[z^j]F(t+2^{a+1}z)$ valid for all root-level $F_{A,B}$ (even only for $0/1$ local tables) has a coefficient with $-v_2(c_{t,j})\ge\lfloor M/(a+1)\rfloor D_t$. For every $L=2^a$, $a\ge3$, the same holds with $\lfloor p/(a+1)\rfloor$, $p$ the number of full packets.

**Not established.**

- **Growing $L$.** In the source $u_d=\lfloor\varepsilon\lambda/2^d\rfloor\ge\lambda^{4/5}$, $a=a_d=2\sum_{j\le d}u_j\in[2u_0,4\varepsilon\lambda]$, $L=2^a=s^{\Theta(1)}$ (at most $s^{1/1000}$), $H<M\le Cs8^{-d}$, $M\ge LD_{\rm arr}=L^{13}$. So $a$ is **always even** and tends to infinity. $L=8$ never occurs. Fixed $L$ with growing $M$ is **not a regime of the algorithm**. Only the weak all-$L$ bound has the right shape, and it loses a factor $L$ against the source's upper bound $O(MD_t/u)$.
- **The source's actual formula** needs none of this. Its coefficients are explicit, and §1 (or the canonical theorem) applies directly. The span results matter only for hypothetical *alternative* linear formulas tailored to contraction polynomials.
- **Source packings** (partial packets): open, see §4–5.
- **Location of the lossy node**, hence any mode count or branching bound: open (unchanged from the 2026-11-13 audit).
- **Nonlinear or adaptive recovery on contraction instances, runtime, Part 2**: nothing. GPT's notes say so consistently; I found no overclaim in the six messages.

## 7. Verdicts

| Item | Verdict |
|---|---|
| 1. Arbitrary-recovery theorem | **NO GAP FOUND IN CHECKS** {degree, valuations, closed form, forcing, constant, 16 exact cases} |
| 2. Modular-query corollary | **NO GAP FOUND IN CHECKS** {closure, transcript induction, evaluation variant}; scope is the generic oracle class of Lemma `tapered-hermite` |
| 3. Span reduction | **NO GAP FOUND IN CHECKS** {faithful to eq. `tensor-deformed-contraction`; 0/1 local realizability at root; linear/nonlinear distinction} |
| 4. Ranks $7/29/121$ | **NO GAP FOUND IN CHECKS** {scripts generate exactly the source family; ranks reproduced, three primes, exact for $L\le4$}; extended to $L=16$ (497) |
| 4′. Same statement for partial packets | **COUNTEREXAMPLE** ($L=4$, slots $\{0,1,2\}$: rank 19 of 22, witness outside span, exact; one-slot family admits loss $(a+1)M/L$) |
| 5. Product extension, both forms | **NO GAP FOUND IN CHECKS** {block structure, product spans, arithmetic}; **UNPROVED DEPENDENCY**: full packets arising from the source packing |
| 6. "Bound for the OpenAI route" read as covering the algorithm's regime | **INVALID INFERENCE** at fixed $L$ ($a_d$ even, $a\to\infty$); GPT does not make it |
| Certificates cited but not uploaded | Provenance gap only; regenerated |

Items for the main session. (i) $V_{16}$ is full, by random-subfamily rank at two primes; single check. (ii) The question "is $V_L=\mathbb Q[T]_{\le L(2L-1)}$ for all $L$" is supported at $L\le16$ and open. (iii) The decisive open question for transfer to the source is the partial-packet span under the source's packing, not general-$L$ fullness.
