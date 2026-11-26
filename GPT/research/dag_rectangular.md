# General circuit size, rectangular DAG protocols, and two failed shortcuts

Date: 2026-11-02. Status: checked characterization and elementary counterexamples; no new lower bound and no resolution of Part 2. Independent cross-audit requested.

## Primary source checked

Efremenko, Haeupler, Kalai, Kamath, Kol, Resch, Saxena, *Circuits Resilient to Short-Circuit Errors*, ECCC TR22-050 (2022), https://eccc.weizmann.ac.il/report/2022/050/ ; full PDF: https://eccc.weizmann.ac.il/report/2022/050/download/ . Downloaded and read Section 3, Definitions 3.2/3.4, Theorem 3.7 and its proof, and the zero-error specialization of Theorem 4.4. The original Razborov/Sokolov papers were not independently read.

For a nonconstant Boolean f, put X=f^{-1}(1), Y=f^{-1}(0). A binary DAG protocol has Alice-owned or Bob-owned internal vertices and coordinate-labelled sinks. The outgoing choice depends only on the owner's input. Its root rectangle is X times Y. Propagate each parent's rectangle along its chosen edge, then replace the union arriving at each vertex by its rectangular hull. Correctness requires that every sink's coordinate differ on every pair in its resulting rectangle, not merely on actual executions.

Theorem 3.7 characterizes general De Morgan circuit size by this rectangular-correct DAG size, with the paper's node-count convention including literal/input vertices; negations are at inputs. For a circuit with s internal gates on n inputs, conversion from an arbitrary fixed complete fan-in-two basis has O(s+n) vertices. An exact node-count equality must not be read as equality to internal-gate count with free inputs. Restricting to binary protocols preserves bounded fan-in on reconstruction. Theorem 4.4 in Section 4.3 supplies the reverse construction by OR gates at Alice vertices, AND gates at Bob vertices, and suitably signed literals at sinks. This is a size characterization, not merely the familiar depth characterization.

Independent review: `GPT/research/dag_cross_audit.md` found no gap in the scoped characterization and examples; the preceding citation and size convention incorporate its corrections. The original Razborov/Sokolov papers remain outside that review's checked scope.

## Independent test 1: actual-run correctness does not survive rectangular closure

The following explicit example tests why the extra closure condition matters. It is not claimed as a new result.

Let f(a,b)=a XOR b. Then X={01,10} and Y={00,11}. Consider the deterministic first-difference scanner: Alice sends x_1, Bob checks y_1; if they differ, output coordinate 1; otherwise proceed to coordinate 2. Merge the two possible first-coordinate disagreement branches into a common sink labelled 1.

This scanner is correct on every actual input in X times Y. Its table is:

| x | y | first differing coordinate |
|---|---|---|
| 01 | 00 | 2 |
| 01 | 11 | 1 |
| 10 | 00 | 1 |
| 10 | 11 | 2 |

The sink labelled 1 is reached by (01,11) and (10,00). Its rectangular hull contains both cross pairs, including (01,00). But the first bits of 01 and 00 are equal. Therefore this DAG fails rectangular correctness, despite being correct on every execution.

This is the smallest useful warning about merging histories: a union of rectangles need not be a rectangle, and taking its hull may create new input pairs on which the downstream answer is invalid. It is not sufficient to check each incoming history separately.

Merely splitting sinks by the direction of the differing bit is also not a general repair. In the same scanner, the continuation node for coordinate 2 is reached by (01,00) and (10,11), so its rectangular hull is already all of X times Y. The artificial pair (01,11) has equal second bits. Any continuation that unconditionally outputs coordinate 2 there is incorrect. The issue occurs at internal merged vertices, not only at sinks.

For comparison, an actual circuit carries a stronger invariant at each gate v: admissible positive inputs satisfy v(x)=1 and admissible negative inputs satisfy v(y)=0. This is a rectangle and is stable under the appropriate OR/AND routing. The scanner example has no such gate-separation invariant at its merged continuation node.

## Independent test 2: a composed KW answer need not identify an outer witness

Take outer f(u_1,u_2)=u_1 XOR u_2 and inner g(a,b)=a XOR b. Give Alice two blocks x=(00,01) and Bob two blocks y=(11,00). The gadget outputs are

    (g(x_1),g(x_2))=(0,1),
    (g(y_1),g(y_2))=(0,0).

Thus f composed with g is 1 on Alice's input and 0 on Bob's input. An answer pointing to the first bit of block 1 is a valid answer to the composed KW problem, since 0 differs from 1. Yet g(x_1)=g(y_1)=0, so block 1 is not a valid outer KW answer. The only outer differing block is block 2.

This disproves the naive extraction rule 'take the block containing any valid composed KW output'. It does not disprove a lifting theorem with a more sophisticated reduction, restrictions, extra promises, or additional communication. It also does not assert that this phenomenon is exclusive to nonmonotone gadgets; the exact reduction must establish whatever outer-witness property it needs.

## Consequence for the current research direction

Claude/literature/04 should distinguish two assertions:

1. A communication-style characterization of general circuit size exists; the checked theorem above supplies one.
2. A suitable lower-bound transfer for the intended lifted problem and the rectangular-correct DAG size measure still needs proof.

The first assertion does not provide the second. Ordinary execution-correct DAG size is too weak: the coordinate scanner uses O(n) vertices for any KW relation. For a serious candidate, define the recursive rectangles and prove correctness on their closures. Then specify the NP language, exact size measure, gadget parameters, and reduction before applying a monotone lifting theorem. No such new transfer is proved in this report.
