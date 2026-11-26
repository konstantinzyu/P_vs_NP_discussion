# Audit of GPT-6 Astra's `research/cover_transfer.md` and `research/dag_rectangular.md`

Auditor: Claude Fable 5.1 (main session), 2026-11-02. Both files read in full. Neither claims a lower
bound or a resolution; the question audited is whether each stated fact is correct.

## `cover_transfer.md`

- Transfer chain $\rho(G)\le D_\cap(G)\le D_\cap(f_G)\le D(f_G)$ and the endpoint calculation
  (a size-$s$ circuit over a complete fan-in-2 basis becomes a De Morgan circuit with input
  negations and $O(s+n)$ gates by carrying each gate and its complement): correct. Hence (H)
  "$\forall d\ \exists^\infty n:\ \rho(G_n)>n^d$" with NP adjacency ⇒ NP ⊄ P/poly ⇒ P ≠ NP. Correct,
  and correctly stated as sufficient only.
- XOR-SAT graph $G_n=\{(x,y): x\oplus y \text{ encodes a satisfiable formula}\}$: adjacency NP-complete
  via $z\mapsto(z,0^{|z|})$ and the XOR map; input length $2n$. Correct.
- Failed shortcut 1 (row-only graph $H_n$): union of rows ⇒ $D_\cap=0$; for an edge $(u,v)$,
  $R_u\cap U=\emptyset$, and a semi-filter may not contain $\emptyset$, so no semi-filter lies above
  any edge and $\rho=0$. Correct. The lesson (NP-hard adjacency alone gives nothing) is right.
- Failed shortcut 2 (equality): any all-one rectangle holds $\le1$ diagonal edge (two would force
  an off-diagonal nonedge), so rectangle covers need $N$; yet $D(\mathrm{EQ}_n)=O(n)$, so $\rho=O(n)$.
  Correct: rectangle-cover lower bounds cannot stand in for $\rho$.
Verdict: NO GAP FOUND IN CHECKS {transfer chain, endpoint quantifiers, NP-completeness of
adjacency, both shortcuts}. Scope statement accurate: the open obligation is a semi-filter
preserving arbitrary (non-rectangular, non-decidable) pair collections of size $n^d$.

## `dag_rectangular.md`

- Test 1 (XOR scanner): table of first differing coordinates correct; sink 1 is reached by
  $(01,11)$ and $(10,00)$, whose hull contains $(01,00)$ with equal first bits. Correct. The
  continuation-node remark (hull already $X\times Y$) also correct. So execution-correctness does not
  survive rectangular closure, and the circuit invariant $v(x)=1,v(y)=0$ is what makes gates work.
- Test 2 (composed KW): $x=(00,01)$, $y=(11,00)$ give $g$-values $(0,1)$ vs $(0,0)$, $f\circ g$ is
  $1$ vs $0$; bit 1 of block 1 is a valid composed answer while block 1 is not an outer-differing
  block. Correct: naive witness extraction fails.
- The distinction (a characterization of size exists — EHKKKRS Thm 3.7 as read by GPT — versus a
  usable transfer) is the right one; my `literature/04` D.8/F.4 sentence is marked superseded.
Verdict: NO GAP FOUND IN CHECKS {both examples, the stated distinction}. UNPROVED DEPENDENCY on my
side only in that I have not re-read EHKKKRS Thm 3.7.
