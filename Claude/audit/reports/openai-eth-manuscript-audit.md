# Audit: "The Exponential Time Hypothesis is False" (OpenAI, github.com/openai/math, dated 2026-10-25)

Auditor: Claude (checking agent), 2026-11-01.
Scope: adversarial audit of the manuscript, its Lean 4 artifact, and public reception, using `audit/reports/eth-manuscript-audit.md` (our audit of the Anthropic manuscript) as template and point of comparison. Tags: "Verified: yes (read)" = I read the primary text; "partial (fetch summary)" = a tool returned a summary, not the verbatim page; "no" = hearsay.

Primary sources obtained in full:

- Repository https://github.com/openai/math, shallow clone at HEAD `4eaee87548250b2682affda7d05d947c05554bae` (2026-10-29, "Merge pull request #4 … update-10-29"); history deepened to 30 commits. The ETH material was added in commit `42907c9e9` (2026-10-26, "Update math/cs papers, formalizations, and verification data"); `git diff 7ef5c0cc..4eaee875` is empty on every ETH file (preprint directory, the SAT Lean tree, both Comparator files, `lake-manifest.json`, `lean-toolchain`), so the Oct 26 and Oct 29 snapshots are identical for this audit. (Verified: yes.)
- `preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf`: 67 pp., `pdfinfo` title "ETH is False", author "OpenAI", subject "Exact counting, sparse parity tests, and polynomial interpolation", CreationDate 2026-10-25. TeX source in `build/`: `main_full_version.tex` (4,829 lines, `\date{17 October 2026, revised 25 October 2026}`), `quantitative-reduction.tex` (369), `quantitative-contraction.tex` (619), `quantitative-circuits.tex` (71). I read the TeX (Sections 1–3 and 6 in full, Section 4–5 lemma statements, Appendices A–D). (Verified: yes, read.)
- Lean: `lean/ComparatorChallenges/SubexponentialSAT.lean` (220 lines, trusted statement, read in full), `SubexponentialSAT.json`, `lean/docs/378.md`, `lean/OAI/Algorithms/SubexponentialSAT/` (3,977 files, 710,320 lines; subtrees `Subexp` 388 files, `SqrtLog` 2,004, `SqrtLogSpace` 299+28, root 1,258), `Main.lean`, `SqrtLogSpace/Final.lean`. Toolchain `leanprover/lean4:v4.34.1`, Mathlib rev `d13f23b723b8a846827a245b89c10fc7d3f11612`. (Verified: yes.)

Not done: rebuilding the Lean project (one third-party report says it takes 3 h 47 min, see §3); reading the proof modules; compiling the TeX.

---

## 1. The manuscript: exact statements, model, algorithm

**Theorem 1.1 (verbatim, `thm:main`).** "For each fixed $k\ge2$, there exists a deterministic algorithm that, given a $k$-CNF $F$ on $n\ge20$ declared variables with $m$ clauses, computes $\#F$ … in
$$(n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})}$$
bit operations and $(n+m)^{O_k(1)}$ bits of space. For each fixed $D>0$, its running time on inputs with $m\le Dn$ is $(n+m)^{O_{k,D}(1)}2^{O_{k,D}(n/\sqrt{\log n})}$." (Verified: yes.)

**Two routes, two exponents.** The body (Sections 3–6, "rational interpolation argument") proves only Proposition 6.6 (`prop:interpolation-bound`): time $(n+m)^{O_k(1)}2^{O_k(\rho(n))}$ with
$$\rho(n)=\frac{n(\log\log n)^2}{\sqrt{\log n}}=\frac{n}{(\log n)^{1/2+o(1)}}.$$
Appendix D (`quantitative-reduction/contraction.tex`, 988 TeX lines) proves both bounds of Theorem 1.1 "by tensor contraction". The abstract and the repository index (`CONTENTS.md`, family 378) advertise only the $\rho(n)$-type bound $2^{n/(\log n)^{1/2+o(1)}}$. (Verified: yes.)

**Problem.** Exact counting $\#F$ for $k$-CNF, every fixed $k\ge2$; clauses may repeat a literal to encode shorter clauses; "Testing $\#F>0$ also decides satisfiability." Deterministic. Model: bit operations and bits of space, with explicit bookkeeping ("Arithmetic-operation counts are distinguished from bit-operation counts", §1.2; Appendix C "Exact arithmetic and space"). (Verified: yes.)

**Dependence on $m$.** The exponent depends on $n$ only; $m$ enters polynomially. Sparsification (Lemma 6.5) reduces to leaves with $\le Bn$ clauses. (Verified: yes.)

**Corollaries claimed** (Verified: yes, statements read): refutation of ETH, SETH, #ETH, Gap-ETH, NSETH and their bounded-error randomized versions (§1.1.1); $2^{o(v)}$ counting of independent sets and $q$-colorings, $2^{o(v+e)}$ counting of perfect matchings (Cor. 1.3); subexponential Max-$k$-SAT approximation (Cor. 1.2; this one relies on OpenAI's own AI-generated "Unique Games Theorem" manuscript `[OpenAIUGC26]`); circuit lower bound $C_L(n)>c\,n\sqrt{\log n}$ i.o. for some $L\in\mathrm E^{\mathrm{NP}}$ (Cor. 1.4, via the fixed-density bound). The paper itself warns: "runtime bounds of the form $2^{o(n)}$ do not transfer under general polynomial-time reductions … so our result does not imply that general NP problems admit subexponential time algorithms."

