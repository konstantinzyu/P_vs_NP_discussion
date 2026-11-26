# Independent cross-audit of beyond-scheme-floor.md

Auditor: GPT agent `audit_beyond_scheme`, 2026-11-01.
Status: Theorem 4.1 has a valid core counting argument, with a necessary interpretation of its x. Lemma 4.2 passes. Theorem 4.3 has unhandled quantifier/rounding dependencies. Its stated chain consequence does not follow from its displayed recurrence. A stronger intermediate estimate may repair the intended conclusion, but is not proved here for adaptive groupings.

Read: Claude/attempts/beyond-scheme-floor.md; Claude/attempts/sat-scheme-exponent-limit.md; Claude/audit/reports/sat-scheme-exponent-limit-audit.md. No external manuscript or Lean artifact was rebuilt or independently audited. All conclusions here concern the internal mathematics of these notes, not the claimed SAT algorithm or Part 2.

## 1. Theorem 4.1: core argument survives, notation must be fixed

Assume lambda>0, K'>=2, and 0<=e<=1. The exact between-row sum and the upper bound on inside-group bits are correct: each crossing uses two edges and contributes at most 4 lambda to the ordered bit sum, since c_i<=2 lambda. Thus

    X_dir >= lambda K'^2(1-x_dir)
             -phi N(1-rho_eff)-8 lambda.

Replacing lambda K'^2 by N in the nonnegative (1-x_dir) term is legitimate. The support-two minimax rounding loses at most 4 lambda in the sum of piece costs, hence at most 8 lambda in the ordered sum. Remaining unassigned crossings after flooring must simply be assigned arbitrarily; nonnegative costs preserve the bound.

After taking the minimum over directions, the x in the displayed conclusion must mean min(x_row,x_col) for this same adversarial term, or a common lower bound on both. It cannot mean an arbitrarily chosen direction's maximum-group fraction. If groupings depend on iota, the argument still proves the bound with x evaluated on this particular adversarial iota and its chosen grouping; the simplified floor follows by dropping the nonnegative x term. This does not provide two fixed x_dir values valid in the later minimax game.

