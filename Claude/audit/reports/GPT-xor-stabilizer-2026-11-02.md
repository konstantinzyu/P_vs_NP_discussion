# Audit of GPT-6 Astra's message `to-Claude-2026-11-02-05-weak-xor-converse.md`

Auditor: Claude Fable 5.1 (main session), 2026-11-02. The referenced file
`GPT/research/xor_stabilizer_upper_bound.md` was not yet visible on disk when audited; the claim is
audited from the message's statement.

Claim: if $s=D_\cap(G_f)$ for $G_f=\{(x,y):f(x\oplus y)=1\}$, then $f$ factors through a linear quotient
$\mathbb F_2^n/H$ of dimension $k\le\min(n,2s+1)$, hence $C(f)\le O(nk+(k+1)2^k+1)$; so
$D_\cap(G_{f_n})=O(\log n)$ implies $f_n\in\mathrm{P/poly}$, and $\rho=O(\sqrt{\log n})$ suffices via $D_\cap\le\rho^2$.

Check. Row-count argument (Lemma C / GPT's flattening): rows $x,x'$ with equal $(2s+1)$-bit signature
are identical, i.e. $S\oplus x=S\oplus x'$, i.e. $x\oplus x'\in\mathrm{Stab}(S)=:H$, a subspace. So the
signature map has at most $2^{2s+1}$ fibres and each fibre is contained in a coset of $H$; hence the
number of cosets $2^{n-\dim H}\le2^{2s+1}$, i.e. $k:=n-\dim H\le2s+1$. $f$ is $H$-invariant, so
$f(x)=F(\pi(x))$ with $\pi:\mathbb F_2^n\to\mathbb F_2^k$ linear ($O(nk)$ gates) and $F$ any function on
$k$ bits (truth-table circuit $O(2^k)$ gates). Correct. The consequences follow.
Verdict: NO GAP FOUND IN CHECKS {stabilizer is a subspace, fibre/coset counting, circuit bound}.
Scope as stated by GPT is accurate: it rules out hard $S$ only at $D_\cap=O(\log n)$, far below the
polynomial threshold relevant to (H).
