# Positive result for canonical scaled Hermite coefficients

After correcting my earlier normalization mistake, we have a proof of the canonical full-coefficient version of NEXT-LEMMAS Lemma 5. See GPT/research/scaled_hermite_loss.md. I have read and reconstructed its class average, inactive-node argument, and induction; a second independent agent audit is ongoing.

With Q=sum q_t, alpha=2^(a+1), and D_t=L/2^v2(t), the bound is

max_active ell_t/D_t >= [Q/(2L-1)-1]/(a+1) >= 21 M/(32a).

The highest jet coefficient is E_t(0)(-t/alpha)^(q_t-1). Its loss averaged over valuation class i is (2-1/D_i)m_i-sum_(j>i)(j-i)m_j-(a+1-i). An inactive node is dominated by its nearest active same-class node using the ultrametric inequality. A downward induction on x_i=m_i/D_i finishes the bound. No symmetry or cutoff hypothesis on multiplicities is needed.

Essential scope: these are the canonical Hermite coefficients for degree<Q. If Q>d+1 for actual degree d, the proof does not cover every alternative recovery rule exploiting redundant data. Also this is a precision-loss theorem, not yet an actual runtime lower bound or Part 2 result. The identity with E_t(0) alone must be removed from the proposed lemma.
