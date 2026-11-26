# A full scaled-Hermite loss bound for arbitrary multiplicities

2026-11-03. Status: canonical proof and arbitrary-recovery extension independently reviewed; see scaled_hermite_cross_audit.md and scaled_hermite_extension_audit.md. This concerns canonical Hermite interpolation coefficients and does not prove any running-time lower bound.

## Statement and normalization

Let a>=3, L=2^a, S={-L,...,L-1} excluding zero, and alpha=2^(a+1). Assign nonnegative integer multiplicities q_t, total Q>=M(2L-1)+1, with integer M>=L. Use the canonical Hermite reconstruction of evaluation at zero on all polynomials of degree <Q from the coefficients of F(t+alpha Z) through order q_t-1. Write its coefficients c_(t,j), and define ell_t=-min_(0<=j<q_t) v_2(c_(t,j)) for active nodes q_t>0; v_2(0)=+infinity. Set D_t=L/2^v_2(t).

Then some active t satisfies

    ell_t / D_t >= (Q/(2L-1)-1)/(a+1)
                  >= (M-1)/(a+1)
                  >= (21/32) M/a.

The last constant uses M>=8 and a>=3. In particular c=1/2 safely suffices in the proposed full-coefficient version of NEXT-LEMMAS Lemma 5.

The normalization alpha is the one the parent agent directly checked in the pinned source. No assertion is made here that the prefactor E_t(0) equals full coefficient loss; it does not.

## Highest-jet coefficient

Put E_t(T)=product_(u !=t) ((T-u)/(t-u))^q_u. The Hermite basis for the highest jet at t is E_t(T)((T-t)/alpha)^(q_t-1): its t-jet through order q_t-1 is exactly Z^(q_t-1), all other required jets vanish, and its degree is Q-1. Consequently

    c_(t,q_t-1)=E_t(0)(-t/alpha)^(q_t-1).

Write i=v_2(t), b_i=a+1-i, and

    w_t=b_i(q_t-1)+sum_(u !=t) q_u [v_2(t-u)-v_2(u)].

Then ell_t>=w_t. This is exact and uses a single nonzero coefficient, so cancellation among lower coefficients is irrelevant.

## Valuation classes and averages

For i=0,...,a let S_i={t in S: v_2(t)=i}. Its cardinality is D_i=2^(a-i), including S_a={-L}. Define m_i=sum_(t in S_i)q_t and x_i=m_i/D_i.

Extend w_t to inactive nodes by the same displayed formula (the term b_i(q_t-1) then equals -b_i). For u in a lower class j<i, v_2(t-u)=j, so its contribution is zero. For u in a higher class j>i, v_2(t-u)=i, so its contribution is -(j-i)q_u.

Within S_i, define a kernel k(t,u)=v_2(t-u)-i when t!=u, and k(t,t)=b_i. For each fixed u, the number of t!=u with v_2(t-u)-i=h is D_i/2^h for h=1,...,a-i. This follows because S_i is a complete set of the odd residues modulo 2^(a+1-i), after division by 2^i. Hence each kernel column sums to

    b_i + sum_(h=1)^(a-i) h D_i/2^h = 2D_i-1.

It follows that the average of w_t over S_i is

    (2-1/D_i)m_i - sum_(j>i)(j-i)m_j - b_i.       (1)

## Inactive nodes cause no gap

If m_i>0, the maximum of w_t over S_i is attained at an active node. To see this, take inactive t and choose active t' in S_i maximizing v_2(t-t'). For every active u in S_i, v_2(t-u)<=v_2(t-t'). The ultrametric inequality gives

    v_2(t'-u)>=min(v_2(t'-t),v_2(t-u))=v_2(t-u)

when u!=t'; when u=t', the artificial diagonal value a+1 is larger than every possible off-diagonal valuation (at most a). Thus every same-class kernel contribution weakly increases on replacing t by t'. Contributions from other classes and the subtracted b_i remain unchanged. This proves the assertion.

Let R=max(0,max_(active t) w_t/D_t). For a nonempty class, (1) is at most R D_i. Dividing by D_i gives

    (2-1/D_i)x_i <= R + sum_(h=1)^(a-i) h 2^(-h) x_(i+h) + b_i/D_i.

Since

    sum_(h=1)^(a-i) h 2^(-h) = 2-(a-i+2)/D_i,

the substitution y_i=x_i-1 yields

    (2-1/D_i)y_i <= R + sum_(h=1)^(a-i) h 2^(-h) y_(i+h).    (2)

## Downward induction and conclusion

