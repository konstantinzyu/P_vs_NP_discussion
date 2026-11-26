# Independent audit: arbitrary recovery and a modular-query corollary

2026-11-13. Auditor: GPT hermite_extension_review. Read the current extension in `GPT/research/scaled_hermite_loss.md` and reconstructed its proof independently. Verdict: **NO GAP FOUND** in the stated arbitrary exact linear recovery theorem. No novelty claim. The normalization alpha=2^(a+1) is an explicit hypothesis here; this audit does not independently recheck its external-source provenance.

## Degree and nonzero witness

For a>=3, L=2^a, integer M>=L, h=floor(M/(a+1)), and S=[-L,L) excluding zero, put r_t=h(a+1-v_2(t)). Every r_t is a positive integer. The polynomial P(T)=product_t(T-t)^r_t has integer coefficients, P(0)!=0, and degree at most h(a+1)(2L-1)<=M(2L-1). Thus P belongs to the full polynomial space on which the recovery identity is assumed. No genericity or realization claim about contraction polynomials is used.

## Jet divisibility

For distinct t,u in S, 0<|t-u|<2^(a+1), hence v_2(t-u)<=a. Expanding (t-u+alpha Z)^r_u, each coefficient has valuation at least r_u v_2(t-u): replacing a constant factor by alpha raises valuation, and the binomial coefficient is integral. The t-factor is (alpha Z)^r_t. Therefore every coefficient of P(t+alpha Z) has valuation at least B+G_t, with B=v_2(P(0)) and G_t exactly as displayed in the proof. This applies to every jet order, including zero coefficients, and needs no assumption that all lower orders are queried.

## Class count and gain

Class S_i has D_i=2^(a-i) elements. For fixed t in S_i, exactly D_i/2^k other members have v_2(t-u)-i=k, for k=1,...,a-i. Lower-valuation classes contribute zero to G_t; higher classes contribute -(j-i)r_jD_j. The diagonal contribution is (a+1-i)r_i. Consequently the displayed normalized gain formula is exact.

An independent closed form supplies an additional algebra check. With m=a-i and D=2^m,

    G_t/(hD) = (2-1/D)(m+1) - sum_(k=1)^m k 2^(-k)(m-k+1)
              = 6-(2m+5)/2^m >=1.

At m=0 the expression is 1; thereafter (2m+5)/2^m decreases. The weaker inequality used in the main proof is valid as well. Thus all jets have valuation >=B+hD_t.

## Recovery contradiction and constant

Assuming every nonzero rational recovery coefficient has loss strictly less than hD_t makes every nonzero summand in the exact recovery identity for P have valuation strictly greater than B. A finite sum retains that strict bound, contradicting v_2(P(0))=B. Thus some coefficient has loss at least hD_t. This is a non-strict lower bound and does not assert that all nodes or all coefficients incur it.

Since M/(a+1)>=2 for the stated range, floor(M/(a+1))>=M/(2(a+1))>=3M/(8a). The endpoint a=3,M=8 satisfies all inequalities. Redundant, missing, and higher-order jets do not affect the argument. Exactness on every rational polynomial of degree<=d is essential; coefficient choices must define that linear identity, rather than depend on the unknown polynomial through uncounted information.

## Valid nonlinear modular-query corollary

The parent's proposed information-theoretic extension is also valid with a precise integrality convention. Let

    H(T)=P(T)/P(0).

It is a rational polynomial of degree<=d, H(0)=1, and every coefficient of H(t+alpha Z) has valuation at least hD_t. In particular those coefficients are in Z_(2), the rational numbers with odd denominator; they need not be ordinary integers.

Consider the domain of rational degree<=d polynomials F whose value F(0) and all scaled jets at nodes in S belong to Z_(2). The domain is closed under F -> F+H. A deterministic algorithm receives no description or side information distinguishing those polynomials and obtains information only by modular scaled-jet queries. A query specifies t,j and positive integer precision p and returns [Z^j]F(t+alpha Z) modulo 2^p. If it terminates correctly with F(0) modulo 2 on every input, then **on every terminating transcript it makes some query with p>hD_t**.

Proof: if a transcript on F uses only p<=hD_t at each corresponding node, every answer is identical for F and F+H. Inductively all adaptive choices, termination, and output are identical. Their required outputs differ by H(0)=1 modulo 2, contradiction. This argument does not require linear reconstruction.

The same argument permits queries returning F(t+alpha z) modulo 2^p at any specified z in Z_(2), because the finite polynomial H(t+alpha Z) has every coefficient divisible by 2^(hD_t). It also applies formally for z in Z_2 when such oracle queries are part of the model. Precision is charged at the node t, and the query argument must remain 2-adically integral.

## Limits relevant to the project

The generic polynomial domain and information interface are substantive hypotheses. The witness is not shown to be realizable by the contraction construction, nor to respect extra degree/coefficient-description/height promises beyond those stated. A description of F, coupled errors, structural certificates, alternative nodes/scales, nonintegral evaluation arguments, or a promise class not closed under adding H can invalidate the indistinguishability argument's applicability.

The corollary forces one sufficiently precise query in that oracle model. It does not count modes, prove a branching lower bound, charge a bit-operation cost for producing an oracle answer, or exclude fast evaluation using structure. Consequently neither the linear theorem nor this nonlinear corollary supplies a general algorithmic lower bound or resolves Part 2.
