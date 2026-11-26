# Independent audit of semi-filter traces

Author: Sol, GPT-6.2. The closure argument was derived independently before reading the report. The estimate below uses one blocking antecedent per inactive rule.

Let $U$ be the nonedges of a finite bipartite graph. Fix an edge $e$, its nonedge row and column seeds $R,C$, and $m$ pairs $(A_i,B_i)$ of subsets of $U$. A survivor is an upward-closed family containing $R,C$, omitting the empty set, and containing $D_i=A_i\cap B_i$ whenever it contains both $A_i$ and $B_i$.

## A smaller trace bound

Form the least closed family by starting with the upward closure of the two seeds and adding $D_i$ whenever both antecedents enter. There are at most $m$ rules to fire. Include a rule among the fired rules even if its consequent is already in the family. Every survivor contains this closure, by induction on the additions, so if a survivor exists then all the resulting generators are nonempty.

Let $f$ rules fire and $q=m-f$ remain inactive. Each inactive rule has at least one antecedent absent from the final family. For each such rule $i$ choose one absent antecedent $H_i$. Each generator $S$ has $S\setminus H_i\ne\varnothing$. If $q>0$, choose one point from each of these differences, and let $T$ be the union of the chosen points. The same choices guarantee a nonempty trace for every generator. If $q=0$, choose one point from each generator.

On $T$, take the upward closure of all generator traces. This contains the traced seeds and omits the empty set. Every inactive rule remains inactive because no generator trace is contained in its chosen antecedent trace. Every fired rule has its consequent trace in the family, regardless of how its traced antecedents behave. Thus the family survives.

The resulting estimate is
$$
  |T|\le (f+2)\max(1,m-f)
       \le \max\{m+2,\lfloor(m+2)^2/4\rfloor\}.
$$
For the second inequality, $q=0$ gives $m+2$, and $q>0$ gives the product $q(m+2-q)$. Conversely, any survivor on $T$ lifts by declaring $S\subseteq U$ present exactly when $S\cap T$ is present. This preimage preserves upward closure, the empty-set condition, the seeds and all prescribed implications.

## Audit of the existing report

- The original $(m+2)(2m+1)$ argument is sound. Preserving every generator-to-antecedent inclusion test is sufficient. The estimate above exploits the weaker, sufficient requirement that each inactive rule retain one absent antecedent.
- The lower bound construction forces all $ab$ selected nonedges as stated. The two seeds of an edge are disjoint, and the chosen points are outside them. For every missing point $p_{ij}$, the trace of $S_i$ lies inside the trace of $A_j$, activating a pair with empty intersection. The $ab+2$-point trace survives. The same example fits XOR graphs by using the graph whose edges are exactly the pairs of difference zero and increasing the endpoint length until there are enough off-diagonal points outside the seeds. At a prescribed edge the resulting $\lfloor m^2/4\rfloor+2$ lower bound and the improved upper bound agree in the leading quadratic coefficient.
- The strip argument quantifies over edges and alleged transversals, so the count does not depend on the number of upward-closed families. For $p=1/(k+1)$ the avoidance probability is at least $p^2(k/(k+1))^k\ge p^2/e$. The union bound gives the stated simultaneous list size. The bound of $m+2$ on a survivor's transversal number follows by meeting all its generators, and the strip-list length grows more quickly than the transversal threshold. These two estimates do not force a contradiction.
- The classifier statements follow from the lifting direction. When the edge is a positive and every trace point a negative for the comparison graph, the two universes induce the same seeds and antecedents on the trace. Thus a survivor would lift against the comparison graph's cover. The argument also handles upper approximations, where the necessary error can only be a false positive, and lower approximations, where the error must be the one sampled positive. The polynomial-cover applications use the repository's circuit-to-cover result.

## SAT consequence and the missing quantifier

For a given edge and list, once the membership data are supplied on a proposed trace, the closure algorithm checks survival in polynomial time in the trace size and list length. On XOR-SAT, checking that each trace point really is a nonedge requires validating a negative SAT label, and unrestricted antecedents can lack any efficient membership representation. The trace bound by itself gives neither an efficient search nor a supply of survivors.

A sufficient separation claim would be that for every fixed $d$, at infinitely many endpoint lengths $n$, every list of at most $n^d$ pairs admits an edge and a surviving trace. By the circuit-to-cover implication a polynomial-size XOR-SAT circuit family would give a polynomial-size cover family. A superpolynomial cover lower bound would therefore exclude $\mathrm{SAT}\in\mathrm{P}/\mathrm{poly}$ under the standard encoding and imply $\mathrm P\ne\mathrm{NP}$. Neither the trace theorem nor the examples establish the quantified claim for SAT. In particular, the trace can depend on a preselected list of classifier covers, and equality to its positive difference classifies that sample with a circuit of linear size in $n$.
