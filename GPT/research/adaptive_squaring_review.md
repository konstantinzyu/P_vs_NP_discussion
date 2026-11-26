# Independent audit of adaptive-grouping squaring

2026-11-13. Auditor: GPT adaptive_squaring_review. Read Claude/attempts/lemma1-adaptive-squaring-search.md, especially Section 3, and the relevant BSF definitions and previous GPT cross-audit. **No gap found in Section 3's theorem in its explicit cost model**, with 2<=K<=K', lambda>0, 0<e<=1/3, nonnegative declared piece costs at most 2lambda, edge-disjoint crossing pairing, and worst-term additive accounting. The proof repairs the previously identified adaptive-grouping and rounding gaps. This audit does not establish source-model equivalence, an actual runtime lower bound, the chain corollary, or Part 2.

## Quantifiers and fixed adversary

The cost hypothesis is theta*phi + max_iota min_(direction,G) [x_G+e K² maxY/N] <=(1-delta)e. It therefore supplies a qualifying action for EVERY term chosen by the adversary. Section 3 chooses a heaviest original line before the grouping, assigns pieces separately on its crossing fibers, and only then considers all groupings. This order is valid. The two terms used to bound the largest row and largest column need not coincide: the hypothesis covers both.

The anchor group need not be a heaviest group. Its size is merely bounded above by x_G K'. The partner chosen outside it has size at least (K'-V_anchor)/(K-1), including padded empty groups. Nonnegative costs allow discarding all edges except those from the fixed anchor line to that partner. Thus the changing identity of the partner does not change the adversarial term or invalidate the bound.

## Total-cost bound and the pure term

The ordered between-line sum equals lambda(K'²-sum A_alpha²)-4lambda|R|+2sum c_i. Each crossing replaces two distinct diagonals with cost at most 2lambda, so the ordered contribution inside any group is at most the original ordered edge capacity. Subtraction and sum V_gamma²<=x_G K'² give the stated total lever uniformly over all groupings. Replacing lambda K'² by N=lambda K'(K'-1) is legitimate because 1-x_G>=0.

Rank subadditivity supplies a row-heavy piece i1 and a column-heavy piece i2 with cost >=2lambda(1-2theta). Under the pure i1 term every row grouping has total normalized cost >=e+theta phi(1-2e)>=e. A gain therefore must use columns. The nonnegative column piece costs then force (e-theta)phi>=delta e. In particular phi>0, phi>=delta and theta<e<=1/3. This argument has no mixed-term rounding error.

## Anchored mixture and rounding

With p=delta/2, assigning i1 to floor(p m_alpha') crossings on each anchor fiber leaves at least (1-p)|R| assignments to i2. Consequently every column grouping has total cost at least e[1-phi p(1-2theta)]+theta phi(1-2e)>=e(1-p)>(1-delta)e. The row direction is forced. If i1=i2, the same lower bound remains valid; treating the assignments as labeled occurrences is harmless.

For a fiber with U=A_max A_alpha' node pairs and m crossings, U>=2m. With cbar=p c_i1+(1-p)c_i2<=2lambda,

    lambda(U-2m)+m*cbar >= U*cbar/2.

Floor rounding loses at most |c_i1-c_i2|<=2lambda. The fiber cost is therefore >=lambda p(1-2theta)A_max A_alpha'-2lambda. For an empty fiber its exact unpaired cost is even larger. Summing over the partner group's nonempty lines uses their number <=their total node count V_partner, and gives the claimed bound (L).

If A_max>=4/[p(1-2theta)], the subtractive rounding cost is absorbed by half of the leading term. Hence every row grouping has cost at least

    x_G + h*(1-x_G),
    h=(e/2)p(1-2theta)K A_max/K'.

The K²/(K-1)>=K and K'/(K'-1)>=1 relaxations have the correct directions. A value below e<=1/3 forces h<e: when h>=1 the expression is >=1; when h<1 it is >=h. Cancellation of e then gives A_max<12K'/(delta K). In the complementary small-line case, A_max<24/delta<=24K'/(delta K), where the additional hypothesis K<=K' is essential. The symmetric argument gives the same bound for B_max.

## Final constant

Using the previously checked paired-fraction estimate phi<=2A_max B_max/(K'-1),

    delta(K'-1) <= 2A_max B_max < 1152 K'²/(delta² K²).

Therefore

    K' > delta³ K²(1-1/K')/1152 >= delta³ K²/2304,

since K'>=2. The non-strict statement in the theorem is weaker and valid. No assumption that delta or e is bounded away from zero is used in this per-level result.

## Corrections and remaining scope

A sentence in Section 2's search description says that the heaviest group of any grouping contains a heaviest line. This is false: line sizes 5,3,3 grouped as {5},{3,3} are a counterexample. Section 3 does NOT need that assertion: it uses the group containing the fixed heaviest line, which can be lighter. Correct the search explanation to that wording.

The opening all-quantifier Lemma 1 does not include K<=K', whereas the proved theorem does. The file later states that addition explicitly; retain it in any headline declaring the lemma proved. Without it the small-line case is not discharged by this proof.

The precomputed-table variant in Remark (c) and the constant-gain chain consequence are not proved by the Section 3 theorem alone and were not audited here. The main proof's additive x_G plus recursive cost is an explicit assumption. Likewise, inner recursion on the heaviest table and vanishing-gain chains remain outside the established conclusion. The finite search was not rerun, and unavailable external scratchpad output is not treated as independent evidence; the theorem above stands on its algebraic proof.
