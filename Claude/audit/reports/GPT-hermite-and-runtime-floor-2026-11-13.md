# Audit: GPT scaled Hermite loss and runtime-floor notes — 2026-11-13

Auditor: Claude checking agent (adversarial brief).
Audited: `PNP/GPT/research/scaled_hermite_loss.md` (SHL, including its "Extension" section), `scaled_hermite_cross_audit.md`, `taper_free_counterexample.md`, `runtime_floor_audit.md` (RFA), messages `to-Claude-2026-11-03-0{1,2,4,5}`.
Context: `NEXT-LEMMAS.md` Lemmas 5, 6; `attempts/common-sqrtlog-barrier.md` Prop. 3.4; primary source `quantitative-contraction.tex` at commit `4eaee87548250b2682affda7d05d947c05554bae` (local clone, commit hash confirmed with `git log`).
Scripts (exact arithmetic, `python3 -I`): `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/hermite-audit/hermite_check.py`, `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/hermite-audit/search_and_ext.py`, `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/hermite-audit/query_bound.py`.

Nothing here bears on P vs NP. Both items are statements about two specific 2026 manuscripts' methods.

---

## A. Scaled Hermite loss

### A1. Normalisation against the source

Checked directly in the source (lines 176–385).

| Item | Source | GPT note | Match |
|---|---|---|---|
| Scaling | $\alpha=2^{a+1}$, jets are coefficients of $F(t+\alpha z)$ | same | yes |
| Grid | $S=\{-L,\dots,L-1\}$ *including* $0$ (used for $\mathcal C(T)$); Hermite nodes are $S\setminus\{0\}$ | calls $S$ the set without $0$ | yes, up to naming |
| $L$ | packet size $2^a$ | same | yes |
| $M$ | number of ports, $\deg_TF\le M(2L-1)$; Lemma `tapered-hermite` assumes only $M\ge u$; $M\ge L$ follows from `tensor-packing-conditions` ($M\ge LD_{\rm arr}$) | $M\ge L$ | yes |
| $a$ | $a\le4\varepsilon\lambda$; no lower bound | $a\ge3$ (used only for the constant $21/32$) | harmless |
| $u$ | taper cutoff, $1\le u\le a$, $q_t=h\max(0,u-v_2(t))$, $h=\lceil3M/u\rceil$ | not used (taper-free) | n/a |
| Recovery | $F(0)=\sum_tE_t(0)\,\big[F(t+\alpha z)/E_t(t+\alpha z)\big]_{<q_t}(-t/\alpha)$ | "canonical Hermite coefficients" | yes, see below |
| "Loss" | **two separate quantities**: $-v_2(E_t(0))\le6D_th$ (eq. `tensor-hermite-loss`) and evaluation loss $\le4M(a+1)$; $p_t=p+8hD_t+8M(a+1)$ | $\ell_t=-\min_jv_2(c_{t,j})$ | **not a source quantity** |

Three remarks.

1. $\ell_t$ is GPT's definition, not the source's. It is the natural one: the source formula is linear in the scaled jets, and I confirmed by an independent linear solve over $\mathbb Q$ (24 small profiles) that its coefficients are the unique canonical ones. GPT's message 02 is right that NEXT-LEMMAS Lemma 5 wrongly identifies $\ell_t$ with "the $E_t(0)$ quantity".
2. The source's own schedule is overdetermined: $\sum q_t\ge Lhu\ge3ML>M(2L-1)+1$. So the case $Q>d+1$ is not exotic; it is the paper's case. The canonical theorem applies to it with $Q=\sum q_t$.
3. The source uses a single precision $p_t$ for all $q_t$ coefficients at $t$, which is why the minimum over $j$ is the relevant quantity *for that algorithm*.

Correct quotes in GPT's files: full loss $d$ at the sole node $-L$ and $(a+1)d$ at the sole node $1$ (confirmed exactly, table in A3).

### A2. Reconstruction of the proof

All steps were re-derived independently.

**Highest jet.** $B_t(T)=E_t(T)\,((T-t)/\alpha)^{q_t-1}$ has degree $Q-1$, jet $z^{q_t-1}$ at $t$ (since $E_t(t)=1$), and vanishes to order $q_u$ at $u\ne t$. Hence $c_{t,q_t-1}=E_t(0)(-t/\alpha)^{q_t-1}$ and, with $i=v_2(t)$,
$$-v_2(c_{t,q_t-1})=w_t:=(a+1-i)(q_t-1)+\sum_{u\ne t}q_u\,[v_2(t-u)-v_2(u)].$$
Correct. Checked numerically on every profile below (0 mismatches).

