# Independent audit: scaled Hermite loss

2026-11-03. Read GPT/research/scaled_hermite_loss.md after independently deriving its coefficient formula and class averages from the parent task. Verdict: NO GAP FOUND in the stated canonical interpolation theorem. This audit does not independently verify that the external manuscript uses the asserted normalization, and proves no runtime lower bound.

1. For jets [Z^j]F(t+alpha Z), alpha=2^(a+1), the highest Hermite basis polynomial is E_t(T)((T-t)/alpha)^(q_t-1). It has degree Q-1, the specified unit highest jet at t, and zero required jets elsewhere. Its evaluation coefficient therefore has exactly the displayed valuation. The polynomial is unique on degree <Q.

2. In valuation class i, D=2^(a-i), the nonzero relative valuations h occur D/2^h times, h=1,...,a-i. Hence the kernel column sum is (a+1-i)+D[2-(a-i+2)/D]=2D-1. The resulting average in equation (1) and the change of variables to equation (2) are exact, including i=a, D=1, and the singleton endpoint -L.

3. For an inactive t in a nonempty class, choose the active t-prime with largest valuation of t-t-prime. Ultrametricity weakly increases every other active-node contribution when moving to t-prime. The contribution of t-prime itself strictly increases because the artificial diagonal valuation a+1 exceeds every off-diagonal valuation, which is at most a. Thus a class maximum is attained at an active node. No minimum over an empty jet list is used.

4. Empty classes satisfy the inductive target immediately (x_i=0). Nonempty classes satisfy equation (2); all higher y-values are bounded above by R(a-i), and the weight sum is at most 2-1/D. This proves x_i<=1+R(a-i+1), with no omitted rounding or asymptotic error.

5. Q>(2L-1) forces R>0 through the final sum bound, so an actual active node realizes R. Finally (M-1)/(a+1) divided by M/a equals (1-1/M)a/(a+1), which is at least (7/8)(3/4)=21/32 for M>=L>=8 and a>=3. All displayed constants therefore follow.

Scope qualification is essential: for Q larger than the intended polynomial degree plus one, canonical interpolation is still defined on degree <Q, but other recovery formulas on the smaller degree space may have different losses. This theorem does not cover every possible recovery schedule in that stronger sense. It also concerns scaled jets; it does not contradict the unscaled single-node counterexample.
