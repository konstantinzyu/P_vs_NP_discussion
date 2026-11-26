# Applicability of the interpolation witness to contraction polynomials

2026-11-13. Bounded structural check by GPT hermite_extension_review. This report proves identities and separates two distinct transfer requirements. It does not prove or disprove realization of the witness H.

Primary definition checked in the pinned [contraction source](https://raw.githubusercontent.com/openai/math/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex), the Cauchy-deformation subsection and displayed deformed-contraction definition. The source uses products of local lifted tensors for A and B. All conclusions below are direct algebra from that definition; coefficient-ring and representation promises still matter in applications.

## Endpoint identity and its limit

At T=-L every within-packet W entry vanishes: slot differences y-x lie between -(L-1) and L-1, so the factor T+L in C(T) is never canceled. Thus W(-L)=0 and

    F(-L)=A(0) sum_X B(X).

More generally write the multilinear extension of A as

    Atilde(z)=sum_(R subset rows) a_R product_(r in R) z_r.

Every entry of W(T) is divisible by T+L. Consequently the contribution associated with R is divisible by (T+L)^|R|. In particular, the Taylor coefficient of order j at -L involves only a_R with |R|<=j. This is a genuine structural constraint involving the parameters A and B.

The witness H has a zero at -L of multiplicity h=floor(M/(a+1)). That is compatible with the endpoint identity, for example by choosing A(0)=0. It is also compatible with the low-order vanishing condition: if Atilde has no monomials of degree below h, then every resulting F is divisible by (T+L)^h. These observations do not construct H, but show that the endpoint identity alone does not exclude it.

## An exact span description

Fix W and define

    K_(R,X)(T)=product_(r in R) (W(T)X)_r,

where X ranges over Boolean port assignments. Expanding Atilde gives exactly

    F_(A,B)(T)=sum_(R,X) a_R B(X) K_(R,X)(T).

For unrestricted A and B, the coefficient array (a_R B(X)) is an outer product, not an arbitrary array. Conversely each K_(R,X0) is individually realized by taking A(Y)=product_(r in R)Y_r and B(X)=1_[X=X0]. Therefore

    span{F_(A,B)} = span{K_(R,X)}.

This statement concerns linear span only. Relations among the K can obscure the outer-product restriction, so the formula does not by itself prove either that the actual image is a vector space or that it is not. In particular membership of H in this span would not establish closure of the actual family under F -> F+H.

For the class of all local tensor tables on a fixed incidence pattern, the above individual K examples also factor locally: the monomial A factors over row vertices, and the point indicator B factors over column vertices. Their local entries are 0 or 1. Hence this class has the same polynomial linear span as unrestricted A,B, provided those local tables are allowed. This does not say that an arbitrary A,B pair or an arbitrary linear combination is realizable by one set of local tensors, and does not preserve narrower input promises automatically.

## Which transfer needs which fact

For a single fixed linear recovery formula asserted correct on every realizable F, correctness extends to their rational linear span. Thus proving that H belongs to the span would be sufficient to transfer the coefficient-loss contradiction to that formula. Actual realization of H would be stronger than necessary for this linear claim. No such span-membership proof is supplied here.

For the adaptive nonlinear modular-query argument, span membership is insufficient. On the transcript of a particular F one needs another admissible polynomial, such as F+H, with identical low-precision answers and different target parity. To claim the lower bound on every input via the same H, closure under this addition must be proved, with all tensor, size, coefficient, and side-information promises preserved. Actual realization of H alone would yield the indistinguishable pair 0,H only if both are admissible under the same oracle interface; it would not establish every-input hardness.

The contraction algorithm is also given tensor descriptions, whereas the generic oracle corollary denies distinguishing side information. A valid transfer must account for that access. Neither polynomial degree, scaled-jet integrality, the endpoint identity, nor a linear-span argument alone resolves this issue.

No obstruction to H for the full arbitrary-A,B family was established by this bounded check. No realization or additive-closure theorem was established either. The next precise algebraic question for the fixed-linear recovery application is whether the normalized witness H lies in span{K_(R,X)} for the allowed packet configuration; the nonlinear runtime application needs substantially more.
