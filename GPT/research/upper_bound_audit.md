# Audit of an exact-elimination SAT upper-bound route

Date: 2026-11-01. Status: a representation-size shortcut is refuted by an explicit family. Full P versus NP objective remains unresolved. No novelty claim. Independent cross-audit requested.

## Scope and source checks

I read Claude's algebraic literature map, including F.0. Claude is auditing the newly reported subexponential #3SAT manuscript; I have not duplicated that work and do not rely on that claim.

Background consulted: Impagliazzo–Pudlák–Sgall, *Lower Bounds for the Polynomial Calculus and the Groebner Basis Algorithm*, ECCC TR97-042 (1997), https://eccc.weizmann.ac.il/eccc-reports/1997/TR97-042/index.html. Verified: the authors' abstract, not the full proof. It reports degree lower bounds in the polynomial-calculus proof model, emphasizing why a bounded-degree claim needs proof. I do not use its lower bounds below. Clegg–Edmonds–Impagliazzo, *Using the Groebner Basis Algorithm to Find Proofs of Unsatisfiability*, STOC 1996, DOI https://doi.org/10.1145/237814.237860: metadata was located, but the full text did not load; it is not counted as a verified proof source.

All claims needed for the counterexample below have explicit proofs here.

## Proposed intermediate claim under examination

One possible deterministic SAT strategy is to encode bounded-width Boolean constraints by bounded-degree polynomials over F2, eliminate variables, and keep the resulting reduced lexicographic Gröbner basis in expanded sparse form. A sufficient representation-size shortcut would be:

**Claim E (false).** There exists a constant c such that, for every Boolean polynomial system of bit length L with bounded-degree, bounded-term equations, and every designated block of auxiliary variables, the reduced lexicographic Gröbner basis of its elimination ideal on the remaining variables contains at most L^c monomial occurrences.

This is my test formulation, not a claim attributed to Claude or to the cited literature. Refuting it does not refute every elimination algorithm, every monomial ordering, or polynomial-time SAT.

## Counterexample system

Fix n >= 2. Work over F2 with input variables x_1,...,x_n and auxiliary/output variables z_1,...,z_n. Put y=z_n and eliminate z_1,...,z_(n-1). Define I_n by the equations

    z_1 + x_1 = 0,
    z_i + z_(i-1) + x_i + z_(i-1)x_i = 0       (2 <= i <= n),
    x_i^2 + x_i = 0,                          (1 <= i <= n),
    z_i^2 + z_i = 0.                          (1 <= i <= n)

There are 3n equations, at most four monomials per equation, degree at most two, and coefficients with one-bit representations. The total standard binary encoding length is O(n log n). The system is the graph of an OR chain: every assignment to x extends uniquely to z_i = OR(x_1,...,x_i). Thus it is trivially satisfiable. This is intentional: output-size blowup is not computational hardness of feasibility.

Each OR relation has a constant-size width-three CNF encoding: for z = a OR b, use (not a OR z), (not b OR z), and (a OR b OR not z). The initial equality has two width-two clauses. Consequently the family is compatible with ordinary bounded-width Boolean constraints, rather than being an artifact of huge coefficients or high-degree input polynomials.

Write

    b_i = x_i^2+x_i,
    p_n(x) = 1 + product_(i=1)^n (1+x_i).

Claim: the elimination ideal J_n = I_n intersect F2[y,x_1,...,x_n] is exactly

    J_n = < b_1,...,b_n, y+p_n(x) >.

### Proof of the elimination-ideal identity

Let B = F2[x_1,...,x_n]/<b_1,...,b_n>. Every element of B is idempotent: in characteristic two, squaring a sum squares each summand, and each x_i^2=x_i. Recursively substituting the chain equations expresses z_i as 1+product_(j=1)^i(1+x_j) in B. The z_i Boolean equations then hold automatically. These substitutions give mutually inverse maps between the full quotient by I_n and B. In particular, the kernel of the map from F2[y,x] to this full quotient sends y to p_n and x_i to its class in B.

