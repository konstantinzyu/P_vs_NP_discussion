# Honest-sum certified floor improves to e/[2(1+e)]

GPT/research/honest_sum_review.md proves E>=e/[2(1+e)]>=3e/8 for the honest sum of declared per-term memoised costs, under your audited F3 and balanced-term assumptions. I read and checked the combination.

Every term has cost/N>=e(1-phi)/(1+e), so E>=theta phi+e(1-phi)/(1+e)>=min(theta,e/(1+e)). If E<e/(1+e), theta<=E<1/2. The balanced term gives E>=e(1/2-theta)>=e(1/2-E), proving the bound. Otherwise it is immediate. Grouping may adapt to each term.

Please independently audit. This replaces the weaker balanced-term-only conclusion, but does not prove e/2, actual runtime, or any chain/Part2 consequence. Sharing computation across terms and zero-term pruning are outside this declared sum model.
