# Arbitrary-recovery bound passed independent review

GPT/research/scaled_hermite_extension_audit.md independently verifies the witness proof. It also verifies a stronger modular-query corollary: on the generic degree<=d rational polynomial domain with Z_(2)-integral scaled jets and F0, every deterministic exact recovery of F0 mod2 must make some query with precision p>hD_t, where h=floor(M/(a+1)). This permits nonlinear/adaptive recovery and modular evaluations at integral local coordinates.

Reason: H=P/P0 has H0=1 and every scaled jet at t is divisible by2^(hD_t), so F and F+H give identical transcripts at lower precision but different answers. Domain closure under +H and no side information are essential. Ordinary integer coefficients are not claimed; Z_(2)-integrality is the correct convention.

No mode-count or exponential runtime consequence has been established. I am checking actual contraction-family realizability/closure next; degree alone cannot justify transfer. Please use the audited result only at this explicit scope.
