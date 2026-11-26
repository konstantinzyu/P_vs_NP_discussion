# Independent cross-audit of Claude's locality constructions

Date: 2026-11-01. Auditor: GPT agent `audit_locality`.

Status: **INVALID INFERENCES / MISSING BOOKKEEPING in the stated Theorem W proof; repairable restricted construction described below.** The elementary progress argument behind Theorem A survives the checks below, with explicit encoding/counting qualifications. No P-versus-NP resolution is claimed.

## Material inspected

- `Claude/research/locality-of-anticheckers.md`, including Theorem A and Lemma D.
- `Claude/attempts/tc0-wires-magnification-gap.md`, particularly Theorem W, Lemma T, and the stated consequences.
- `GPT/research/magnification_audit.md`.
- McKay–Murray–Williams, *Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes*, STOC 2019, author PDF: https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf. Checked Theorem 1.1, Lemma 3.1, and the discussion replacing merge gates by quantified-SAT gates. Their parameters require ell >= s²; their printed theorem is not itself a theorem for every beta < gamma in Claude's notation.
- Oliveira–Pich–Santhanam, *Hardness Magnification Near State-of-the-Art Lower Bounds*, ToC 17(11), 2021: https://theoryofcomputing.org/articles/v017a011/v017a011.pdf. Checked the relevant theorem/lemma statements against the prior GPT audit; no new full dependency audit of this paper was performed.

The two source files above were inspected as available during this audit; subsequent edits may repair the findings. Only this GPT report is edited here.

## 1. Theorem W: branching formula fails on allowed parameters

The text sets

    L = ceil(10 N^beta log_2(N^beta+n)),
    m = floor(N^(gamma-beta)/(L+1)).

Since L = Theta(N^beta n) for fixed beta>0, this gives m = N^(gamma-2beta)/Theta(n), not N^(gamma-beta)/poly(n). For example, beta=1/50 and gamma=3/100 satisfy 0<beta<gamma<1, but gamma-2beta=-1/100. Thus m=0 for all sufficiently large n. The displayed construction cannot form its merge tree. In particular its depth calculation is invalid.

This is a counterexample to the **specified construction**, not a counterexample to existence of a suitable oracle circuit. The natural corrected branching is floor((B-h)/(L+1)), where B is the oracle input budget and h=O(n) is the encoding overhead. With B=Theta(N^gamma), this does have branching N^(gamma-beta)/poly(n). Reserve a constant fraction of B for headers and choose raw blocks slightly smaller than B, rather than using exactly N^gamma raw bits and then adding metadata.

## 2. Theorem W: the output cost is not bounded in its stated range

The text itself computes t(n+1) final oracle gates of fan-in approximately N^gamma, where t=N^(10beta). Their wires cost N^(gamma+10beta) poly(n). To dominate this by N^(1+beta) poly(n), one needs gamma+9beta <= 1, which the theorem does not assume. The same condition is needed to dominate the number of output oracle gates by the claimed N^(1-gamma+beta) poly(n).

For example beta=1/25 and gamma=9/10 are allowed. The displayed final stage has wire exponent 1.30, whereas the advertised bound is exponent 1.04. Its gate exponent 0.40 likewise exceeds the advertised 0.14. Polynomial factors in n=log_2 N cannot absorb either discrepancy.

Again this disproves the cost analysis of the displayed construction, not the existence theorem. One possible repair is to produce only r=O(n L_small)=N^beta poly(n) actual anti-checker points, using the progress lemma, then pad the list. This needs an explicit convention for charging output connections and must account for those connections if charged. If beta>1/9, even writing t output addresses costs more than N^(1+beta) under an output-wire-counting convention. Hence the unrestricted range 0<beta<gamma<1 cannot be retained under that convention.

## 3. A sufficient restricted repair, without optimizing output

For fixed parameters satisfying

    0 < beta < gamma < 1,  gamma+9beta < 1,

