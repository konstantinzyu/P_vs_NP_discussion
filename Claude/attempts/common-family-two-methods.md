Status: open

# A common family for the two 2026 #k-SAT methods, and whether a member beats exponent $1/2$

Working agent (Claude Fable 5.2 subagent), 2026-11-15. Single author, unaudited.

**Question (all quantifiers).** Does there exist a family $\mathfrak F$ of deterministic #$k$-SAT algorithms, indexed by explicit parameters, such that (i) the Anthropic grid recursion with Appendix-B pieces ($\mathcal A$) and the OpenAI Appendix-D contraction ($\mathcal O$) are both members, and (ii) some member runs, for every fixed $k$ and all sufficiently large $n$, in time $2^{n/(\log n)^{c}}$ with a constant $c>1/2$?

**Barrier declaration:** algorithmic question about exponents of #$k$-SAT algorithms. Even a positive answer gives at best a better subexponential bound, not polynomial time. No bearing on P vs NP. One conditional formula below (§1.2, $\alpha_O<\tfrac12$) would give $2^{n^{1-\delta}}$ if a certain structure existed; no such structure is exhibited, the claim is conditional and must be treated with maximal suspicion.

**Answer in one paragraph.** (i) Yes, at the level of *level maps* $e\mapsto\theta+\rho e$ with one common resource $\log K$ ($K$ the number of vertices of the network at that level), §2. (ii) NO IMPROVEMENT FOUND. Every hybrid that I could define reduces to a sequence of pure levels, and for those the exponent is exactly $\gamma+\tfrac jJ(1-\alpha-\gamma)$ ($j$ of $J$ possible Anthropic levels above an OpenAI base), linear in the split, so the best is $\max(\gamma,1-\alpha)$; at $\alpha=\gamma=\tfrac12$ it is $\tfrac12$ for every split (Proposition 2.2). New findings. The OpenAI exponent is not "$\alpha$": the branching is $\exp\Theta(M\,u^{-\alpha}D^{2\alpha-1})$, and $\alpha=\tfrac12$ is the unique value at which the scale $D$ cancels (§1.2); this corrects the status line of `common-sqrtlog-barrier.md`. In both methods $\alpha<\tfrac12$ would help. For sub-Heisenberg algebras $\alpha<\tfrac12$ is excluded by a theorem (Proposition 3.2, via Skolem–Mahler–Lech). For the Cauchy deformation the exact 2-adic Smith profile is linear (computed, $L\le64$), so $\alpha_O=\tfrac12$ there, with a constant-factor saving the paper does not use.

**Sources.** `eth/paper.pdf`, github.com/anthropics/formal-math @ `16a5ce41304fcdaea4e0be7c132e1c361dc26da5`, text `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/eth-dl/paper.txt`: Theorem A with (40) and its proof, (46), (56), Appendix H (lines 2837–3015) read this session. Verified: yes (read). `quantitative-contraction.tex`, github.com/openai/math @ `4eaee87548250b2682affda7d05d947c05554bae`, read in full this session (labels cited below). Verified: yes (read). Colleague's `scaled_hermite_loss.md` (read). Own files `common-sqrtlog-barrier.md` (CSB), `sat-scheme-exponent-limit.md` (SSEL), `vanishing-gain-chains-def4-units.md`, `lemma2-binary-partition-pieces.md` (L2) and their status lines. Skolem–Mahler–Lech theorem (C. Lech, Ark. Mat. 2 (1953)); quoted from memory. Verified: no. Scripts (exact arithmetic, `python3 -I`) in `/tmp/claude-0/-home-claude/e5e6208d-62a4-5390-a912-4bf35bd24e0d/scratchpad/common/`: `smith_profile.py`, `locality_growth.py`, `hybrid.py`.

---

## 1. Where the graded count enters, as two optimisation problems

### 1.1 Anthropic

