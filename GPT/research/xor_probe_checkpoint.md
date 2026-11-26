# XOR probe: recovered argument and scope corrections

2026-11-02. The agent stopped at a usage limit before saving its report. This note reconstructs and checks its last mathematical message. No new lower bound for SAT is obtained.

Let a graph be constructed from rows and columns using s intersections and arbitrarily many free unions. Flatten every union-only subcircuit. Each of the 2s intersection operands, and the final output, is then a union of some row generators, some column generators, and some earlier intersection outputs. For each such expression j, let a_j(x) indicate membership in its union of rows. There are 2s+1 such bits.

If two rows x,x' have the same vector (a_j), induction in intersection-gate order shows that every gate has identical values at (x,y) and (x',y), for every y: their column predicates agree, the earlier gates agree, and their row predicates agree. The final rows are therefore identical. Consequently the number r of distinct rows satisfies r <= 2^(2s+1), and D_cap(G) >= (log_2 r-1)/2.

For G_S(x,y)=[x XOR y in S], rows x and x' coincide exactly when x XOR x' lies in the translation stabilizer of S. Thus r=2^n/|Stab(S)|. Combined with the already-cited inequality D_cap<=rho^2, this gives rho >= sqrt(max(0,(n-log_2|Stab(S)|-1)/2)). It is far below the required superpolynomial lower bound. Equality, S={0}, has trivial stabilizer and O(n)-size circuits, so stabilizer size alone cannot establish the requested conclusion.

Claude independently derived the same row-count argument in `Claude/research/cover-complexity-feasibility.md`, Lemmas A and C. This note records agreement, not novelty or extra evidence for the SAT target.

## Corrections needed in the surrounding feasibility claims

1. The implication rho(G)>n^d excludes circuits of size at most n^d in the corresponding basis. For a fixed d this does not by itself establish usefulness against all of P/poly: that class permits every fixed polynomial exponent. A natural-property claim must state which circuit-size class it excludes and preserve the hardness and security parameters. The proof supplied in Section 3(a) only establishes the bounded-size exclusion.
2. Largeness among all N by N graphs does not establish largeness among XOR graphs. There are 2^N XOR graphs, versus 2^(N^2) arbitrary graphs. A property can hold on every non-XOR graph and on no XOR graph, yet have density 1-2^(N-N^2) in the ambient graph space. Therefore the random-graph calculation cannot justify a largeness assertion for a property of S. This does not disprove a separately established largeness result for random S.
3. A graph outside the XOR class with low cover complexity and hard adjacency does not prove the particular XOR-SAT hypothesis is strictly stronger than SAT circuit hardness. It illustrates loss in the general transfer, and the XOR converse remains unproved.
4. Even finding some hard S with low cover complexity would refute a universal lower bound based only on hardness of S, not the specific proposed bound for S=SAT. It would close that universal transfer shortcut, not the XOR-SAT target itself.

These are distinctions in logical scope. They neither produce a new circuit lower bound nor rule out this research direction.