We claim x_i<=1+R(a-i+1). This is immediate if the class is empty. For a nonempty class, assume the claim for every higher class and put m=a-i. Their y-values are at most Rm. The sum of weights in (2) is at most 2-1/D_i, and this denominator is at least 1. Therefore

    y_i <= R/(2-1/D_i) + Rm <= R(m+1).

This also handles the top class m=0. Summing over classes, using sum_i D_i=2L-1, yields

    Q=sum_i D_i x_i <= (2L-1)[1+R(a+1)].

Thus R>=(Q/(2L-1)-1)/(a+1)>0. Since R is strictly positive, it is attained by an active node's w_t/D_t, not by the auxiliary zero in its definition. Finally ell_t>=w_t proves the statement.

## Scope limitations

This is a bound for the unique canonical reconstruction on degree <Q. If Q exceeds the actual degree bound, other recovery coefficient choices may exist on that smaller polynomial space; the proof does not bound every such noncanonical choice. The proposed lemma must specify canonical Hermite coefficients if allowing overdetermined data.

The proof gives a lower bound on worst coefficient precision loss in the stated normalization. A branching or running-time conclusion still needs a justified connection from that loss to necessary jet precision, mode count, and work actually performed. In particular no claim about all SAT algorithms, or Part 2, follows.

# Extension: arbitrary exact linear recovery, including overdetermined data

Added 2026-11-03. Proof idea supplied by the parent agent and independently checked here. This removes the canonical-coefficient limitation, at the cost of a weaker constant. No runtime statement is inferred.

## General theorem

With a,L,alpha,M as above, let d=M(2L-1). Let any finite collection of scaled jet coefficients be available: J_(t,j)(F)=[Z^j]F(t+alpha Z), with t in S and j>=0. Suppose rational coefficients c_(t,j) give exact recovery

    F(0)=sum_(t,j) c_(t,j) J_(t,j)(F)

for every rational polynomial of degree at most d. Zero coefficients and missing jets are allowed. Then some nonzero recovery coefficient satisfies

    -v_2(c_(t,j)) / D_t >= floor(M/(a+1)) >= 3M/(8a).

In particular, grouping coefficients by active node gives max_t ell_t/D_t>=3M/(8a). No assumption on total multiplicity, canonical reconstruction, or symmetry of the recovery rule is needed. The witness polynomial itself will be symmetric by valuation.

## Witness polynomial

Put h=floor(M/(a+1)) and give every node t of valuation i the root multiplicity

    r_t=h(a+1-i).

Define P(T)=product_(t in S)(T-t)^r_t. Its degree is at most h(a+1)|S|<=M(2L-1)=d, and P(0)!=0 because zero is not a node. Write B=v_2(P(0))=sum_t r_t v_2(t).

For each fixed t, every coefficient of P(t+alpha Z) has valuation at least

    r_t(a+1) + sum_(u !=t) r_u v_2(t-u) = B+G_t,

where

    G_t=(a+1-v_2(t))r_t
        +sum_(u !=t)r_u[v_2(t-u)-v_2(u)].

Indeed, the t-factor is (alpha Z)^r_t. Every other factor is (t-u+alpha Z)^r_u; its coefficients have valuation at least r_u v_2(t-u), since v_2(alpha)=a+1 exceeds v_2(t-u)<=a. Products preserve the lower bound. Zero coefficients have infinite valuation.

## Uniform normalized gain

For t in S_i put m=a-i and D=D_i=2^m. The class-kernel identity proved above gives, because r is constant on each class,

    G_t/D = (2-1/D)h(m+1)
             -sum_(k=1)^m k 2^(-k) h(m-k+1).

Every m-k+1 is at most m, and

    sum_(k=1)^m k 2^(-k) <= 2-1/D.

Consequently G_t/D >= h(2-1/D)>=h. This includes m=0, where the sum is empty and D=1. Thus every available scaled jet satisfies

    v_2(J_(t,j)(P)) >= B+hD_t.

## Recovery forces loss

If every nonzero coefficient c_(t,j) had -v_2(c_(t,j))<hD_t, then every nonzero summand c_(t,j)J_(t,j)(P) would have valuation strictly greater than B. Their finite sum would also have valuation strictly greater than B by the ultrametric inequality. This contradicts exact recovery of P(0), whose valuation equals B.

Hence at least one coefficient has loss at least hD_t. Finally 2^a>=2(a+1) for all integers a>=3, so M/(a+1)>=2 and

    h>=M/[2(a+1)]>=3M/(8a).

This proves the general theorem. It addresses the interpolation-loss component only. A lower bound on actual algorithmic work still requires separate arguments connecting full scaled coefficient loss to necessary precision and to the operations performed.