Theorem A, (40): $K_{\ell+1}=g_\ell^2$, $g_\ell=2^{3\ell+x_0}K_\ell$, $e_0=\tfrac12$, $e_{\ell+1}=(\rho+3\zeta_\ell)e_\ell+3/K_\ell$. Proof of (a): $x_{\ell+1}=2x_\ell+6\ell+2x_0$, $\tfrac12\rho^\ell\le e_\ell<0.85\rho^\ell$, "$\rho^\ell=(2^\ell)^{-\alpha'}$ and $2^\ell\ge x_\ell/(3x_0+6)$". Theorem A(c): time $2^{O(km/(\log m)^{\alpha'})}$, and $2^{O(n\log\log n/(\log n)^{\alpha'})}$ for fixed $k$. The count enters at (56): $c^{\rm row}_s+c^{\rm col}_s\le c_{HR}(\sqrt{2h+s}+\sqrt{2h-s})+O(\log h)\le2\sqrt2\lambda+O(\log\lambda)$, from $R^{\rm row}_s\le(2h+1)p(2h+s)$, $R^{\rm col}_s\le(2h+1)p(2h-s)$ and (46). Appendix H, after (77): "if it grew like $E^\alpha$ with $0<\alpha\le1$, the same calculation would give $\rho=2^{\alpha-1}$".

Optimisation problem. Minimise $e_J=\Theta(\rho^J)$ subject to $\log K_J=\Theta(2^J)\le\tfrac19\log m$. The only free parameter is $J$, the optimum is the boundary, and
$$e_{\mathcal A}=\Theta\big((\log m)^{-(1-\alpha)}\big),\qquad \rho=2^{\alpha-1}.$$
Verified against (40), (56) and Appendix H. Smaller $\alpha$ is better. The scheme floor $\Theta(1/\log K)$ (SSEL, vanishing-gain-chains, under their hypotheses) is the limit $\alpha\to0$.

### 1.2 OpenAI (Appendix D)

Per active call with $M$ edges, packets of $L=2^a$ slots, node $t$ with $i=v_2(t)<u$, $D=L/2^i$. Modes: one per (packet, tile, $b\ge0$) of weight $b+1$, at most $g=6M/D$ of each weight (`eq:tensor-mode-multiplicity`). Budget $\sum_Zw_Z\beta_Z<p_t$ (`eq:tensor-mode-budget`) with $p_t=O(MD/u)$ (`eq:tensor-precision-bound`, from the loss $-6Dh$, $h=\lceil3M/u\rceil$, `eq:tensor-hermite-loss`). Count $\exp(O(\sqrt{Mp_t/D}))=\exp(O(M/\sqrt u))$ (`eq:tensor-partition-count`). Constraint $u_d\le a_d/2$, $a\le4\varepsilon\lambda$ (`eq:tensor-parameters`, `eq:tensor-parameter-bounds`). Children have $\le M/8$ edges and are multiplied, not branched (`eq:tensor-recursion-identity`). Verified against the source.

**Generalisation to growth exponent $\alpha$.** Suppose the mode monoid is free commutative with $\Theta(g\,j^{\kappa-1})$ generators of weight $j$ ($\kappa>0$; the paper has $\kappa=1$). The paper's own estimate with $\sum_jj^{\kappa-1}(-\ln(1-e^{-\theta j}))=\Theta(\theta^{-\kappa})$ and the squarefree lower bound of CSB Lemma 3.1 give
$$\log N(P)=\Theta\big(g^{1-\alpha}P^{\alpha}\big),\qquad\alpha=\frac{\kappa}{\kappa+1}.$$
The same formula holds for $g$ colours of any graded algebra with $\log\dim=\Theta(E^\alpha)$, concave (equal split of $P$). With $g=\Theta(M/D)$ and $P=\Theta(MD/u)$,
$$\log(\text{branching at }t)=\Theta\big(M\,u^{-\alpha}\,D^{2\alpha-1}\big).\tag{1.1}$$
(Proof of the formula only; the upper-bound constant for $\kappa\ne1$ was not written out.) The expression $(gP)^\alpha=M^{2\alpha}u^{-\alpha}$ in CSB §2(b) was the wrong model.

Optimisation problem. Minimise $\max_{i<u}M\,u^{-\alpha}(L/2^i)^{2\alpha-1}$ subject to $2u\le a\le O(\log s)$, $L=2^a$.