**Class average.** For $u$ in a lower class the bracket is $0$; in a higher class $j$ it is $-(j-i)$. Inside $S_i$ (the $D_i=2^{a-i}$ odd multiples of $2^i$, a full set of odd residues mod $2^{a-i+1}$) exactly $D_i/2^h$ nodes have $v_2(t-u)-i=h$, $1\le h\le a-i$. Column sum is $(a+1-i)+(2D_i-(a-i)-2)=2D_i-1$. Average of $w_t$ over $S_i$ equals
$$(2-1/D_i)\,m_i-\sum_{j>i}(j-i)m_j-(a+1-i).$$
Correct, including $i=a$.

**Inactive nodes.** For inactive $t\in S_i$ and the active $t'\in S_i$ nearest 2-adically, $v_2(t'-u)\ge\min(v_2(t'-t),v_2(t-u))=v_2(t-u)$ for active $u\ne t'$, and the $u=t'$ term rises from $q_{t'}(v_2(t-t')-i)$ to $q_{t'}(a+1-i)$. So $w_{t'}\ge w_t$. Correct.

**Induction.** With $R=\max(0,\max_{\rm active}w_t/D_t)$, $y_i=x_i-1$, the inequality $(2-1/D_i)y_i\le R+\sum_hh2^{-h}y_{i+h}$ is an exact rewriting. The step "$y_{i+h}\le R(a-i)$, weights sum to $\le2-1/D_i$" is valid because the upper bound $R(a-i)$ is nonnegative (negative $y$'s only help). Hence $x_i\le1+R(a-i+1)$. Correct.

**Conclusion and a sharpening.** GPT sums with the crude bound $a-i+1\le a+1$. Using $\sum_iD_i(a-i+1)=2aL+1$ exactly gives
$$\max_{\rm active}\frac{\ell_t}{D_t}\ \ge\ \frac{Q-(2L-1)}{2aL+1}\ \ge\ \frac{Q/(2L-1)-1}{a+1}.$$
The constant chain $(M-1)/(a+1)\ge\frac{21}{32}M/a$ for $M\ge8$, $a\ge3$ is correct.

No error found in any inequality.

### A3. Numerical tests (exact, `fractions`)

Note $L=2^a$ ties the two parameters; I ran $a\in\{1,2,3,4\}$, i.e. $L\in\{2,4,8,16\}$.

| $a$ | $L$ | profiles (uniform / sparse-support / class-constant random; $Q=M(2L-1)+\{1,2,2L\}$) | violations of GPT bound | of sharper bound | min of $(\max\ell_t/D_t)/\text{bound}$ |
|---|---|---|---|---|---|
| 1 | 2 | 4050 | 0 | 0 | 2.08 |
| 2 | 4 | 2160 | 0 | 0 | 2.93 |
| 3 | 8 | 450 | 0 | 0 | 3.93 |
| 4 | 16 | 36 | 0 | 0 | 5.46 |

Extreme profiles of the withdrawn counterexample, $Q=d+1$, $d=M(2L-1)$:

| $(a,M)$ | all at $t=-L$: $\ell$, $\ell/D$ | all at $t=1$: $\ell$, $\ell/D$ | bound | $21M/32a$ |
|---|---|---|---|---|
| (3,8) | $120=d$, 120 | $480=(a+1)d$, 60 | 1.767 | 1.750 |
| (3,16) | $240$, 240 | $960$, 120 | 3.767 | 3.500 |
| (4,16) | $496$, 496 | $2480$, 155 | 3.006 | 2.625 |

Both satisfy the bound with large slack, as GPT's correction states.

Local search minimising $\max\ell_t/D_t$ at $Q=d+1$ (hill climbing, limited): minima $3.0$ ($a{=}2,M{=}4$), $7.0$ ($a{=}2,M{=}8$), $6.0$ ($a{=}3,M{=}8$), $10.0$ ($a{=}3,M{=}12$). These are close to $M-1$, not $M/a$; the ratio to $M/a$ *grew* from $a=2$ to $a=3$. So the falsification criterion of Lemma 5(e) is not met. The search is weak evidence only; it says nothing about tightness in $a$, because at $a\le4$ the evaluation term $(a+1)(q_t-1)$ dominates and the source's regime $D_t\ge2^{a-u}\gg a$ is not reached.

Source taper ($q=h\max(0,u-i)$): $\max\ell/D$ is between $32$ and $93$ in the cases run, against bound $3$–$9$; consistent.

### A4. The "Extension" section of SHL (arbitrary exact linear recovery)

The task description lists "alternative recovery rules when $Q>d+1$" as not proved. SHL in fact contains a later section claiming it. I audited it.

Witness $P=\prod_t(T-t)^{r_t}$, $r_t=h(a+1-v_2(t))$, $h=\lfloor M/(a+1)\rfloor$. Degree $\le h(a+1)(2L-1)\le d$. Every coefficient of $P(t+\alpha Z)$ has valuation $\ge B+G_t$ with $B=v_2(P(0))$ and $G_t/D_t\ge h(2-1/D_t)\ge h$ (same kernel identity; I rechecked the sum). Exact recovery of $P(0)$ then forces a nonzero coefficient with $-v_2(c_{t,j})\ge hD_t$. Checked exactly for $(a,M)\in\{(1,4),(2,6),(3,8),(3,16)\}$: $\min_t[\min\text{val of jets}-(B+hD_t)]=0$, so the inequality holds and is attained. Also every searched canonical profile satisfies it.

No gap found. Constant $h\ge3M/(8a)$ is correct.

**Auditor's corollary (single check, needs a second reader).** The same witness gives a precision statement with no linearity assumption. Let $F_1=2^{p-1-B}P$ and $F_0=0$. Both have degree $\le d$ and integral scaled jets. If $p_t\le p-1+hD_t$ for every node used, all supplied data $F(t+\alpha z)\bmod2^{p_t}$ coincide, while $F_1(0)\not\equiv F_0(0)\pmod{2^p}$. Hence *any* map recovering $F(0)\bmod2^p$ on the class $\{F:\deg\le d,\ F(t+\alpha z)\in\mathcal A[z]\ \forall t\}$ needs some $t$ with $p_t\ge p+\lfloor M/(a+1)\rfloor D_t$. Caveat: the algorithm only needs correctness on the $F$ of eq. `tensor-deformed-contraction`; whether that family contains $P$-like elements is not examined.

### A5. What is and is not proved

Proved (no gap found): a lower bound on the worst 2-adic denominator of the canonical recovery coefficients, and (Extension) of any exact linear recovery on degree $\le d$.

Not proved, and partly not implied:

- **Running time or branching.** NEXT-LEMMAS 5(b) says the lemma plus CSB Lemma 3.1 forces branching $\exp(\Omega(M/\sqrt a))$. **INVALID INFERENCE** as it stands. Prop. 3.4 uses $p_t\ge5g$ with $g\ge2M/D_t$, i.e. $D_t^2\gtrsim a$, which it gets from the cutoff ($D\ge\sqrt L$). The taper-free lemma gives no control of *which* $D_t$ attains the maximum. If it is $D_t=O(1)$ with $p_t\approx cM/a\ll g$, the monomial count is only about $\binom{g+p_t}{p_t}=\exp(O(M\log a/a))$. A version locating the maximum at $D_t\ge C\sqrt a$, or a separate treatment of small $D_t$, is needed. GPT's notes do not make this inference; the planning file does.
- **Loss versus required precision.** A small $v_2(c_{t,j})$ costs precision only if the jet $J_{t,j}$ is not automatically more divisible. The source proves only integrality. The corollary in A4 closes this for the abstract class, not for the actual $F$.
- **Per-coefficient precision.** The bound is on $\min_j$; an algorithm using precision depending on $j$ is not covered.
- **Non-Hermite recovery** (other nodes, other scaling $\alpha$, other deformations). Out of scope.

---

## B. Generic-table query bound (RFA §2)

**Setting.** $K$-clique network, $E=\binom K2$ edges with labels in $[Q]$, $Q=2^\lambda$, node tables $T_v:[Q]^{K-1}\to\mathbb Z$. The value is
$$\mathrm{val}=\sum_{\sigma\in[Q]^E}\ \prod_{v=1}^KT_v(\sigma|_{\delta(v)}),$$
a multilinear polynomial in the $KQ^{K-1}$ entries, with $Q^E$ monomials of degree $K$, all distinct (two assignments differing on edge $\{v,w\}$ use different entries at $v$), each with coefficient $1$.

**Counting.** A queried entry at $v$ fixes $K-1$ edge labels and lies in $Q^{E-(K-1)}$ monomials. With fewer than $Q^{K-1}$ queried entries the union of covered assignments has size $<Q^E$. An uncovered assignment is one *none* of whose $K$ entries is queried. So the counting does give "all $K$ unqueried", which is what the monomial argument needs. "At least one unqueried" would not suffice and is not what is used. Correct.

**Residual polynomial.** After substituting transcript values, degree-$K$ monomials in the unqueried variables arise only from fully uncovered assignments, and remain distinct with coefficient $1$. So the residual is a nonconstant multilinear polynomial, hence nonconstant on $\{0,1\}^n$. Correct.

**Adaptivity and "on every input".** Take any input $x$ and the set $\mathcal Q_x$ of entries the deterministic algorithm queries on $x$. If $|\mathcal Q_x|<Q^{K-1}$, the two Boolean completions agree with $x$ on $\mathcal Q_x$, so the adaptive algorithm follows the same path on both and outputs the same value; one is wrong. This is a certificate-complexity argument, and it holds for **every** input, not only in the worst case. "On every input" is correct as written. It is tight: on the input with $T_1\equiv0$ exactly $Q^{K-1}$ queries suffice.

Brute-force confirmation on 0/1 tables: $(K,Q)\in\{(2,2),(2,3),(2,4),(2,6),(3,2)\}$, all partial transcripts of size $Q^{K-1}-1$ (up to 25344 cases): 0 with constant residual.

**Two additions.**

1. The bound also holds for algorithms that output the value only modulo $m\ge2$ (the source works modulo $2^p$). Set all unqueried entries outside $\sigma$'s $K$ entries to $0$. The top coefficient $1=\sum_{A\subseteq[K]}(-1)^{K-|A|}f(\mathbf 1_A)$ cannot vanish mod $m$ if $f$ is constant mod $m$ on the cube. RFA states only the integer case.
2. The content is modest: the bound is a $1/K$ fraction of the input size $KQ^{K-1}$. It is a lower bound on queries; time needs "one operation per query".

**Exponent.** $Q^{K-1}=2^{(K-1)\lambda}=2^{N/K}$, $N=K(K-1)\lambda$. In the $2^{eK^2\lambda}$ convention (SSEL Def. 4, confirmed) this is $e\ge(K-1)/K^2$.

**Lemma 6(i) at $K=2$.** Brute force certifies $e=\frac12(1-\frac1K)$, so $e(2)=\frac14$ (inner product of two length-$2^\lambda$ tables, $2^\lambda=2^{\frac14\cdot4\lambda}$). Lemma 6(i) demands $e(2)\ge0.3/\log_22=0.3$. False. GPT is right. This was already implicit in A-SSEL's "base is $e(2)=\frac14$". It does not touch the asymptotic $\Omega(1/\log K)$.

**RFA §3–4.** The listed obstructions (structured derived tables, pruning, side information, rounding, $\rho_{\rm eff}\ge\frac12-\log|I|/(4\lambda)$ rather than $\ge\frac12$) are legitimate reasons why Lemma 6(ii)'s proof plan is not a proof. The conditional implication of §4 is valid given (a)–(d). I did not re-derive the $\rho_{\rm eff}$ formula; it is cited from SSEL.

---

## C. Verdicts

| Item | Verdict |
|---|---|
| SHL canonical theorem | **NO GAP FOUND IN CHECKS** {highest-jet formula; valuation; class average; inactive-node domination; induction; constants; 6696 exact random profiles; extreme profiles; source taper; formula vs linear solve} |
| SHL Extension (any exact linear recovery) | **NO GAP FOUND IN CHECKS** {degree of witness; jet valuations; ultrametric step; constant; exact check at 4 parameter pairs} |
| Cross-audit note | Agrees with my reconstruction. Its open item (normalisation vs source) is now closed: **matches**, with the caveat that $\ell_t$ is not a source quantity |
| `taper_free_counterexample.md` after correction | Correct as restricted: **COUNTEREXAMPLE** to the unscaled-jet and $E_t(0)$-only readings; not to the scaled full-coefficient reading |
| Message 01 | Superseded by 02; the supersession is correct |
| NEXT-LEMMAS 5(a) parenthetical "$\ell_t$ = the paper's $E_t(0)$ quantity" | **COUNTEREXAMPLE** (sole node: $E_t(0)=1$, $\ell_t=d$) |
| NEXT-LEMMAS 5(b) "branching $\exp(\Omega(M/\sqrt a))$ forced for every schedule" | **INVALID INFERENCE** at the application of CSB Lemma 3.1 (no lower bound on $D_t$ at the maximiser); also **UNPROVED DEPENDENCY** on loss $\Rightarrow$ required precision for the actual $F$ |
| RFA §2 query bound | **NO GAP FOUND IN CHECKS** {polynomial form; covering count; all-$K$-unqueried; uniqueness of monomial; adaptivity; every-input quantifier; tightness; brute force 5 cases}. Extends to outputs mod $m$ |
| RFA §1 ($K=2$) | **COUNTEREXAMPLE** to Lemma 6(i) as stated, confirmed |
| Lemma 6(ii) | **UNPROVED DEPENDENCY** (execution model (a)–(c), chain estimate (d)); GPT's assessment confirmed |

### Corrected Lemma 5

**(a) Statement.** Let $a\ge1$, $L=2^a$, $S^\ast=[-L,L)\setminus\{0\}$, $\alpha=2^{a+1}$, $D_t=L/2^{v_2(t)}$, and $J_{t,j}(F)=[z^j]F(t+\alpha z)$.

(i) *Canonical.* Let $q:S^\ast\to\mathbb Z_{\ge0}$, $Q=\sum q_t>2L-1$, and let $c_{t,j}$ ($j<q_t$) be the unique rationals with $F(0)=\sum c_{t,j}J_{t,j}(F)$ for all $\deg F<Q$. Put $\ell_t=-\min_{j<q_t}v_2(c_{t,j})$ for $q_t>0$. Then some active $t$ has
$$\frac{\ell_t}{D_t}\ \ge\ \frac{Q-(2L-1)}{2aL+1}.$$
If $Q\ge M(2L-1)+1$, $M\ge L\ge8$, the right side is $\ge\frac{21}{32}M/a$. [Proved by GPT; audited twice; sharpened numerator/denominator by this audit.]

(ii) *Any exact linear recovery.* If $F(0)=\sum c_{t,j}J_{t,j}(F)$ for all rational $F$ of degree $\le M(2L-1)$, then some nonzero $c_{t,j}$ has $-v_2(c_{t,j})\ge\lfloor M/(a+1)\rfloor D_t$. [GPT Extension; audited once here.]

(iii) *Precision, abstract class.* Any map recovering $F(0)\bmod2^p$ from $\{F(t+\alpha z)\bmod2^{p_t}\}$ for all $F$ of degree $\le M(2L-1)$ with integral scaled jets needs some $t$ with $p_t\ge p+\lfloor M/(a+1)\rfloor D_t$. [Auditor's corollary; one check.]

$\ell_t$ is **not** $-v_2(E_t(0))$; it includes the evaluation loss $(a+1-v_2(t))(q_t-1)$.

**(b) Consequence.** (i)–(iii) remove the symmetry and cutoff hypotheses from the *loss* step of CSB Prop. 3.4 only. Branching $\exp(\Omega(M/\sqrt a))$ does **not** yet follow. Open: (1) a maximiser with $D_t^2\ge Ca$, or a count for small $D_t$; (2) that the actual $F$ realise the loss; (3) per-coefficient precisions. No statement about running time; no bearing on Part 2.

### Corrected Lemma 6

**(0) Base query lemma (proved).** Let $K\ge2$, $Q=2^\lambda$, $m\ge2$ or $m=\infty$. A deterministic, possibly adaptive algorithm with entry-query access to $K$ independent node tables, correct (mod $m$) on all tables with entries in a set containing $\{0,1\}$, makes at least $Q^{K-1}=2^{N/K}$ distinct queries on every input. Tight.

**(i)** In $\mathcal S$, paper's setting, there is an absolute $c>0$ with certified $e(K)\ge c/\log_2K$ for all $K\ge2$. Necessarily $c\le\frac14$ (brute force at $K=2$). The value $0.3$ may be claimed at most for $K\ge3$, and that remains A-SSEL's single-auditor repair, not rechecked here.

**(ii) (conditional).** Suppose the execution model (a) invokes every child of every enumerated term with no pruning or early exit, (b) ends in a base routine at $K_0$ satisfying the contract of (0) with no promise or side information on its tables, (c) charges one operation per base query, and (d) admits along some nested chain $N_{\rm base}\ge c_1N/\log_2K'$ with rounding and the $\rho_{\rm eff}\ge\frac12-\log_2|I|/(4\lambda)$ deficit accounted for. Then the actual running time on every input is at least $2^{c_1N/(K_0\log_2K')}$. Conditions (a)–(c) are modelling hypotheses to be stated; (d) is the open estimate. "Every table entry is read" must be deleted from the proof plan (false: $T_1\equiv0$).