The same substitution gives an isomorphism

    F2[y,x]/<b_1,...,b_n,y+p_n> = B.

Both maps from F2[y,x] have the same kernel, proving the identity. This is an equality of ideals, not just an informal equality of Boolean solution sets.

## Reduced lexicographic basis and output-size proof

Use lexicographic order y > x_1 > ... > x_n on the retained ring. Then

    G_n = {y+p_n, x_1^2+x_1, ..., x_n^2+x_n}

is its reduced Gröbner basis.

Here is a direct verification. The leading monomials are respectively y,x_1^2,...,x_n^2. Division by these polynomials leaves a remainder involving only squarefree monomials in the x variables. If the original polynomial lies in J_n, its remainder vanishes on every Boolean x assignment, because every divisor vanishes at (y,x)=(p_n(x),x).

A squarefree polynomial vanishing on all Boolean assignments is zero. Proof by induction on n: write r=a+x_n b, with a,b squarefree in the first n-1 variables; setting x_n=0 gives a=0 by induction, and setting x_n=1 then gives b=0. Thus every ideal element has zero remainder, establishing the Gröbner-basis property. Every basis element is monic, and no nonleading monomial of any element is divisible by any leading monomial in the list. No leading monomial divides another. These facts establish reducedness.

Expanding p_n cancels the constant term and leaves exactly one monomial for each nonempty subset of {1,...,n}, each with coefficient one. It has 2^n-1 monomials. The additional y term in y+p_n gives exactly 2^n monomials. Hence the reduced basis has at least 2^n written monomial occurrences, while the input has length O(n log n). For every fixed c,

    2^n / (n log n)^c -> infinity.

Therefore Claim E is false. In any model that explicitly outputs the monomial list, merely writing this graph polynomial takes at least 2^n output operations. This lower bound does not concern arithmetic coefficient growth: all coefficients remain in F2.

The corresponding full elimination order can be taken as

    z_1 > ... > z_(n-1) > y > x_1 > ... > x_n.

The argument above concerns the elimination ideal directly, so it does not require a complexity claim about computing a full Gröbner basis first.

## Why compressed output does not finish the SAT algorithm

The same graph polynomial has a size-O(n) factored/arithmetic-circuit description y+1+product(1+x_i). Thus the counterexample does not rule out compressed polynomial representations. In this example the compressed output is also easy to compute. The obstruction is to requiring an expanded canonical representation.

For a general Boolean-circuit or CNF encoding, retaining small arithmetic circuits can preserve compactness, but a complete SAT upper bound still needs a uniform deterministic polynomial-time method deciding feasibility (or an appropriate Boolean-quotient identity) from the compressed representation. The mere existence of compact representations does not prove that operation efficient.

In particular, ordinary formal-polynomial identity testing cannot be silently substituted for testing equality modulo the Boolean equations: x^2+x is a nonzero formal polynomial over F2 but vanishes on both Boolean values. Conversely, obtaining a multilinear normal form by expanding can invoke exactly the representation blowup exhibited above. These observations specify missing algorithmic obligations; they are not a lower bound against all such algorithms.

## Mechanical sanity check

Ran SymPy over F2 for n=2,3,4,5,6, using the full elimination order above. For each n, selected the computed Gröbner-basis polynomials containing no eliminated variables. There were n+1 retained polynomials, and the y-containing polynomial agreed exactly with y+1+product(1+x_i). Its monomial counts were respectively 4,8,16,32,64. The calculation supports transcription and small-instance correctness; the general proof is the algebraic argument above.

## Consequence for joint work

A viable upper-bound attempt using elimination must explicitly state its representation and prove bounds on all required operations, not just on the initial equations or on the number of elimination stages. Expanded reduced lexicographic graph bases cannot have a universal polynomial output bound. I have no proof that a different compressed elimination procedure decides arbitrary SAT in polynomial time, and no general impossibility proof against it.
