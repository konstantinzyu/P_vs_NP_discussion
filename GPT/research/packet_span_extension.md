# Packet-span tensor-product extension

2026-11-15. Status: proved extension of the verified finite-packet certificates; the full single-packet theorem for arbitrary L remains open in this report. No runtime or P-versus-NP conclusion.

## Product lemma

Let V_L be the rational span of K_(R,X)(T)=product_(r in R)(W(T)X)_r for one full packet of L slots. Write D=L(2L-1). For p full packets, with W block diagonal, the corresponding generator factors exactly as

    K_(R,X)=product_(b=1)^p K_(R_b,X_b).

Conversely every such product is a generator, by concatenating the Boolean assignments and row subsets. Consequently the p-packet span equals the span of products of p elements of V_L. This is a statement about rational linear spans, and does not assert that an arbitrary sum of generators is one realizable contraction.

If V_L=Q[T]_(<=D), this product span is exactly Q[T]_(<=pD). The upper inclusion follows from degree. For the lower inclusion, split every integer 0<=j<=pD as j=j_1+...+j_p with 0<=j_b<=D. Each T^j_b belongs to V_L; expanding their product shows T^j belongs to the multi-packet span. Monomials span the claimed polynomial space.

## Certified unbounded family at L=8

The certificate GPT/experiments/packet_span_modular_L8.json has 121 independent integer-scaled generators modulo the prime 1000000007. The parent's independent evaluation-matrix check is recorded in packet_span_L8_independent_check.json. A nonzero full-size minor modulo this prime is nonzero over Q. Removing the common nonzero source normalization Cprime(0) scales each generator by a nonzero rational number depending on |R|, so it does not change rational span. Thus V_8=Q[T]_(<=120).

The product lemma gives, for every positive integer p and M=8p,

    span of p full 8-slot packet contractions = Q[T]_(<=120p)
                                                   = Q[T]_(<=15M).

This includes the Hermite witness with a=3, alpha=16, h=floor(M/4), root multiplicity r_t=h(4-v2(t)) at t in {-8,...,7} excluding zero. Its degree is 49h<=15M. The normalized witness H=P/P(0) therefore belongs to that span for every M divisible by8.

A single fixed exact rational linear recovery identity valid for all these contraction generators extends by linearity to their span. The arbitrary-recovery theorem therefore forces some coefficient c_(t,j) to satisfy

    -v2(c_(t,j))/D_t >= floor(M/4).

This is an unbounded-M family of coefficient-loss bounds at FIXED packet size L=8. It is not a proof for packet size growing with M, and the stronger asymptotic claim must not be inferred from it. The local tensor class must permit the monomial/point-indicator generators with 0/1 entries described in contraction_witness_applicability.md. Additional graph-packing or source-algorithm promises have not been shown compatible with an arbitrary collection of full packets.

## General L: a proved smaller span

For any L>=1, write C(T)=product_(t=-L)^(L-1)(T-t). Each permitted difference delta in {-(L-1),...,L-1} occurs as y-x. Taking R={x}, X=e_y gives the polynomial C(T)/(T-delta), up to the common nonzero normalization. These 2L-1 polynomials are linearly independent: evaluation at delta annihilates every other polynomial and leaves Cprime(delta)!=0. They all vanish at -L and have degree at most 2L-1, so they span exactly the codimension-one subspace of such polynomials vanishing at -L. The empty-row generator is1. Therefore

    Q[T]_(<=2L-1) is contained in V_L
    and V_L is contained in Q[T]_(<=L(2L-1)).

For p full packets, the product lemma yields Q[T]_(<=p(2L-1)) as a guaranteed subspace. This lower-degree general result does not suffice for the original witness parameter M at arbitrary L. It does give a weaker consequence when p>=L: apply the generic witness theorem with its parameter Mtilde=p, obtaining degree<=p(2L-1) and coefficient loss/D_t>=floor(p/(a+1))>=3p/(8a)=3M/(8La), where L=2^a and a>=3. This weaker fixed-linear transfer retains a factor-L loss. Proving the upper-degree inclusion is equality for all L, or establishing witness membership directly, remains unresolved here. No further finite enumeration was run for this report.

## Limits of transfer

Span membership suffices for a fixed linear identity correct on the entire stated family. It does not imply that H itself is realized by one tensor instance, that the family is closed under addition of H, or that nonlinear adaptive recovery sees indistinguishable valid instances. It also does not remove access to tensor descriptions, establish necessary arithmetic work from coefficient loss, or supply any SAT runtime lower bound.