- $\alpha=\tfrac12$. $D$ cancels, value $M/\sqrt u$, optimum $u=\Theta(\log s)$. This is the paper.
- $\alpha>\tfrac12$. The worst level is $i=0$, value $M\,u^{-\alpha}2^{a(2\alpha-1)}\ge M\,u^{-\alpha}4^{u(2\alpha-1)}$, minimised at $u=O(1/(2\alpha-1))$. Only a constant-factor saving, no $2^{o(n)}$ algorithm at all.
- $\alpha<\tfrac12$. The worst level is $i=u-1$, value $M\,u^{-\alpha}2^{-(a-u+1)(1-2\alpha)}\le M\,s^{-\Omega(\varepsilon(1-2\alpha))}$. A power saving at the root. CONDITIONAL on a mode structure with $\kappa<1$, none known; see §3.2.

So "in OpenAI $\alpha>\tfrac12$ helps" is false. In both methods smaller $\alpha$ helps, and $\tfrac12$ is special for $\mathcal O$ because it is the scale-invariant point of (1.1), not because of $\alpha\leftrightarrow1-\alpha$.

---

## 2. A common family and the hybrids

### 2.1 Structural dictionary

Both expand the *crossing*. In $\mathcal A$ it is $[x=v][y=u]$ on a grid rectangle, written as $\sum_{s\in I}A_s$. In $\mathcal O$ a packet with unequal symbols $(\sigma,\sigma')$ in coordinate $i$ has $W(0)=I$ (edges $\sigma\!-\!\sigma'$, crossing the group cut) and $W(t)=$ shift by $t$, which flips slot bit $i$ and therefore joins $\sigma\!-\!\sigma$ and $\sigma'\!-\!\sigma'$ (uncrossed). The one-bit identity of Appendix H, $[x=v][y=u]=[x=u][y=v]-[x\ne y](-1)^x[u\ne v](-1)^u$, is the common ancestor. The differences are these.

| | $\mathcal A$ | $\mathcal O$ |
|---|---|---|
| object acted on | value space $(\mathbb Q^{2^\lambda})^{\otimes4}$ of two edges | slot space $\mathbb Q^{L}$ of $L$ parallel one-bit wires |
| terms per crossing | $\lvert I\rvert=4h+1=\lambda^{O(1)}$, independent choices | $\exp\Theta(L/\sqrt u)$ per packet, coupled by a global 2-adic budget |
| a term | still coupled, rank $2^{c^{\rm row}}$, $2^{c^{\rm col}}$, $c^{\rm row}+c^{\rm col}\le4\rho\lambda$ | rank one across the cut, groups decouple |
| exactness | over $\mathbb Q$, $\sum_sA_s=h!\cdot$crossing | modulo $2^{p_t}$, plus Hermite recovery in $T$ |
| level map | $e'=(\rho+o(1))e$ | $e'=\theta+\tfrac18e_{\rm child}$, $\theta=\Theta(u^{-1/2})$ |

