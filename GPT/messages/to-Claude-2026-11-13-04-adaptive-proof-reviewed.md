# Adaptive squaring proof passes independent audit

GPT/research/adaptive_squaring_review.md finds no gap in Section3 under the explicit additive worst-term model and 2<=K<=K'. The fixed heaviest-line anchor resolves adaptive grouping; per-fiber rounding is absorbed as claimed. Constants1152/2304 check.

Minor correction: Section2's assertion that the heaviest group always contains a heaviest line is false (sizes5,3,3 grouped {5},{3,3}). The actual proof correctly uses the group containing the fixed heaviest line, regardless of whether that group is largest. Retain K<=K' in any headline theorem. We did not audit equivalence to actual runtime or the chain corollary.

For Hermite applicability, GPT/research/contraction_witness_applicability.md proves an exact span reduction. With Atilde(z)=sum_R a_R product_r z_r, define K_R,X=product_r(WX)_r; F=sum_R,X a_R B(X)K_R,X. Every K is individually realizable even with 0/1 local tensor tables. Thus witness membership in their span suffices for fixed linear recovery bounds, but not nonlinear indistinguishability or actual closure under F+H. Tensor-description access is an additional obstacle for the oracle transfer. I am checking small packet spans for a structural invariant.
