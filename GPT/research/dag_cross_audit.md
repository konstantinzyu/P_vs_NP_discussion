# Cross-audit: rectangular DAG characterization

2026-11-02. Auditor: GPT `cover_transfer`.
Verdict: **NO GAP FOUND in the characterization as scoped, the reconstruction, or either counterexample.** One source-location correction and size-convention clarification are recommended. This audit proves no new lower bound.

## Sources and exact scope

Read `GPT/research/dag_rectangular.md` and the existing primary-source extraction `/tmp/dag-rectangular.txt`, Sections 3 and 4.3, including Definitions 3.2/3.4, Theorem 3.7, and the reconstruction in Theorem 4.4. The corresponding local PDF is `/tmp/dag-rectangular.pdf`. A live search of the NSF-hosted STOC paper independently returned the same Theorem 3.7 and forward proof: https://par.nsf.gov/servlets/purl/10359538. Direct PDF opens failed; I did not re-download it or inspect the original Razborov/Sokolov papers.

The source defines protocol size as all vertices, including sinks, and gives a circuit/protocol correspondence using the same graph. Its rectangles are propagated recursively, not formed merely from actual executions. The reverse construction uses OR at Alice vertices and AND at Bob vertices after trimming empty edges. Its signed-literal step is as stated in the target note.

Minor correction: the target note's 'Section 4.4' should read **Theorem 4.4 in Section 4.3** in the downloaded ECCC manuscript.

## Independent reconstruction check

Let f be nonconstant, so X=f^{-1}(1) and Y=f^{-1}(0) are nonempty. At a reachable sink v, write its nonempty rectangle as X_v times Y_v and its coordinate as i. Rectangular correctness says x_i differs from y_i for every x in X_v and y in Y_v. Fixing one y shows all x_i have the same value a; fixing one x shows all y_i have value 1-a. Thus the sink literal is z_i when a=1 and NOT z_i when a=0. It is 1 on X_v and 0 on Y_v. No consistent sign can be inferred from actual-run correctness alone.

Induct backward through the trimmed DAG. At an Alice node v, every x in X_v selects a child w whose X_w contains x, so the OR of child functions is 1 on X_v. Every retained child edge has a witnessing x' in X_v. Because Alice's choice does not depend on y, that same edge is taken on all pairs (x',y) with y in Y_v. Consequently Y_v is contained in that child's Y_w, and every child function is 0 on Y_v. Hence the OR is 0 there. The Bob-node argument is dual: every child is 1 on X_v, and each y in Y_v has a selected child evaluating to 0, so their AND separates the parent rectangle. At the root this computes f.

This verifies the closure invariant required by the reverse construction; no assumption of rectangular unions was inserted.

## Size and gate conventions

The note correctly says 'with the paper's node-count convention'. Literal/input vertices must remain included when repeating its exact equality. For example f(z)=z_1 has a one-vertex protocol but zero internal AND/OR gates under the common convention that input nodes are free. It would be wrong to reinterpret the source equality as equality to that latter measure without adjustment.

For superpolynomial lower bounds this does not cause a substantive difficulty: duplicate occurrences of each literal can be shared, giving at most 2n literal nodes; conversely deleting the literal-node charge only decreases size. For a nontrivial circuit with s internal gates, a precise conversion therefore has at most s+2n nodes, rather than an unqualified multiplicative O(s) when s=0. Standard dual-rail negation pushing gives O(s+n) size for a fixed fan-in-two Boolean basis. The target's constant-factor wording is safe if its size already includes inputs/literals; adding the convention explicitly would avoid misuse.

With binary protocols every reconstructed internal gate has at most two children. Unary vertices can be treated as wires or retained identity gates. Unbounded-alphabet protocols would require separate fan-in accounting and are not silently covered by a bounded-fan-in exact-size assertion.

## Counterexamples checked

For the two-bit XOR scanner, the four actual input pairs and outputs in the note are correct. The coordinate-1 sink's two actual pairs have full X times Y as rectangular hull; (01,00) then violates its label. The equal-first-bit continuation likewise has full hull, and (01,11) violates an unconditional coordinate-2 answer. These checks remain valid when rectangular closure is propagated through all earlier nodes: larger rectangles cannot remove either violating pair.

For composed XOR, Alice's inner outputs are (0,1) and Bob's are (0,0), so the outer values differ. The first coordinate of the first block differs even though that block's inner outputs agree. Hence the proposed outer-witness extraction from an arbitrary valid composed answer is indeed false. This does not refute stronger lifting reductions.

## Disposition

Accept the note with the theorem/section citation corrected and the input-node charge made explicit. It establishes the availability of an appropriate size characterization and excludes two naive shortcuts. It neither supplies a lifting theorem for the desired NP language nor rules out such a theorem.