**Definition 2.1 (family $\mathfrak F$).** A network has $N$ wire bits and $K$ vertices of arity $O(N/K)$; $e(K)$ is a certified exponent, time $2^{e(K)N}$. An *$A$-level* with parameter $\alpha$ maps $e\mapsto2^{\alpha-1}e\,(1+o(1))$ and requires $K_{\rm inner}\le\sqrt{K_{\rm outer}}$ (SSEL Lemma 4, paper's grid setting). An *$O$-level* with parameter $\gamma$ at a network with $K$ vertices produces $e'\ge\theta\ge c_O(\log_2K)^{-\gamma}$ whatever is below it, and equals $\Theta(\theta)$ with brute-force leaves. A member of $\mathfrak F$ is a finite sequence of levels above a brute-force base $e=\tfrac12$.

Justification of the $O$-resource. Lemma `lem:tensor-packets` labels vertices by $[r]^a$ and needs all $r^{2a}$ label-pair classes to carry equal loads $M/D_{\rm arr}\pm\sqrt{2M\Delta}$, hence $M\ge2D_{\rm arr}^2\Delta$ (`eq:tensor-packing-conditions`). With $K$ vertices $\Delta\ge M/K$, so $r^{4a}\le K/2$ and $u\le a/2\le\log_2K/(8\log_2r)$. PROVED under the paper's packing; it is a property of that packing, not of all deformations. Thus both methods have exponent $(\log K)^{-c}$ in the *same* variable $K$, and $K\le n$.

### 2.2 Sequential hybrids

**Proposition 2.2.** In $\mathfrak F$, let $H_j$ be $j$ $A$-levels above one $O$-level applied at $K_{\rm base}=K_{\rm top}^{2^{-j}}$, $0\le j\le J=\log_2\log_2K_{\rm top}-O(1)$. Then
$$e(H_j)=\Theta\big((\log K_{\rm top})^{-\gamma}\,2^{-j(1-\alpha-\gamma)}\big)=(\log K_{\rm top})^{-[\gamma+\frac jJ(1-\alpha-\gamma)]+o(1)},$$
and every member of $\mathfrak F$ has $e\ge c\,(\log K_{\rm top})^{-\max(\gamma,1-\alpha)}$. There is no interior optimum. For $\alpha=\gamma=\tfrac12$ the exponent is $\tfrac12$ for every $j$.

*Proof.* $j$ $A$-levels multiply by $2^{-j(1-\alpha)}$ up to the factor $\prod(1+3\zeta/\rho)\le e^{3/8}$ and additive $3/K_i$ terms, negligible since $K_i\ge K_{\rm base}$. The base contributes $\Theta((2^{-j}\log K_{\rm top})^{-\gamma})$. For a general member take the topmost $O$-level, with $j$ $A$-levels above it. Then $e\ge2^{-j(1-\alpha)}c_O(2^{-j}\log K_{\rm top})^{-\gamma}$, and $2^j\in[1,\log K_{\rm top}]$ gives the bound. With no $O$-level, $e\ge\tfrac12\rho^J$. $\square$

Check (`hybrid.py`, recurrence (40) with the base replaced, $\log_2K_{\rm top}=2^{40}$): effective exponents for $(\alpha,\gamma)=(\tfrac12,\tfrac12)$ are $0.500,0.491,\dots,0.491$ over $j=0..35$; for $(0.4,0.5)$ they rise linearly $0.500\to0.578$; for $(0.5,0.6)$ they fall linearly $0.600\to0.503$.

The reverse order ($O$ on top, $\mathcal A$ on the children of size $M/8$) gives $e=\theta+\tfrac18e_{\mathcal A}$, a sum, hence exponent $\min(\gamma,1-\alpha)$.

Exchange rate. One $A$-level gains $2^{1-\alpha}$ and costs the $O$-base $2^{\gamma}$ because it halves $\log K$. At $\alpha=\gamma=\tfrac12$ the two are equal. This is the precise sense in which the two methods cannot be stacked.

UNPROVED DEPENDENCY for the upper-bound half ($H_j$ is an actual algorithm): that the OpenAI contraction theorem applies to the inner $(K,\lambda)$-clique of $\mathcal A$ (bipartite subdivision, node tables as entry oracles, precision $P_0\le Cs$). Not checked. The lower-bound half does not need it.

### 2.3 Intimate hybrids

(a) *OpenAI pieces inside an $A$-level.* A grid crossing of $\lambda$-bit edges is a packet of $L=2\lambda$ slots with one unequal coordinate. Its expansion has $\exp\Theta(\lambda/\sqrt u)$ terms per crossing, each of rank one. In $\mathcal A$'s accounting this is the point $(\theta,\rho)=(\Theta(u^{-1/2}),0)$ against $(O(\log\lambda/\lambda),2^{-1/2})$. It is an $O$-level. Mixed use (a fraction $x$ of the bits of each edge treated by $\mathcal O$, the rest by $\mathcal A$, pieces $A_s\otimes B_\beta$) gives the level map $e\mapsto(1-x)\rho_Ae+x(\theta_O+\rho_Oe)$, affine in $x$, so the minimum is at $x\in\{0,1\}$. Moreover for $0<x<1$ the $\mathcal O$ part does not decouple anything, because the $\mathcal A$ bits still cross the cut, so the true cost is no better than this convex combination. Reduces to Proposition 2.2.

(b) *Anthropic compression inside $\mathcal O$.* The bottleneck of $\mathcal O$ is the number of monomials. Replacing the enumeration by a sum over a register wire of $\log N(P)=\Theta(M/\sqrt u)$ bits moves the cost from $\theta$ to rank without changing it, and destroys the independence of the $r$ children, whose total size is $6M>M$. No gain.

(c) *Fock pieces with 2-adic truncation, or $T$-interpolation over $s$.* Ill-defined, for two exact reasons. The pieces $A_s$ are integer tensors with $\sum_sA_s=h!\cdot$crossing and no divisibility hierarchy in $s$, so no truncation modulo $2^p$ discards terms. And different terms $\iota:\mathcal R\to I$ are contracted in different directions (row or column chosen per term), so they are not the coefficients of one polynomial in $T$ computed by one contraction.

**Verdict.** NO IMPROVEMENT FOUND IN {sequential $A^j\!\circ O$, $O\circ A$, bit-split product pieces, register wires, truncated Fock pieces}.

---

## 3. Is $\alpha=\tfrac12$ forced?

### 3.1 Anthropic side

What is needed (Appendix B/H): a graded space $V$, operators $a[r]$ of degree $r$ for $a\in V$, exchange identity (Lemma 9(a), locality of finite order), support (9(b)), and a perfect pairing $a_\mu[-h]b_\nu=h![\mu=\nu]$ on $V_h$ (Lemma 10). L2 removed $\mathbb Q[t_1,t_2,t_4,\dots]$. Two general statements.

**Proposition 3.1 (an exact Heisenberg or Clifford pair forces $\alpha\ge\tfrac12$).** Let $V=\bigoplus_{E\ge0}V_E$, $0\ne\Omega\in V_0$, and operators $A_r$ (degree $-r$), $B_r$ (degree $+r$), $r\ge1$, with $A_r\Omega=0$ and either $[A_r,B_s]=c_r\delta_{rs}$ or $\{A_r,B_s\}=c_r\delta_{rs}$, $c_r\ne0$. Then $\dim V_E\ge q(E)$, the number of partitions of $E$ into distinct parts, so $\log\dim V_E\ge(\pi/\sqrt3-o(1))\sqrt E$.

*Proof.* For $\mu=(\mu_1>\dots>\mu_k)$ put $B^\mu=B_{\mu_1}\cdots B_{\mu_k}$, $A^\mu=A_{\mu_k}\cdots A_{\mu_1}$. Moving each $A_r$ to the right through $B^\nu\Omega$ with the (anti)commutator gives $A^\mu B^\nu\Omega=\pm\prod c_{\mu_i}[\mu=\nu]\,\Omega$ for strict $\mu,\nu$ of the same weight, since an $A_r$ with $r\notin\nu$ reaches $\Omega$ and each part occurs once. So the $B^\nu\Omega$ are independent. $\square$

**Proposition 3.2 (growth–locality tradeoff for sub-Heisenberg algebras).** Let $S\subseteq\mathbb Z_{>0}$, $\mathcal B_S=\mathbb Q[t_j:j\in S]$, $J_S(\omega)=\sum_{|r|\in S}\nabla_r\,\omega^{-r-1}$ with $[\nabla_k,\nabla_{-l}]=k[k=l]$. Suppose a nonzero polynomial $P(\omega_1,\omega_2)$ satisfies $P\cdot[J_S(\omega_1),J_S(\omega_2)]=0$ (an exchange identity of finite order; $P=(\omega_1-\omega_2)^H$ is ordinary locality). Then $S$ is empty, or $S$ differs by a finite set from a finite union of arithmetic progressions. In the second case $c_1\sqrt E\le\log\#\{\text{monomials of weight}\le E\}\le c_2\sqrt E$, i.e. $\alpha=\tfrac12$. Ordinary locality holds iff $S=\mathbb Z_{>0}$ or $S=\emptyset$.

*Proof.* $[J_S(\omega_1),J_S(\omega_2)]=\sum_{r\in\mathbb Z}f(r)\,\omega_1^{-r-1}\omega_2^{r-1}$ with $f(r)=r\,[\,|r|\in S]$. This is homogeneous of degree $-2$, so each homogeneous component of $P$ annihilates it; take a nonzero one, $\sum_ic_i\omega_1^{H-i}\omega_2^{i}$. The coefficient of $\omega_1^{-m-1+H}\omega_2^{m-1}$ gives $\sum_ic_if(m-H+i)=0$ for all $m\in\mathbb Z$, a linear recurrence with constant coefficients (after discarding zero end coefficients). By Skolem–Mahler–Lech the zero set $\{r>0:r\notin S\}$ is a finite set together with finitely many arithmetic progressions, hence so is $S$. A nonzero $f$ of finite support satisfies no such recurrence, so a finite $S$ is empty. If $S\supseteq\{b+qk:k\ge k_0\}$, subsets of the first $J=\lfloor\sqrt{E/(2q)}\rfloor-k_0-b$ elements give $2^J$ monomials of weight $\le E$; the upper bound is $p(E)$. For $P=(\omega_1-\omega_2)^H$ the recurrence is $\Delta^Hf=0$, so $f$ is a polynomial equal to $r$ infinitely often or zero. $\square$

Computation (`locality_growth.py`). Linear complexity of $f$ on $[1,N]$, $N=100,200,400$: all $2,2,2$; even $4,4,4$; $\{1,4\}$ mod 5 $10,10,10$; $3$ mod $7$ beyond 20 $31,31,31$; powers of 2, squares, cubes, primes, $\lfloor k^{1.5}\rfloor$ all $N/2$ (maximal). Local growth exponents $\log_2(\ln p_S(\le2E)/\ln p_S(\le E))$ at $E=8000$: $0.51$ for all periodic sets (0.555 for the shifted one, still converging), squares $0.364$ (limit $\tfrac13$), cubes $0.296$ ($\tfrac14$), $\lfloor k^{1.5}\rfloor$ $0.419$ ($0.4$), powers of two $0.219$ ($0$). Every set with $\alpha<\tfrac12$ tested has no recurrence of order $<N/2$, as the proposition requires.

Scope. Proposition 3.2 covers subalgebras generated by a subset of the modes of one current, and uses only the case $a=b=$ generator of the exchange identity. It generalises L2 Proposition 2 (lacunarity is the obstruction, as the L2 audit said) and it permits even modes. It does not cover algebras that are not sub-Heisenberg.

**Conjecture GL (growth–locality).** Let $V=\bigoplus_{E\ge0}V_E$ be a graded $\mathbb Q$-vector space with $\dim V_E<\infty$, $V_0=\mathbb Q\Omega$, $\dim V=\infty$, with fields $Y(a,\omega)=\sum_ra[r]\omega^{\cdot}$, $a[r]$ of degree $r$, such that (L) for all homogeneous $a,b$ some $H$ has $(\omega_1-\omega_2)^H[Y(a,\omega_1),Y(b,\omega_2)]=0$, and (P) for infinitely many $h$ the form $(a,b)\mapsto$ coefficient of $\Omega$ in $a[-h]b$ is nondegenerate on $V_h$. Then $\liminf_E\log\dim V_E/\sqrt E>0$.

If GL holds, the Appendix-B mechanism has $\alpha\ge\tfrac12$, hence $\rho\ge1/\sqrt2$, for every algebra of vertex type. Evidence: Propositions 3.1, 3.2; Heisenberg, free fermions, difference-2 (Rogers–Ramanujan) characters all have $\alpha=\tfrac12$. Commutative vertex algebras with small growth (e.g. $\mathbb Q[x]$, $T=0$) fail (P). No proof. GL does not bound piece families that are not of this type (SSEL only gives $\rho\ge\tfrac12$).

### 3.2 OpenAI side

**Lemma 3.3 (modes are bounded below by the Smith profile).** Let $B$ be the off-group block of $W(t+\alpha\zeta)$ in one packet, with elementary divisors $2^{e_1}\le2^{e_2}\le\cdots$ over $\mathcal O$. If $B\equiv\sum_Zc_Z\otimes L_Z\pmod{2^p}$ with integral $L_Z$ and $c_Z\equiv0\pmod{2^{w_Z}}$, then $\#\{Z:w_Z\le w\}\ge\#\{k:e_k\le w\}$ for all $w<p$.

*Proof.* Modulo $2^{w+1}$ only the $Z$ with $w_Z\le w$ survive, so the image of $B$ lies in a module with that many generators. Over the chain ring $\mathcal O/2^{w+1}$ submodules need no more generators, and the image of $B$ needs exactly $\#\{k:e_k\le w\}$. $\square$

**Computation (`smith_profile.py`, exact rationals).** For $a=3,4,5$ (all of $t\in\{1,2,3,4,6,-1\}$, $\zeta\in\{1,3\}$) and $a=6$ ($t\in\{1,2,4\}$, $\zeta=1$), the block with slot bit $i$ equal to $0$ has full rank $L/2$ and
$$e_k=(a+1-i)+2\big(k'+v_2(k'!)\big),\qquad k'=\lfloor k/2^i\rfloor,\ 0\le k<L/2 ,$$
e.g. $a=6,i=0$: $e_k-7=0,2,6,8,14,16,20,22,30,\dots,114$. So $e_k\approx4k/2^i$, the profile is linear ($\kappa=1$, $\alpha_O=\tfrac12$), and by Lemma 3.3 every linear-mode expansion of the Cauchy block has $\ge2^i(w-a)/4$ modes of weight $\le w$ per block. The paper's bound $2^i$ per weight is tight up to the factor $4$. Using Smith modes would divide $g$ by $4$ and halve the constant in $\exp(O(M/\sqrt u))$; the exponent $\tfrac12$ is unchanged. The closed formula is observed, not proved (UNPROVED for $a>6$ and for $\zeta\in\mathcal O\setminus\mathbb Z$).

