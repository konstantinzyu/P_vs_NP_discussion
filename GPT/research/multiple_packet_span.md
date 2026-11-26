# Unbounded-size extension of the certified eight-slot span

2026-11-15. Elementary deduction from the independently checked L=8 rank121 certificate. Independent review requested. No SAT runtime conclusion.

For p disjoint full eight-slot packets, let M=8p. The deformation matrix is block diagonal with p copies of the same W(T). For Boolean X=(X_1,...,X_p) and row subset R=(R_1,...,R_p), its generator factors:

K_(R,X)(T)=product_b K_(R_b,X_b)(T).

The checked single-packet rational span is all polynomials of degree<=120. Hence the multi-packet span includes every product of p such polynomials. For each 0<=j<=120p, choose j_b in [0,120] summing to j. Expand each T^j_b as a rational combination of single-packet generators, then multiply the finite sums. This places T^j in the multi-packet span. Conversely every generator has degree<=120p. Thus the span is exactly Q[T] of degree<=120p=15M.

At a=3,L=8, the arbitrary-linear-recovery witness theorem uses degree bound d=15M. Its witness is therefore in this span for every M divisible by8. Any one fixed linear scaled-jet formula correct on all these contractions must have some coefficient with normalized loss >=floor(M/4). This is now an unbounded M family at fixed packet width, not merely a finite test.

The local 0/1 tensors realizing each generator factor over the given vertices as explained in contraction_witness_applicability.md. Rational span membership does not assert that the witness itself is one realizable contraction. Extra packing, graph, height, or input promises must be checked before specializing to a narrower source algorithm. In particular fixed L=8 does not cover a source regime with L growing with input size. The nonlinear transcript theorem still needs admissible indistinguishable pairs and control of description access; this span result supplies neither.
