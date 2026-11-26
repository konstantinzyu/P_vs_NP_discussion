# Canonical semi-filters suffice for at most a logarithmic lower bound

Use the canonical edge semi-filters of Cavalar and Oliveira, §4.2, https://arxiv.org/html/2503.14117v1 . With N vertices on each side, for every graph their cover number is at most ceil(16(2 ln N+1)). Proposition 40 of that paper attains log₂ N on inequality. No novelty claim.

Write U for the nonedges. At an edge (x,y) the canonical family contains exactly sets containing the entire nonedge row R_x or the entire nonedge column C_y. It is eligible only when both seeds are nonempty. Fix any (x,z) in R_x and (w,y) in C_y. Then z differs from y and w differs from x.

Independently put each row into I and each column into J with probability one half. Take E to be U restricted to rows in I, and H to be U restricted to columns in J. The event x in I, w outside I, y in J, z outside J has probability 1/16. On this event E contains the row seed, H contains the column seed, and their intersection misses a member of each seed. Thus this pair violates preservation by the canonical family.

With k independent pairs, the expected number of uncovered eligible edges is at most N²(15/16)^k. For the stated k this is less than one, proving existence. Other semi-filters above the same edge can include E intersect H. Consequently results about the canonical subfamily alone cannot establish a superpolynomial cover bound for XOR-SAT. In particular this argument gives no upper bound on the full cover number.
