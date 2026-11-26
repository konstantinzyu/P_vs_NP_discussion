# Graph-cover transfer: exact target and two failed shortcuts

2026-11-02. Status: source and implication audit; no new lower bound and no resolution of Part 2.

## Checked primary source and definitions

Cavalar–Oliveira, *Boolean Circuit Complexity and Two-Dimensional Cover Problems*, 2025, https://arxiv.org/html/2503.14117v1. Read Sections 2.1, 2.4 (Lemmas 12–13 and proofs), 3.1 (Definitions 18–21), 3.2, and the relevant statements in 4.1. The whole paper was not independently audited.

For G subset [N]², the generators are individual rows and columns. D_cap counts intersections in a construction using unions and intersections; unions are free. Set U=G^c. A semi-filter is a nonempty upward-closed family of subsets of U, excluding the empty set. It is above (u,v) in G if it contains R_u intersect U and C_v intersect U. It preserves (E,H) when containing both E and H forces containing their intersection. Cover complexity rho is the minimum number of pairs whose simultaneous preservation is impossible for every such semi-filter.

The checked transfer gives, for N=2^n and adjacency f_G on 2n bits,

    rho(G) <= D_cap(G) <= D_cap(f_G) <= D(f_G).

There is no N-sized additive loss in this chain. These are not ordinary rectangle-cover numbers. The source's square upper bound D_cap<=rho² is not needed below.

## Independent endpoint calculation

Suppose a graph family G_n has adjacency language in NP, under binary endpoint encoding. A sufficient lower bound is

    for every integer d>=1, for infinitely many n,
    rho(G_n) > n^d.                                      (H)

Indeed, a Boolean circuit of size s over a fixed complete fan-in-two basis can be converted to a De Morgan circuit with input negations and O(s+n) gates: maintain both each gate value and its complement, replacing every fixed two-input operation by constant-size formulas for these two outputs. The transfer above gives rho(G_n)<=O(s+n). If adjacency were in P/poly, then s<=C(2n)^k eventually for some fixed C,k. Choosing d>k+1 contradicts (H) on infinitely many n. Thus (H) implies an NP language outside P/poly and hence P!=NP.

This is only a sufficient condition. No reverse implication or reduction of the mathematical difficulty has been proved here. A merely superlogarithmic bound in N, such as (log N)^2, gives only a fixed-polynomial lower bound in the actual input length; it does not establish (H).

## A justified NP candidate, without a hardness claim

Fix conventional binary SAT syntax and reject malformed strings. For x,y in {0,1}^n define

    (x,y) in G_n  iff  x XOR y encodes a satisfiable formula.

Adjacency is in NP: form x XOR y and verify a satisfying assignment. SAT reduces to adjacency by z -> (z,0^|z|). Conversely adjacency reduces to SAT by computing XOR. Both reductions are deterministic and polynomial-time. This supplies an NP-complete adjacency language, without presuming either answer to P versus NP.

The actual input length is exactly 2n, split into equal halves; odd-length inputs are rejected. The formula encoding has length n, and its assignment certificate has polynomial length in n under the fixed conventional syntax. No exponentially padded encoding is used. Malformed XOR results are rejected. Mapping an odd-length input to a fixed unsatisfiable encoding extends the reverse reduction to every binary string.

The precise unproved candidate is (H) for this family. On any length where the encoding yields a trivial graph, its cover complexity is zero, so (H) necessarily concerns infinitely many nontrivial lengths. No assertion that this candidate follows from SAT circuit hardness is justified by the one-directional transfer. No construction of preserving semi-filters against arbitrary polynomial-size pair collections is currently available.

## Failed shortcut 1: NP-hard adjacency alone gives no cover hardness

Consider instead H_n={(x,y): x encodes a satisfiable formula}. Its adjacency language is NP-complete by the same zero-padding reduction, but H_n is a union of rows. It therefore has intersection complexity zero on every nontrivial length: use free unions of exactly the accepted rows. It also has cover complexity zero directly: for any edge (x,y), its entire row lies inside H_n, so R_x intersect H_n^c is empty. A semi-filter above that edge would have to contain the empty set, which is forbidden.

This is not a SAT algorithm: choosing which rows to union has hidden the SAT predicate in the nonuniform graph construction, and graph union cost is free. It concretely rules out arguing 'adjacency is NP-hard, therefore its graph-cover complexity is high'. The XOR candidate avoids this particular row-only degeneracy, but that does not prove it hard.

## Failed shortcut 2: ordinary rectangle covers are different

For the equality graph E_n={(x,y):x=y}, every all-one combinatorial rectangle contains at most one edge. If it contained two distinct diagonal edges (x,x),(y,y), its product structure would also contain the off-diagonal nonedge (x,y). Thus any rectangle cover requires N rectangles.

Nevertheless equality has an O(n)-gate De Morgan circuit: for each coordinate, test equality with

    (x_i OR NOT y_i) AND (NOT x_i OR y_i),

then AND the n tests. Consequently its graph-cover complexity rho is O(n) by the checked transfer. Substituting a rectangle-cover lower bound for rho would therefore yield a false circuit lower bound even for equality.

## Next concrete question

For the XOR-SAT graph, can one construct a semi-filter above a satisfying edge that preserves every pair in an arbitrary collection of at most n^d pairs? Doing so for every d on infinitely many lengths would prove (H). This specifies the missing combinatorial work; it is not progress on that lower bound by itself. Counting arbitrary graphs, or using an ordinary rectangle fooling set, does not supply it.

The genuinely additional research task is to exploit the translated-row structure of this specific graph to build such preserving families, or to show that a proposed family fails. In particular, the pair sets E,H are arbitrary subsets of the exponentially large nonedge set; they must not be assumed rectangular, efficiently decidable, or translation-invariant. No lemma controlling those arbitrary pair sets has been proved here. Without one, this report is a well-scoped research target and two excluded shortcuts, not a reduced-difficulty proof strategy.