**Algorithm (body route), in steps.**

1. *Count-preserving sparsification* (Lemma 6.5, own proof in Appendix A): tree of $\mathrm{poly}_k(n,\sigma^{-1})2^{\sigma n}$ leaves on the same $n$ variables, disjoint solution sets, each variable occurring $\le B=O_k((\sigma^{-1}\log(2/\sigma))^{k-1})$ times; chosen with $\sigma^{-1}=\lfloor\sqrt{\lambda}/\nu^2\rfloor$, $\lambda=\lceil\log_2n\rceil$, $\nu=\lceil\log_2\lambda\rceil$, so $B=(\log n)^{O_k(1)}$ and $2^{\sigma n}=2^{O(\rho(n))}$.
2. *Leaf $\to$ $O(n)$ sparse $\mathbb F_2$-equations* (Section 6): parity tests $\sum_{e\in S}v_e(x)=0$ on lists of $(\log n)^{O_k(1)}$ clauses; an expander/Tanner-code matrix $A^{(0)}$ ($\le3n$ rows, built by exhaustive search, Lemma 6.1) forces any surviving non-solution to violate $\ge m/P$ clauses; then $3n$ greedy rows chosen by conditional expectations, each round evaluated by *calling the counter itself* on every candidate and keeping the minimiser (Lemma 6.3; $N(A)=\#F+D(A)$, so minimising $N$ minimises $D$ without knowing $\#F$; after $3n$ rounds $D\le(27/32)^n<1$). Calls per leaf: $3n(2m)^P+1=2^{(\log n)^{O_k(1)}}$.
3. *Counting common zeros* (Theorem 2.1 = `thm:overview-sparse-polynomials`, Sections 3–5): parity of an integer sum $L_i(x)$ is encoded by the complemented Beigel–Tarui polynomial $p_\ell(Y)=\sum_{j<\ell}e_j(Y)h(Y)^j$, $h=Y(Y-1)$, $\ell=n+1$, truncated *across all tests together* in $\mathbb Q[V]/(V^\ell)$ (Lemma 5.3) so the product has input degree $O(n)$; then the interpolation routine of §2.
4. *High-incidence branching*: fix all assignments of the $O(n/\sqrt{\log n})$ variables in the most scopes, so each remaining variable is in $(\log n)^{O(1)}$ tests.

---

## 2. The mechanism and the key lemmas

**Where naive $2^{\Omega(n)}$ is avoided.** The count is $\#F=\sum_x\prod_e\Phi_e(x)$. If the variables were partitioned into $r$ groups with no clause straddling groups, the sum would factor and cost $r2^{2n/r}$. For expanders no such partition exists. The escape is a *polynomial deformation of the variable identifications*: replace each occurrence $X_v$ in factor $e$ by a linear form $\langle\vec P_{e,v}(T),\vec X\rangle$ with $\vec P_{e,v}(0)=\delta_v$ and $\deg\vec P_{e,v}\le R$, so $H(T)=\sum_x\prod_e\Phi_e(\langle\vec P_{e,v}(T),x\rangle)$ has $H(0)=\#F$ and $\deg H\le dR=O(nR)$. At $Q$ special points $t=1,\dots,Q$ the forms are designed so that groups interact only through a few shared integer "measurements". (Verified: yes.)

**Definition 3.1 (design).** At each $t\in[Q]$: a partition $[n]=\bigsqcup_gS_{t,g}$ with $|S_{t,g}|\le2n/r$; a group $\sigma_f(t)$ per factor; integer matrices $C_{t,g}$ with $\sum_gc_{t,g}\le2\tau n$ rows, each of $\ell_1$-norm $\le D$; and the kernel condition: for $g\ne\sigma_f(t)$, $C_{t,g}\xi=0\Rightarrow\langle\vec P_{f,v}(t),\tilde\xi\rangle=0$. Plus coefficient bounds: $(R-1)!\,Q!\,\vec P_{f,v}$ integral with $O(Q\log Q+\log D)$-bit entries. (Verified: yes.)

**Lemma 3.2 (measurement separation).** Under the design, $Z_E=\sum_{x:\,x_i=1\,(i\in E)}\prod_gA_g(x)$ is computable by examining $\le2(2D+1)^c\sum_g2^{|S_g|}$ Boolean vectors with one factor evaluation each, in polynomial space. Proof: for each measurement tuple $\vec y\in\prod_g[-D,D]^{c_g}$, $Z=\sum_{\vec y}\prod_g\Sigma_g(\vec y)$ with group sums $\Sigma_g$. (Verified: yes.)

**Lemma 3.3 (Boolean differences).** For polynomials $p_x$ of degree $\le q$: $\sum_xp_x(x)=\sum_{|E|\le q}\sum_{U\subseteq E}(-1)^{|E|-|U|}\sum_{x:\,x_E=1}p_x(\mathbf1_U)$ (Möbius inversion). This recovers the Taylor jets $[z^j]H(t+z)$, $j\le q=\lfloor dR/Q\rfloor$, from sums in which the "moving" input $\vec X$ is frozen at a Boolean point, so Lemma 3.2 still applies; Hermite interpolation at $Q$ points of multiplicity $J=q+1$ with $QJ>\deg H$ gives $H(0)$. (Verified: yes.)

**Proposition 3.4 (three costs).** Time is a polynomial times
$$2^{O\!\left(n\left[\tfrac RQ\log\tfrac{2Q}R+\tau\log(2D+1)+\tfrac1r\right]\right)}$$
(Taylor data; measurement tuples; one group). (Verified: yes.)

**Construction of the forms (Section 4; Lemmas 4.3, 4.4, 4.5, 4.7, 4.9, 4.10, 4.11).** Auxiliary coordinates $\mathcal B=([r]\times[r])^Q$, $D=r^{2Q}$: an index records, for each point $t$, the group of the variable and the group of the factor. With commuting swap matrices $\Pi_s$ ($s\in[Q]$), $V_0=\prod_s\Pi_s$, $W_0=\frac12\sum_s(I-\Pi_s)$ and $M_0=V_0f(W_0)$ for a polynomial $f$ of degree $R-1$ interpolating $(-1)^j$ on an interval $\mathcal I$ of $R$ consecutive integers near $Qp$, $p=\frac{r-1}{2r}$:
- Lemma 4.4 (support): $M_0[u,w]\ne0\Rightarrow|\{t:a_w(t)\ne d_u(t)\}|\le R-1$ (expand $f(W_0)$ into products of $\le R-1$ swaps).
- Lemma 4.3 (rank): there is $C^{\mathcal B}\in\{0,\pm1\}^{c_{\mathcal B}\times\mathcal B}$ with $c_{\mathcal B}\le D\Pr[\mathrm{Bin}(Q,p)\notin\mathcal I]\le2De^{-R^2/(8Q)}$ and $M_0\xi=\xi$ on $\ker C^{\mathcal B}$ (product eigenbasis of the swaps; the exceptional eigenvectors become the measurement rows).
- Lemma 4.5 (rows): $\langle\vec P_u(T),\zeta\rangle=((I-M_0)\zeta)_u+\sum_wM_0[u,w]\prod_{t\in E_{u,w}}(1-T/t)\,\zeta_w$ has degree $\le R-1$, equals $\zeta_u$ at $0$, and at $t$ depends only on the assigned group's coordinates and on $C^{\mathcal B}\zeta$.
- Lemma 4.7 (schedules): conditional expectations choose $a_v,d_f\in[r]^Q$ with label multiplicity $\le2M/D$ and group sizes $\le2n/r$ provided $2(b+w)D^2\le M$, $2Qr^2\le n$.
- Lemma 4.11 (parameters): $r=\lfloor\sqrt\lambda/\nu^2\rfloor$, $Q=\lfloor\lambda/(128\nu)\rfloor$, $R=(\beta+3)\lceil\sqrt\lambda\rceil$, $\tau=1/(r\lambda)$, $D=r^{2Q}\le2^{\lambda/128}$; then the three costs sum to $O_\beta(\nu^2/\sqrt\lambda)$, i.e. $\rho(n)/n$.
(All Verified: yes, statements read; proofs of 4.3–4.5 read in the overview version §2.6.)

This is the "spectral replacement"/"low-degree parity interpolation" mechanism: interpolating $(-1)^j$ on a short interval by a degree-$R$ polynomial (as in Alman–Williams rigidity bounds, which the paper cites) makes $I-M_0$ low-rank *and* $M_0$ sparse in the group-crossing sense simultaneously.

**Sharper route (Appendix D), in my words.** Encode the count as a bipartite Boolean tensor network with $s$ wires (clause tables + equality trees for $m\le Dn$; for dense formulas, a wire budget $M=O(n\log\log n)$ indexing monomials of the truncated parity product, eq. `sharp-wire-budget`). Theorem D.1 (`thm:tensor-contraction`): a bipartite network with $\le Cs$ wires, max degree $\le s^{9/10}$, entries in $(\mathbb Z/2^{P_0})[V]/(V^\ell)$, is contracted in $(s+\mathcal L)^{O(1)}2^{O(s/\sqrt{\log s})}$ bit operations and polynomial space. Mechanism: pack wires into packets of $L=2^a$ slots with a conditional-expectation labelling (Lemma D.2); replace the identity on a packet by the Cauchy matrix $W_{xy}(T)=\mathcal C(T)/(\mathcal C'(0)(T-(y-x)))$ on the residue grid $S=[-L,L)$, $W(0)=I$ (eq. `tensor-cauchy`); at a node $t$ with $v_2(t)=i$ the matrix $W(t)$ is block-diagonal w.r.t. coordinate $i$ of the labels; moving to $t+2^{a+1}z$ introduces cross-group "modes" $Z$ of 2-adic weight $w_Z=b+1$ (geometric expansion eq. `tensor-mode-expansion`), and only mode monomials of total weight $<p_t$ (the working precision) survive. Their number is a *partition-number* count $\exp(O(\sqrt{Mp_t/D}))=\exp(O(M/\sqrt u))$ (eq. `tensor-partition-count`), $u$ = number of retained valuation levels. Each monomial factors into $r=64$ child contractions with $\le M/8$ wires each. Tapered Hermite recovery (Lemma D.4) with multiplicity $q_t=h\max(0,u-v_2(t))$ loses only $O(MD_t/u)$ bits of 2-adic precision. With $M\le Cs8^{-d}$ and $u_d=\Theta(\lambda/2^d)$ at depth $d$, branching is $\exp(O(s\lambda^{-1/2}(\sqrt2/8)^d))$, summing geometrically to $2^{O(s/\sqrt{\log s})}$; leaves at $M\le H=s/\sqrt\lambda$ cost $2^H$. (Verified: yes, read; I checked the valuation bookkeeping of eqs. `tensor-mode-expansion` and `tensor-hermite-loss` by hand at the level of the stated inequalities, not the constants.)

---

## 3. The Lean artifact

**Layout.** Trusted: `lean/ComparatorChallenges/SubexponentialSAT.lean` (220 lines: definitions of CNF, encoding, a `PrimitiveMachine`, the time scale, and the theorem with `sorry`). Untrusted solution: `OAI.Algorithms.SubexponentialSAT.Main` importing 3,977 modules (710,320 lines; the tree includes its own sparsification, `ExecSparsify*`, `QuantitativeSparsify`, 203 files mention it), `SqrtLogSpace/Final.lean` closes the statement by compiling a `BitProgram.Program 80 1220 labels` into a 1,220-tape primitive machine. (Verified: yes.)

**Top-level statement, verbatim** (`SubexponentialSAT.lean`, Verified: yes, read in full):

```lean
theorem exact_count_and_sat (k : ℕ) (hk : 2 ≤ k) :
    ∃ (machine : Computation.PrimitiveMachine)
      (countTape answerTape : Fin machine.tapeCount)
      (C A S : ℝ) (d e : ℕ),
      0 < C ∧ 0 < A ∧ 0 < S ∧ 0 < d ∧ 0 < e ∧
      ∀ (n : ℕ) (F : SAT.CNF (Fin n)), SAT.WidthAtMost k F →
        ∃ (time : ℕ) (final : LocatedCfg machine),
          Computation.Trace (locatedStep machine) time
            (locatedInit machine (Encoding.encodeCNF F)) final ∧
          final.config.tapes countTape =
            Turing.Tape.mk₁ ((countWord (SAT.count F)).map some) ∧
          final.config.tapes answerTape =
            Turing.Tape.mk₁ [some (decide (0 < SAT.count F))] ∧
          final.config.state = Sum.inl (decide (0 < SAT.count F)) ∧
          BinaryArithmetic.toNat (countWord (SAT.count F)) = SAT.count F ∧
          (countWord (SAT.count F)).length ≤ n + 1 ∧
          (time : ℝ) ≤ OAI.Algorithms.SubexponentialSAT.SqrtLog.Statement.runtimeBound C A d
            (Encoding.formulaBitLength F) n ∧
          ∀ (prefixSteps : ℕ) (intermediate : LocatedCfg machine),
            prefixSteps ≤ time →
            Computation.Trace (locatedStep machine) prefixSteps
              (locatedInit machine (Encoding.encodeCNF F)) intermediate →
            (visitedSpace intermediate : ℝ) ≤
              S * ((Encoding.formulaBitLength F : ℝ) + 1) ^ e := by
  sorry
```
with `runtimeScale n = n·(log log(n+16))²/√(log(n+16))` (natural logs), `runtimeBound C A d L n = C·(L+1)^d·2^(A·runtimeScale n)`, `CNF V = Finset (Finset (Literal V))`, `WidthAtMost k F = ∀ C ∈ F, C.card ≤ k`, `count F = #{a : Fin n → Bool | F.eval a}`.

**Machine model (trusted file).** `PrimitiveMachine`: `tapeCount` tapes over alphabet `Option Bool` (Mathlib `Turing.Tape`, blank `none`), `stateCount` states, each state scans one tape (`scan`), and `transition` reads that one head symbol and either halts with a `Bool` or moves to a state and performs one `Turing.TM0.Stmt` (move one cell or write one symbol) on that tape. `Trace step time` counts steps exactly; the input is placed on `inputTape` in the canonical encoding and all other tapes are blank. So this is a genuine multi-tape Turing-machine time bound, *weaker-machine* than usual (one head read per step), with finite alphabet and states, and additionally a bound on visited cells at every prefix (polynomial space). It is not Mathlib's `FinTM2` (Anthropic's choice) but a 60-line custom definition that I read; I found no loophole (no oracles, no unbounded symbols, halting state checked, output tape equality is exact). (Verified: yes.)

**Encoding.** `encodeNat` is unary (`replicate n true ++ [false]`), literals are coded as $2v+\text{sign}$ in unary, clauses and formulas as sorted framed lists. Hence $L=\Theta(n+\sum_{\text{literals}}v)$ is polynomial in $n+m$ and, because `CNF` is a `Finset`, $m\le\binom{2n}{\le k}=O(n^k)$; the polynomial prefactor $(L+1)^d$ is therefore $(n+m)^{O_k(1)}$, as the paper's theorem allows. The unary encoding makes the bound slightly *weaker* than a binary-encoding statement (a larger polynomial), not stronger. (Verified: yes.)

**Gap between Lean and Theorem 1.1.** Lean proves the *body* exponent $\rho(n)=n(\log\log n)^2/\sqrt{\log n}$ (`docs/378.md`: "the October 25 manuscript gives the sharper time bound … $2^{O_k(n\log\log n/\sqrt{\log n})}$"; Verified: yes). The sharper Theorem 1.1 bounds, proved only by the tensor-contraction Appendix D, are **not formalized**; neither is any corollary. Lean is stronger than the paper in giving an explicit polynomial space bound on every prefix, a halting answer bit, and an exact TM model; it is per-$k$ (one machine for each $k$, with $k$ fixed before the machine is chosen), matching the paper's "for each fixed $k$". The secondary reports' phrase "only a weaker counting bound" means exactly this $\log\log n$ factor in the exponent. Both statements are $2^{o(n)}$, so ETH is refuted either way. (Verified: yes.)

**Axioms, sorry, kernel bypasses.** My `grep` over the 3,977 solution files: `sorry` 0; `native_decide` 0; `implemented_by`, `@[extern`, `unsafe`, `axiom` 0 in code lines; `opaque` appears as a declaration keyword three times (`queryRecovery`, `rawRecovery`, `fixedRecovery` in `SqrtLog/LeafProgramPrepared*`), each with a definitional body (`:= by …`), which is sound (kernel-checked constant, no axiom). `SubexponentialSAT.json`: `permitted_axioms` = `propext`, `Quot.sound`, `Classical.choice`; **`enable_nanoda: false`** (no second kernel for this challenge; only 2 of 838 challenge configs enable it). There is **no CI** in the repository that builds Lean: `.github/workflows/` contains only `lock-prs.yml`. The README says the library is "a single large library, so we recommend compiling only small portions at a time". (Verified: yes.)

**Independent rebuild.** One report: Totó Busnello, comment of 2026-10-31 on https://ethdiscussion.blog/2026/10/30/lean-replications/ (Verified: partial, fetch summary): ran `leanprover/comparator` under `landrun` on 2026-10-28 at openai/math `7ef5c0cc`, Lean `v4.34.1`, comparator `865edc14`; kernel accepted `exact_count_and_sat`; 19 declarations print exactly the three standard axioms; 3 h 47 min, 12,014 build jobs; caveats stated by the replicator: default kernel only, "A comparator result says nothing about whether the formal statement matches the informal claim". Since the ETH files are byte-identical between `7ef5c0cc` and HEAD (my `git diff`), this replication applies to the snapshot I audited. The replicator also notes `runtimeScale(n)/n` exceeds 1 for $49<n<10^{2390}$ with $A=1$, and correctly concludes "This refutes nothing" (the constant $A$ is existential). No named complexity theorist reports having rebuilt or read this Lean proof.

**Lean vs paper mismatches.** Documented only in the one-paragraph `docs/378.md`; there is no appendix like Anthropic's Appendix E. The proof route in Lean (per `Main.lean` docstring) is the body route of an earlier internal manuscript "A Subexponential Algorithm for Bounded-Width SAT" (`SubexpOrderedRawMainTheorem.mainTheorem_explicit`, decision version, $k\ge3$), strengthened to exact counting with space. That earlier manuscript is not in `preprints/`. (Verified: yes.)

---

## 4. Adversarial checks

| Failure mode | Finding | Verified |
|---|---|---|
| Unit-cost arithmetic on huge integers/polynomials (interpolation over $\mathbb Q$) | Paper counts bit operations explicitly: fixed denominator $d_{\mathrm{den}}=(R-1)!Q!$ with $O(Q\log Q+\log D)$-bit numerators (Def. 3.1(5), Lemma 4.9); Beigel–Tarui coefficients $\le2^{C\ell^2}$ (Lemma C.1); sums over $2^{O(n)}$ Boolean vectors add only $O(n)$ bits (App. C.2); Hermite system has $QJ=O(nR)$ unknowns. Appendix D works in $(\mathbb Z_{(2)}[U]/(f))[V]/(V^\ell)/(2^p)$ with precision $p\le s\lambda^{O(1)}2^{a}$, $a\le\lambda/8192$, hence polynomial (eq. `tensor-precision-bound`). Lean: TM steps over a 3-symbol alphabet. | yes |
| Hidden $m$-dependence | Exponent in $n$ only; $m$ polynomial; sparsification caps leaves at $Bn$ clauses; Lean quantifies over all `F : CNF (Fin n)` with width $\le k$. | yes |
| Sparsification loss hidden | Lemma 6.5 states $2^{\sigma n}$ leaves; the proof of Prop. 6.6 pays $2^{n/s}=2^{O(\rho(n))}$ and App. D pays $2^{n/\sqrt\lambda}$; Appendix A proves disjointness. Lean formalizes its own sparsification. | yes |
| Correctness on unsatisfiable instances | Exact count via polynomial identities; greedy row selection "never needs to know $D(A)$ or $\#F$" and terminates after a fixed $3n$ rounds with $D(A)\le(27/32)^n<1$, so the final count is exact, including $0$. Lean asserts `countTape` holds `SAT.count F` exactly. | yes |
| Lean statement $\ne$ paper theorem | Lean = body exponent $\rho(n)$, not Theorem 1.1's; otherwise the Lean statement is at least as strong (TM, space, halting bit). Trusted file read line by line. | yes |
| A step yielding polynomial time | None. Exponent $\Theta(n/\sqrt{\log n})$ up to $\log\log$ factors at best (§6b); the method computes signed/2-adically truncated sums with no witness structure; the paper disclaims transfer to general NP. | yes |
| Unproved external dependency | For Theorem 1.1: sparsification is reproved (App. A); expander/Tanner construction done by exhaustive search (Lemma 6.1); Beigel–Tarui polynomial reproved (Lemma 5.1); Hermite interpolation standard. Cor. 1.2 depends on OpenAI's unverified Unique Games manuscript; Cor. 1.4's circuit argument (`quantitative-circuits.tex`) not checked by me. | yes |
| Kernel bypass / extra axioms | None found; nanoda disabled; one third-party default-kernel replication. | yes (grep) |
| "Sufficiently large $n$" uniformity | All thresholds depend only on $k$ (and $\beta,C,A$); finitely many small sizes by exhaustive search; Lean has an explicit `cutoff`. | yes |

Checks I could not complete: rebuilding Lean; reading the 710k-line solution; verifying the constants in Appendix D's $\approx40$ inequalities; fetching Sellke's slides and the X posts.

---

## 5. Expert reception (as of 2026-11-01)

- **Impagliazzo, Paturi, Williams** (organisers), kickoff post 2026-10-26, https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/ (Verified: partial): "obtained a claimed refutation of the Exponential Time Hypothesis"; "Our involvement should not be taken as certification of the claim." Via TNW (Verified: partial): "If the claim is correct, it will change an important part of theoretical computer science"; Williams says no NDAs and no payment, and that OpenAI agreed to release raw data and fund a conference. Williams on X (https://x.com/rrwilliams/status/2114833319431209352, second-hand; Verified: no): "An internal model at OpenAI has produced a claimed refutation of ETH!"
- **Lance Fortnow**, 2026-10-28, https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html (Verified: partial): "I have not verified the proof myself, but it is safe to assume now that the exponential-time hypothesis is toast"; "their Lean proof gives a slightly weaker bound".
- **Ryan O'Donnell**, "Some exposition of *The Exponential Time Hypothesis Is False*", 2026-10-30, https://www.cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf (Verified: partial, fetch summary): rewrites the sparse case as an exact permanent algorithm for $n\times n$ rational matrices with $O(1)$ nonzeros per row/column in $2^{O(n(\log\log n)^2/\sqrt{\log n})}$, Hermite interpolation at $\Theta(\log n/\log\log n)$ points, low-degree parity approximation; dense case only by a *randomized* reduction (exponent $(\log\log n)^3$); "A deterministic extension is possible with additional counting and coding arguments [OAI26]; we do not develop it here." Produced "through interaction with LLMs"; no verification claim.
- **Shiva Kintali**, 2026-10-26, https://shivakintali.github.io/papers/ETH.pdf (Verified: partial): "Our simplified exposition of OpenAI's proof"; Theorem 1.1: 3-SAT in $C_\varepsilon(n+m+1)^{c_\varepsilon}2^{\varepsilon n}$ bit operations for every $\varepsilon>0$; reproves everything except IPZ sparsification ("the only result about SAT complexity that we invoke without proof"); parameters $r=s,Q=s^4,R=s^3$; AI-assisted ("prompted Claude and ChatGPT interactively").
- **Mark Sellke**, slides https://msellke.com/Files/ETH-False-Slides.pdf (listed on ethdiscussion.blog; not fetchable; Verified: no).
- **Emanuele Viola**, 2026-10-27 (Verified: partial): "OpenAI's new manuscript shows that ETH (and hence also strong ETH) is false"; "I am not shocked by the results"; states the bound as $2^{cn/(\log n)^{3/2}}$ (as returned by the fetch; this does not match the paper and I could not check the original wording).
- **Francis Zane**, https://ethdiscussion.blog/2026/10/30/lean-replications/ and https://ethdiscussion.blog/2026/10/29/links-to-other-work/ (Verified: partial): "a few people have said they ran the Lean proofs locally and that they compiled"; the write-up is "fairly dense".
- Nobody named above claims to have verified the proof; no published objection or gap was found by my searches; the examination group has reported no findings.

---

## 6. Conclusions

### (a) Verdict

**NO GAP FOUND IN CHECKS** {main theorem statement and quantifiers; bit-operation model with explicit precision bookkeeping in both routes; $m$-independence of the exponent; sparsification loss paid; deterministic greedy test selection correct including $\#F=0$; mechanism of the design/spectral-replacement lemmas and of the 2-adic mode expansion internally coherent; Lean trusted file read in full, honest TM model, no `sorry`/`native_decide`/extra axioms in 3,977 files; one third-party default-kernel replication on the identical snapshot; Lean strictly implies $2^{o(n)}$ deterministic TM counting}.

**Remaining risk.** (i) The sharper bounds of Theorem 1.1 ($n\log\log n/\sqrt{\log n}$; $n/\sqrt{\log n}$ at linear density) rest on Appendix D alone: prose, $\approx1{,}000$ TeX lines of 2-adic valuation and precision accounting, not formalized, not covered by any exposition (O'Donnell and Kintali both reproduce the $\rho(n)$ route), and not examined by me beyond the inequality chain. This is the most plausible place for an error, and an error there would leave the ETH refutation intact but kill Cor. 1.4 ($n\sqrt{\log n}$ circuit bound) and the linear-density exponent. (ii) No second kernel (nanoda disabled), no CI, and no human has read the 710k-line proof; the guarantee is Lean-kernel soundness plus my reading of a 220-line trusted file whose machine model is custom. (iii) Cor. 1.2 depends on an unverified AI-generated Unique Games manuscript. (iv) The $17\to25$ October revision history is not public; the earlier decision-only manuscript that the Lean route follows is not in the repository. Overall: the deterministic-TM statement "#$k$-SAT in $2^{O_k(\rho(n))}\mathrm{poly}$" is established modulo Lean soundness; on my evidence the probability that *ETH is false* is wrong is low, and the burden has shifted to the 220-line statement file or to Lean/Mathlib.

### (b) Structural limit: what controls the exponent

*Body route.* Exponent $n[\tfrac RQ\log\tfrac{2Q}R+\tau\log(2D+1)+\tfrac1r]$ under the constraints $D=r^{2Q}\le n^{o(1)}$ (schedules must be balanceable, Lemma 4.7), $R^2/(8Q)\ge\log(6r^2\lambda)$ (binomial tail, so $R=\Theta(\sqrt{Q\log\log n})$), $\tau\log D\lesssim1/r$. Optimising, $r\le\sqrt{\log n}/\mathrm{polyloglog}$ and the exponent is $\Theta(n(\log\log n)^{3/2\pm o(1)}/\sqrt{\log n})$: the $\sqrt{\log n}$ is forced because $Q\log r=O(\log n)$ and the Taylor cost scales as $\sqrt{\log\log n/Q}$.

*Contraction route.* The controlling quantity is the **number of mode monomials under a 2-adic weight budget**, $\exp(\Theta(\sqrt{Mp_t/D}))=\exp(\Theta(M/\sqrt u))$: a partition-number count (generating product $\prod_j(1-e^{-\theta j})^{-6M/D}$, Hardy–Ramanujan growth $e^{c\sqrt N}$). The retained valuation levels satisfy $u\le a=\log_2L$, and $L$, $D_{\mathrm{arr}}=r^{2a}$ and the precision $p\le s\lambda^{O(1)}2^a$ must be polynomial in $s$ (packing Lemma D.2 needs $M\ge2D_{\mathrm{arr}}^2\Delta$; packet entries are evaluated by brute force in $\exp(O(L\log s))$; space must stay polynomial). Hence $u=O(\log s)$, the root call alone branches $2^{\Theta(s/\sqrt{\log s})}$ ways, and the leaf threshold is $H=s/\sqrt\lambda$. **Floor of the scheme: $2^{\Theta(s/\sqrt{\log s})}$ for $s$-wire networks**, i.e. $2^{\Theta(m/\sqrt{\log m})}$ for linear-size CNFs and $2^{n^{1-o(1)}}$ in general. The $\log\log n$ in the dense case comes from the $O(n\log\log n)$ wires needed to index monomials after sparsification with $B=(\log n)^{O(1)}$ (eq. `sharp-wire-budget`), exactly parallel to the occurrence-bound source of Anthropic's $\log\log n$.

To push below: $2^{n^{1-\varepsilon}}$ would need $u=s^{\Omega(1)}$ valuation levels, hence packets of $L\ge2^{s^{\Omega(1)}}$ slots and $2^{s^{\Omega(1)}}$-bit precision; the mode count would be fine ($2^{s^{1-\Omega(1)}}$) but brute-force packet evaluation ($\exp(L\log s)$) and polynomial space are lost, so a genuinely new packet-evaluation idea is required. Polynomial time is out of reach for this scheme: the mode count is $\exp(\Omega(M/\sqrt u))$ for any $u\le M$ and the recursion still ends in $2^H$ leaves. The paper makes no claim beyond $\sqrt{\log}$ and poses no conjecture about improvement.

### (c) Comparison with the Anthropic method

*Not the same algorithm.* Anthropic: fixed-size grid levels, the signed eight-square decomposition of a crossing $[x=v][y=u]$ into integer pieces cheap row-wise or column-wise, balancing by random grouping, recursion $e_{\ell+1}=\rho e_\ell+O(1/K)$ with constant $K$ per level, integer arithmetic, no interpolation. OpenAI: a one-parameter polynomial deformation $W(T)$ of the wire identifications with $W(0)=I$, Hermite/Taylor recovery of the value at $0$ from $Q$ points where the network is block-diagonal up to low-rank/low-weight corrections, and either a swap-matrix design (body) or a 2-adic Cauchy-matrix recursion (Appendix D). Neither paper cites the other (OpenAI's revision is dated 2026-10-25, Anthropic's 2026-10-26; OpenAI's TeX contains no "Anthropic", "eight-square", "Hurwitz" or "Austrin"). Both are "subexponential exact counting by a global algebraic identity that trades crossing bits for a polynomial number of signed/truncated terms"; both rely essentially on cancellation (signs; 2-adic truncation).

*Same exponents.* Both get $2^{O(m/\sqrt{\log m})}$ on linear-size instances and $2^{O(n\log\log n/\sqrt{\log n})}$ in general, and both $\sqrt{\log}$'s come from a partition-number count (Anthropic App. B pieces, $\rho=1/\sqrt2$; OpenAI eq. `tensor-partition-count`). This coincidence suggests a common abstraction — "weighted-degree truncation with budget $B$ over $w$ generators costs $e^{c\sqrt{Bw}}$ terms" — worth isolating as a barrier statement for our project. In the body route OpenAI's exponent is weaker by $\log\log n$ than Anthropic's Theorem 1; in the Appendix D route they coincide.

*Implications.* Neither result implies the other formally (different algorithms, same conclusion). The two Lean artifacts are independent machine-checked proofs of `ETH is false` in two different TM formalisations (Mathlib `FinTM2` vs. a custom `PrimitiveMachine`), which is the strongest evidence available: a shared error would have to be in Lean itself or in both 200-line statement files. Our scheme-level floor (`attempts/sat-scheme-exponent-limit.md`, $e(K)\ge c/\log_2K$) is specific to the Anthropic grid scheme and says nothing about the OpenAI scheme; the floor for the latter is stated in §6(b) above and should be written up separately.

### (d) Consequences for our project

Dead (now with two independent proofs and two Lean certificates): ETH, SETH, #ETH, Gap-ETH, NSETH and their randomized versions; every heuristic of the form "3-SAT/#3-SAT needs $2^{\Omega(n)}$ on TMs or word-RAMs"; "cancellation-free counting is as hard as counting"; branchwidth/tree-contraction lower bounds as representatives of all algorithms; and, if Appendix D holds, any hope that $\mathrm E^{\mathrm{NP}}$ has circuits of size $o(n\sqrt{\log n})$. Also dead as hardness evidence: #ETH-based $2^{\Omega(v)}$ bounds for counting perfect matchings, independent sets and colorings (Cor. 1.3).

Untouched: P vs NP and NP vs coNP; Orthogonal Vectors, 3SUM, APSP, $k$-Clique hypotheses; any $2^{n^{\varepsilon}}$-type lower bound; everything reached only through polynomial-size reductions. Both groups achieve exactly $2^{n/(\log n)^{1/2+o(1)}}$ and both schemes have structural floors at $2^{n^{1-o(1)}}$, so the open frontier for our project moves to: (1) is $2^{n/\sqrt{\log n}}$ a barrier for interpolation/signed-expansion methods (the partition-number abstraction)? (2) does any $2^{n^{1-\varepsilon}}$ algorithm exist, and if not, what is the right replacement hypothesis ("weak ETH": $2^{n^{1-o(1)}}$)?

---

## Sources (URLs used)

- https://github.com/openai/math (commits `4eaee875…` 2026-10-29, `7ef5c0cc…` 2026-10-26, `42907c9e9` 2026-10-26); `preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/{paper.pdf,README.md,build/*.tex}`; `lean/ComparatorChallenges/SubexponentialSAT.{lean,json}`; `lean/docs/378.md`; `lean/OAI/Algorithms/SubexponentialSAT/`; `lean/lake-manifest.json`; `history.md`; `README.md`; `CONTENTS.md` (family 378).
- https://ethdiscussion.blog/ ; https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/ ; https://ethdiscussion.blog/2026/10/29/links-to-other-work/ ; https://ethdiscussion.blog/2026/10/30/lean-replications/
- https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html
- https://www.cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf
- https://shivakintali.github.io/papers/ETH.pdf
- https://emanueleviola.wordpress.com/2026/10/27/on-eth-3sum-integer-multiplication-etc-being-false/
- https://thenextweb.com/news/openai-exponential-time-hypothesis-false-kakeya-yang-mills ; https://www.popularai.org/p/openai-exponential-time-hypothesis-proof ; https://aicybr.com/blog/openai-exponential-time-hypothesis-eth-lean-proof-verification ; https://news.ycombinator.com/item?id=50251661
- Not fetchable from this session: https://msellke.com/Files/ETH-False-Slides.pdf ; https://openai.com/index/building-scientific-understanding-with-academic-communities/ ; https://x.com/rrwilliams/status/2114833319431209352 ; https://github.com/totobusnello/eth-subexp-note
- Project files used as template/comparison: `/home/claude/PNP-work/Claude/audit/reports/eth-manuscript-audit.md`, `/home/claude/PNP-work/Claude/attempts/sat-scheme-exponent-limit.md` (status line).
