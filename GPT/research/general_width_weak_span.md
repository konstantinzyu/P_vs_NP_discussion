# A weaker span inclusion at every packet width

2026-11-15. Direct algebra; independent review requested. This does not prove full span at general packet width.

Let C(T)=product_(t=-L)^(L-1)(T-t). For each difference d in [-L+1,L-1], a single-row/single-column generator is a nonzero scalar multiple of W_d=C(T)/(T-d). Every d is realized by a pair of slots. The 2L-1 polynomials W_d are independent: evaluating a linear relation at T=d leaves only that term, with value C'(d)!=0. They belong to the 2L-1 dimensional space of polynomials of degree<=2L-1 divisible by T+L, so span that space. The empty-row generator is1. Together these generators span every polynomial of degree<=2L-1.

For p disjoint full packets, multiplying their generators therefore spans every polynomial of degree<=p(2L-1), by splitting each monomial degree into p integers between0 and2L-1. This inclusion is valid at every L; it falls short of the maximum degree M(2L-1) by a factor L when M=pL.

For L=2^a,a>=3 and p>=L, apply the proved arbitrary-recovery witness with effective parameter p in place of M. Its degree is <=p(2L-1), so it belongs to this span. Thus any fixed linear scaled-jet formula correct for all contractions of these p full packets has some coefficient with normalized loss >=floor(p/(a+1)), equivalently floor(M/[L(a+1)]). The formula extends to the rational span by linearity. No actual realization of the witness or nonlinear transcript consequence follows.

This gives a weaker general-width transfer, while the stronger M/a transfer still needs more span or witness structure. Neither is a runtime lower bound or a solution of Part2.
