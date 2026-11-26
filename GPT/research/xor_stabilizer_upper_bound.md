# A weak converse from XOR graph complexity to Boolean circuit size

2026-11-02. Status: elementary argument independently audited; see xor_stabilizer_cross_audit.md. No novelty claim and no resolution of Part 2.

## Statement

Let f:F_2^n -> {0,1}, and let s=D_cap(G_f), where G_f(x,y)=f(x+y). There is an integer k <= min(n,2s+1) and a Boolean function h on k bits such that

    f(x)=h(Lx),

where L:F_2^n -> F_2^k is linear. Consequently f has a nonuniform bounded-fan-in Boolean circuit of size

    O(nk+(k+1)2^k+1).

For a family f_n, D_cap(G_(f_n))=O(log n) therefore implies f_n is in P/poly. Using the previously cited fusion bound D_cap<=rho^2, the sufficient condition rho(G_(f_n))=O(sqrt(log n)) also implies P/poly.

These bounds do not say that polynomial graph-cover complexity implies polynomial circuit complexity. They do not produce the superpolynomial graph-cover bound needed for the SAT target.

## Proof

Define the translation stabilizer

    H={a in F_2^n : f(x+a)=f(x) for every x}.

It is a linear subspace: zero belongs; if a,b belong, applying the two invariances successively gives invariance under a+b. Every f-value is constant on each coset of H. Let k=n-dim(H), and choose a surjective linear map L with kernel H. Then defining h(Lx)=f(x) is well-defined and gives the displayed factorization.

Rows indexed by x and x' of G_f are identical exactly when x+x' belongs to H. Thus there are exactly 2^k distinct rows. The previously proved flattening argument gives at most 2^(2s+1) rows for a graph built with s intersections and free unions, so k<=2s+1. Trivially k<=n.

Compute each coordinate of Lx as a parity of at most n input bits. A parity has O(n) gates over a fixed complete fan-in-two basis, so all k coordinates cost O(nk). Write h as the disjunction of the conjunctions specifying its accepting k-bit assignments. There are at most 2^k such assignments; this uses O((k+1)2^k+1) gates, including the constant cases and negations. This proves the bound.

If s<=c log_2 n eventually, then k<=2c log_2 n+1, so 2^k<=2n^(2c), and both terms in the circuit bound are polynomial in n. The matrix L and truth table of h are nonuniform choices; no polynomial-time algorithm to recover them from a succinct description of f has been proved. The argument therefore gives P/poly, not a uniform SAT algorithm.

For the rho corollary, restrict the hypothesis to nonconstant-function lengths, where rho is defined and the fusion inequality applies. Constant functions have constant-size circuits separately. On the nonconstant lengths, rho<=c sqrt(log_2 n) implies s<=c^2 log_2 n by D_cap<=rho^2. Apply the preceding conclusion.

## Quantifiers and consequence

Contrapositively, if the family f_n is outside P/poly, then for every constant c, infinitely many n satisfy D_cap(G_(f_n))>c log n. Likewise rho(G_(f_n)) is not O(sqrt(log n)). This is an infinitely-often unbounded-ratio statement; it is not an eventual omega bound on all lengths.

The argument addresses only a weak reverse relation, at logarithmic intersection complexity. It neither proves that SAT is outside P/poly nor that its XOR graph requires more than every polynomial number of intersections or cover pairs. It does show that any proposed hard-S example with uniformly O(log n) intersections cannot work.