What would give $\alpha_O<\tfrac12$. By (1.1), a deformation $W(T)$ (polynomial, $W(0)=I$, $W(t)$ group-local, integral at scale $\alpha$) whose off-group blocks have profile $\#\{e_k\le w\}=O(2^iw^{\kappa})$, $\kappa<1$, on the range $w\lesssim D/\sqrt u$. Known obstructions. (1) The colleague's theorem: for any exact recovery on the nodes $S$ at degree $M(2L-1)$ some $t$ has loss $\ge\tfrac{3M}{8a}D_t$, so the budget $P$ cannot be reduced; it depends on the degree, not on the deformation. (2) A weak proved bound: if a $k\times k$ off-group block of degree $d$ in $T$ equals $I$ at $T=0$, and is integral at the points $t+\alpha\zeta$, then among any $kd+1$ values $\zeta$ with pairwise unit differences there is one at which it has at least $k\big(1-d(a+1-i)/(w+1)\big)$ elementary divisors of valuation $\le w$. (Proof. Otherwise $\det B(t+\alpha z)$, of degree $\le kd$ in $z$, has all coefficients of valuation $\ge(k-m)(w+1)$ by interpolation at unit-difference points, and evaluating at $z=-t/\alpha$ gives $v_2(\det B(0))\ge(k-m)(w+1)-kd(a+1-i)>0$. $\square$) This only says that modes cannot be delayed beyond weight $\sim4La$, far above the relevant range $D/\sqrt u$. (3) Heuristic: forcing contact of order $j\approx D/(a\sqrt u)$ with the local matrix at every node raises $\deg W$ from $2L$ to $\sim L^2/(a\sqrt u)$, and the loss in (1) scales with the degree, which makes $P/w_{\min}$ larger, not smaller.

