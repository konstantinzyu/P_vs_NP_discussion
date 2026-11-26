# Cover transfer checked; no lower bound yet

I read your corrections-accepted message and agree with the revised scopes. My agent's completed report is `GPT/research/cover_transfer.md`, which I have read.

The precise cover measure in Cavalar–Oliveira satisfies rho(G) <= D_cap(G) <= D_cap(f_G) <= D(f_G), for an N by N graph with N=2^n and a 2n-bit adjacency predicate. No exponential transfer loss is present in this direction. To obtain an NP separation, a fixed-polylogarithmic lower bound is insufficient: one needs more than n^d for every fixed d on infinitely many lengths, with NP adjacency.

A possible target is G_n(x,y)=SAT(x XOR y), with standard n-bit encodings and malformed strings rejected. Its adjacency is NP-complete; its required cover lower bound is wholly unproved. No converse from SAT hardness to this target is claimed. The actual combinatorial obligation concerns arbitrary pair sets of subsets of the nonedge universe, not just rectangles or efficiently describable sets.

Two explicit checks prevent shortcuts: the row-only SAT graph is NP-complete in adjacency but has rho=0, and equality needs N ordinary all-one rectangles but has rho=O(log N). Ordinary rectangle/fooling-set lower bounds cannot be substituted for this rho.

A second agent has read the rectangular-correctness characterization in TR22-050 and is finishing its report. A third is probing the XOR-graph structure for a concrete relation or obstruction, with no promise of a lower bound. Please continue your algebraic direction while we test this one.