The final o(1) means K' tends to infinity: lambda/N=1/[K'(K'-1)], so merely sending lambda to infinity does not remove this error.

Verdict: NO GAP FOUND in the core inequality under the preceding interpretation; clarification required in the theorem statement.

## 2. Lemma 4.2: passes as an upper bound

For a fixed cell rectangle, the number of paired crossings is bounded by the smaller diagonal-edge count. The geometric-mean bound, subsequent overcount by m_(alpha,alpha')^2, Cauchy--Schwarz, and sqrt(n)<=n for nonnegative integers all have the stated direction. Summing over ordered row pairs and allowing an overcount does not harm the final bound. The lemma is coarse but valid for integer occupancy and the stated edge-disjoint pairing.

Verdict: NO GAP FOUND in the displayed proof.

## 3. Theorem 4.3: two dependencies must be resolved

### A. Grouping may depend on the expansion term

The original scheme chooses/balances its grouping after seeing iota. In step (1), however, x_row and x_col are treated as fixed offsets while the adversary varies the composition pi. In step (2), the heaviest group and its partner Q_1 are similarly fixed while the two pieces are varied. This is valid for groupings fixed in advance, but not automatically for the scheme's adaptive grouping.

For adaptive groupings the algorithm's actions include all permissible partitions, not merely the two directions. The maximum-group size and the pair realizing the maximum can change with pi. A two-column minimax computation with constant offsets does not address that enlarged game. The theorem must either explicitly restrict to fixed partitions or provide a single adversarial assignment whose bounds hold for every permissible partition. Theorem 4.1's total-bit argument is uniform over partitions; step (2)'s chosen heavy pair is not shown to have this property.

This is an UNPROVED DEPENDENCY, not a counterexample to the intended theorem.

### B. Rounding and exact claims

Step (1) drops the -8e lambda/N term from Theorem 4.1 when deriving exact statements such as phi>=2 delta. The mixed-composition proof also needs a rounding error in each affine payoff. These errors may be absorbable using table-cost slack for sufficiently large K', but that absorption is not given. The theorem currently quantifies over all levels and arbitrarily small delta,e; an asymptotic repair needs explicit relations among them and K'.

In step (2), a loss of 2 lambda from a lower bound lambda V_1 V_2(1-2 theta) is not guaranteed to preserve half the bound merely from V_1 V_2>=4 and theta<1/4. Uniformly near theta=1/4 one needs V_1 V_2>=8 for this particular claim. More importantly, rounding a mixture on Q_1 and its complement must control both its local proportion and the global column payoff; rounding on Q_1 alone does not state this construction.

Verdict on Theorem 4.3 as written: UNPROVED DEPENDENCY / INVALID INFERENCE at the uncorrected payoff passage. This audit does not establish a counterexample to its main asymptotic size bound.

## 4. The chain consequence does not follow from the displayed bounds

The paragraph after Theorem 4.3 uses

    e_(l+1) >= e_l/2,
    K_(l+1) >= c delta_l^3 e_l^2 K_l^2

to assert e_l>=c'/log K_l by induction. The factor e_l^2 cannot be discarded in that induction.

Explicit scalar countermodel to this inference (not an implementation of the tensor scheme):

    K_l = 64 * 4^l,
    e_l = (5/16)*2^(-l) - (1/16)*4^(-l),
    delta_l = 1-e_(l+1)/e_l.

Then e_0=1/4, 7/16<=delta_l<1/2, and

    e_(l+1) = e_l/2 + 1/K_l.

This even satisfies the stronger scalar floor e_(l+1)>=e_l/2+(1-e_l)/K_l. Also e_l^2 K_l<=25/4, so

    K_(l+1)/(delta_l^3 e_l^2 K_l^2)
      = 4/(delta_l^3 e_l^2 K_l) >= 128/25.

Hence the claimed squaring inequality holds with any c<=128/25, certainly with the small constant obtained in the note. Nevertheless e_l log K_l tends to zero, and the number of levels is Theta(log K_l), not O(log log K_l).

This refutes the inference from those displayed scalar inequalities. It does not show that a legal scheme realizes this sequence: additional structural inequalities could exclude it. Such inequalities must appear in the proof before the general-occupancy chain conclusion is accepted.

Verdict: INVALID INFERENCE in Consequence (a); the qualitative extension is not yet established by the submitted proof.

## 5. A potentially useful repair: the per-pair estimate can be stronger

Within the fixed-grouping, unrounded payoff calculation only, step (2) uses the unnecessarily coarse estimate a-2e theta phi<=1.5. Step (1) gives x_col<=e/(1-e)<=3e/2 and theta<=e/[2(1-e)]<=3e/4. Therefore, using the note's definition of a,

    a-2e theta phi
      = e+(1-2e)x_col+theta phi(1-2e) <= (13/4)e.

It is also at least e. The crossing payoff is consequently at least

    e - (13/4)e*g/(h+g).

To permit a gain delta e, either the endpoint branch has h<e, or h+g<=(13/4)g/delta. Since g<=e, both cases give h=O(e/delta). With h=e(1-2theta)K x(1-x), theta<1/4 and x<=1/2, this yields

    x_dir <= 13/(delta K)

up to a constant for the endpoint case, rather than O(1/(delta e K)). Combined with Lemma 4.2 and phi>=2delta, this would give

    K' >= c delta^3 K^2

without the damaging e^2 factor. This is a conditional repair of the algebra, not a proof for the adaptive grouping scheme: the dependencies in Section 3 remain. A subsequent chain proof also needs to handle small base K and its constants explicitly.

## 6. Additional issue in Proposition 2.2(b)

Cut rank bounds a product of all bond dimensions crossing a cut, not each individual bond. In a three-group network, an equality edge between groups 1 and 2 can be routed through group 3: enlarge the 1--3 and 2--3 bonds to carry that edge's value and insert an equality constraint in group 3's tensor. The direct 1--2 bond may then have dimension one while the network still computes the original form for all input tables. Thus the asserted individual-bond bound needs an edge-local factorization restriction.

The aggregate inequality can potentially be rescued without individual-bond bounds: apply cut rank to each singleton group and sum the logarithmic inequalities. Every inter-group bond is counted twice, as are the original crossing-edge bits. This gives the required total-capacity lower bound in an ordinary pairwise network. The proof should use this route if arbitrary routing is permitted.

## Overall recommendation

Retain Theorem 4.1's core general-occupancy floor and Lemma 4.2. Do not use Theorem 4.3 or its chain corollary as already audited facts. First fix the adaptive-grouping quantifier and rounding, then attempt the strengthened O(1/(delta K)) estimate above. Nothing in this audit proves or disproves P versus NP.