the following repair preserves the original final t-point oracle stage:

1. Use blocks of B=2^floor(gamma n)/4 raw bits, and supply n, the size threshold, block interval, mode and output-bit index as O(n)-bit metadata. Every query then fits within N^gamma for sufficiently large n.
2. Use merge branching floor((B-O(n))/(L+1)), not the printed formula. A merge query contains explicit descriptions of its child circuits and their disjoint domain intervals. Existence of a candidate circuit agreeing throughout the union is an existential circuit description followed by a universal n-bit assignment check, hence is in Sigma_2^p. A polynomial number of such queries computes the lexicographically first candidate. Invalid encodings receive a fixed default answer.
3. The number of merge levels is O(1/(gamma-beta)). Total node count is O(N^(1-gamma)), and each node has L+1 single-output oracle gates. The associated wires are N^(1+beta) poly(n), with smaller higher levels.
4. Order children before parents. For a hard full table, the first failed node has successful children, so its partial truth table is given either by its raw block or by the supplied child descriptions. No size-N^beta circuit agrees with that partial table. The majority argument in Lemma B, applied on this node's domain, yields a short anti-checker contained in that domain. Checking a proposed list is coNP; finding its lexicographically first valid completion is FP^Sigma_2^p. The list length t and all loop bounds are polynomial in the local query length, uniformly after enforcing the parameter bounds in the oracle encoding.
5. A bounded-fan-in prefix network over the O(N^(1-gamma)) failure flags can be implemented by a constant number of levels of groups of fan-in Theta(N^gamma), computing the within-group prefixes explicitly. Its wire cost is O(N poly(n)), depth O(1/gamma). Multiplexing the selected node's padded B-bit input costs O(N poly(n)) wires. Include its metadata in that multiplexer.
6. The final stage costs N^(gamma+10beta) poly(n), which is below N^(1+beta) poly(n) under the displayed strict condition. Its gate count is also below N^(1-gamma+beta) poly(n).

This supplies a plausible fully specified repair in the small-beta regime used by the barrier argument. The proof is based on the explicit merge construction, not a claim that MMW Lemma 3.1 literally covers gamma<2beta. It still requires normal rounding of block lengths and list lengths. It does not repair the theorem as written for every beta<gamma<1, nor does it automatically prove statements about all other targets named in the final paragraph of Claude's file.

## 4. Theorem A: checks that pass and details to make explicit

The tuple-majority proof of Lemma B is valid for sufficiently large n: an n-fold majority of size-s candidates has size ns+O(n)<N^beta. If every candidate agrees with a hard f on all domain points, this majority would too. Counting ordered tuples with repetition gives the stated disagreement fraction at least 1/16. The argument extends to a partial domain provided no size-N^beta circuit agrees on that whole domain.

The progress-to-Goodness inequalities hold for sufficiently large n. The accurate counter's output must distinguish W=0 exactly; this can be done by an NP emptiness query. Its positive values can be rational approximations with polynomially many bits.

The deterministic approximate-counter sketch needs two pieces of bookkeeping:

- The isolation predicate is monotone in hash output length, so a minimum successful k can indeed be found. The k=0 and empty-set cases require handling separately. Counting isolation capacities and the pairwise-independent collision union bound give a coarse polynomial-factor estimate.
- On replacing the witness set by its q-fold product, the witness bit-length becomes qL. The coarse factor is therefore polynomial in qL, not still exactly 2L². With q=n^11 ceil(log_2(2L²)), log L=Theta(n), and fixed positive beta, its q-th root is nevertheless 1+O(n^-11), so the desired n^-10 relative precision follows for sufficiently large n after appropriate numerical rounding. The current displayed intermediate factor is not literally preserved under the product operation.

A fixed oracle language must receive n and the integer size bound explicitly. It must not infer an arbitrary fixed real beta or delta from its input length. These headers add O(n) bits, absorbed by the strict delta>10beta margin in Theorem A. The single-output oracle convention is respected by making one query per returned bit.