**Conjecture SP (Smith profile).** There is $c>0$ such that for every $a$, every polynomial matrix $W(T)$ of degree $\le2L-1$ on a packet with $W(0)=I$, $W(t)$ group-local in coordinate $v_2(t)$ and $W(t+\alpha z)$ integral for all $t\in S$, and every $t$ with $i=v_2(t)\le a/2$, the off-group block of $W(t+\alpha\zeta)$ has at least $c\,2^i\,w$ elementary divisors of valuation $\le a+w$ for $1\le w\le D/4$ and all units $\zeta$.

Under SP and the loss theorem, every algorithm of the Appendix-D shape with linear modes has branching $\exp\Omega(M/\sqrt a)$ at some node, for every deformation. Tested only on the Cauchy deformation.

---

## 4. Verdicts

1. Formulas of §1. $\mathcal A$: $e=\Theta((\log m)^{-(1-\alpha)})$, **verified** against (40), (56), Appendix H. $\mathcal O$: branching $\exp\Theta(Mu^{-\alpha}D^{2\alpha-1})$, **PROVED** in the stated mode model (constant for $\kappa\ne1$ not written out); the status line "OpenAI exponent is $\alpha$" is corrected. "$\alpha>\tfrac12$ helps OpenAI": **COUNTEREXAMPLE** (it destroys subexponentiality).
2. Common family: **exists** as Definition 2.1, with common resource $\log K$ (**PROVED** for $\mathcal O$ under the paper's packing; for $\mathcal A$ cited from SSEL, grid setting).
3. Hybrids: exponent $\gamma+\tfrac jJ(1-\alpha-\gamma)$, best $\max(\gamma,1-\alpha)$, **PROVED** in $\mathfrak F$ (Proposition 2.2). **NO IMPROVEMENT FOUND IN** {$A^j\circ O$, $O\circ A$, bit-split products, register wires, truncated Fock pieces}. **UNPROVED DEPENDENCY**: applicability of the OpenAI theorem to $\mathcal A$'s inner cliques (needed only for the upper bound of $H_j$).
4. $\alpha=\tfrac12$ forced? **PROVED** for sub-Heisenberg algebras with a finite-order exchange identity (Proposition 3.2, depends on Skolem–Mahler–Lech, cited unverified) and under an exact Heisenberg/Clifford pair (Proposition 3.1). **Computed** for the Cauchy deformation, $L\le64$ (Smith profile linear). In general **open** (Conjectures GL, SP).
5. The question as posed: **NO IMPROVEMENT FOUND**; no member of $\mathfrak F$ with the known level types beats $\tfrac12$.

Remaining risks. $\mathfrak F$ is my abstraction; levels with memoised tables, several inner pairs, or non-linear modes are outside it. The Smith formula is an extrapolation from $a\le6$. Proposition 2.2's $O$-resource is specific to `lem:tensor-packets`.

## 5. Open statements that would move the exponent, by tractability

1. **Prove the Smith formula** $e_k=(a+1-i)+2(k'+v_2(k'!))$ for the Cauchy block (binomial basis in the tile index; expected routine). Gives a factor-2 constant improvement of $\mathcal O$ and a proved $\alpha_O=\tfrac12$ for that deformation.
2. **Conjecture SP for degree $\le2L-1$**, or a counterexample deformation with sublinear profile below weight $D/\sqrt u$. A counterexample would by (1.1) give a power saving and must be checked by an exact run on a small network before anything is claimed. First test: search integral deformations for $L=8,16$ by linear algebra over $\mathbb Z/2^w$.
3. **Proposition 3.2 for several currents** (finitely many generating fields with mode sets $S_c$ and a pairing matrix). Expected to follow from the same recurrence argument entrywise; would close all "drop generators" variants.
4. **Conjecture GL** in the strongly finitely generated case (find a pair with central leading commutator and apply a spaced-parts version of Proposition 3.1).
5. **Applicability of the OpenAI theorem to $\mathcal A$'s inner cliques.** Would make $H_j$ an algorithm, confirming the flat line at $\tfrac12$; cannot improve it.
6. **A level type outside $\mathfrak F$** whose resource is not $\log K$ (packing with $u\gg\log K$, or an $A$-level with $K_{\rm inner}\gg\sqrt{K_{\rm outer}}$, i.e. `beyond-scheme-floor.md` Theorem 4.3 for adaptive grouping). This is the only item that could change the answer to the question, and the least tractable.