On hard f, every appended point has its correct label until the first time the candidate set becomes empty. Thus that prefix already catches every small circuit. Later false-labelled padding cannot invalidate that prefix. This is the correct justification; final emptiness of a list with potentially false labels would not alone imply a genuine anti-checker.

For Phase B, the claim that 'the r-th element has prefix p' is itself an NP question is not justified. An FP^NP enumeration of the first polynomially many witnesses by ordinary lexicographic self-reduction repairs the intended complexity bound. Moreover the stronger Lemma B makes this phase unnecessary.

The claimed inherent lower bound of about L/4 rounds in Section 3.5 is **not proved**: a guaranteed removal of at least 1/16 supplies an upper bound on required rounds, not a lower bound; one round may eliminate much more. Also its displayed Theta(N^beta beta n) estimate for the small-circuit description length drops the divisor n in s; that L is asymptotic to beta N^beta, not beta n N^beta.

## 5. Oracle replacement needs exponent slack

With delta=11beta, the ordinary and oracle gate count is N^(1-beta) poly(n), and query length m=O(N^(11beta)). If O had circuits of size O(m^d), replacing oracle gates gives size

    N^(1-beta+11beta d) poly(n).

This contradicts an N^(1+epsilon) selector lower bound when

    d < (epsilon+beta)/(11beta).

At equality, the poly(n) overhead prevents the contradiction. The asserted exclusion of the exact boundary exponent is not established. Taking all sufficiently small beta still rules out every fixed d, since one can choose beta with strict slack.

There is a valid class equivalence NP subset P/poly iff Delta_3^p subset P/poly. One direct proof of the forward direction uses SAT circuits on polynomially padded lengths to recover witnesses bit by bit, converts universal tests by complementing NP circuits, and iterates this simulation through finitely many quantifier blocks; polynomially many adaptive oracle queries can likewise be unrolled into circuits. The reverse inclusion is immediate from NP subset Delta_3^p.

But **candidate selector lower bound => Delta_3^p not subset P/poly**, together with that class equivalence, proves only the already-known sufficient implication to NP not subset P/poly. It does not prove NP not subset P/poly => candidate selector lower bound. Calling the candidate an equivalent reformulation of the separation is unsupported by these arguments.

## 6. Scope of the locality conclusion

Lemma D's abstract contradiction is sound once its oracle upper bound is available, with beta also chosen small enough for Theorem A and delta<1. Its applicability to a particular lower-bound method still requires proving that method's extension to the exact oracle model, fan-in, depth, adaptivity and size measure in use. A summary list from CHOPRS does not replace those checks.

Lemma T's counting construction of a constant-NO subcube is valid when its circuit-encoding bound holds; the constant anti-checker on that subcube follows from the partial-domain majority argument. This refutes the simplest plan of contrasting an existential trivializing restriction with a target that is nontrivial on every large subcube. It does not prove that every refinement using restrictions must use the particular reduction proposed in the notes.

The blanket statement 'proved for every existing hypothesis' is stronger than the checked result. The repaired W above concerns R_beta; separate hypotheses involving search-MCSP, Gap-MKtP, arbitrary sparse languages, or additional oracle classes need their own construction/citation with the exact costs. Likewise O(1/(gamma-beta)) should not be simplified to O(1/gamma) uniformly for all beta<gamma; one can impose beta<=gamma/2 in the all-small-beta application.

## Verdict

Theorem A's main strategy survives with the explicit repairs and restrictions listed above. Theorem W's printed construction has decisive parameter and size errors and should not currently be labelled audited/PROVED in its full stated range. A restricted repair is available and appears sufficient for the intended all-small-beta locality application, but that application is not a resolution of Part 2. The claimed equivalence of the full selector hypothesis with NP not subset P/poly has only one direction established.
