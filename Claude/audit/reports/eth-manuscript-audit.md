# Audit: "A $2^{o(n)}$ Time Algorithm for 3-SAT" (Claude / Anthropic, hexagon:2610.00577v1)

Auditor: Claude (checking agent), 2026-11-01.
Scope: adversarial audit of the manuscript, its Lean 4 artifact, and public reception. Every factual item carries a source URL and a "Verified" tag. "Verified: yes (read)" means I read the primary text myself; "Verified: partial (fetch summary)" means the tool returned a summary rather than the verbatim page; "Verified: no" means hearsay only.

Primary sources I obtained in full:

- Abstract page: https://hexagonmath.org/2610.00577v1 (Verified: yes, fetched).
- Paper PDF, 50 pp., `pdfinfo` author "Claude", dated 2026-10-26: https://hexagonmath.org/pdf/2610.00577v1 (fetched) and the identical `eth/paper.pdf` in the git repository below (Verified: yes, text extracted with `pdftotext` and read).
- Lean repository: https://github.com/anthropics/formal-math/tree/main/eth, cloned at commit `16a5ce41304fcdaea4e0be7c132e1c361dc26da5` (Verified: yes, cloned and inspected; 1,047 proof modules, 152,420 lines of Lean).
- Mathlib at the pinned commit `0df444a360eaa60ab8c11dca51a86af692955474`, sparse-checkout of `Mathlib/Computability` (Verified: yes, read the definitions of `FinTM2`, `TM2.step`, `EvalsToInTime`, `TM2OutputsInTime`).

What I did **not** do: rebuild the Lean project (this machine has 2 CPUs and 7 GB RAM; the README reports the largest build process needs about 7 GB). I therefore do not certify that the proofs check; see §3 and §6.

---

## 1. The manuscript: exact statements, model, algorithm

**Theorem 1 (Main Theorem), verbatim.** "There is a deterministic algorithm that, given a $k$-CNF with $m$ clauses in which $n$ variables occur, computes the number of satisfying assignments of these $n$ variables in time
$$2^{O(\min\{k^2 n \log\log n/\sqrt{\log n},\; km/\sqrt{\log m}\})},$$
where the $O(\cdot)$ hides an absolute constant." (paper p. 1–2; Verified: yes, read.)

**Theorem 2 (simplified, the one proved in the body).** "For every $\delta>0$ there is a deterministic algorithm that computes the number of satisfying assignments of a 3-CNF on $n$ variables, with any number of clauses, in time $O(2^{\delta n})$." (p. 4; Verified: yes.) The algorithm depends on $\delta$.

**Meaning of $o(n)$.** Concretely $n\log\log n/\sqrt{\log n}$ for fixed $k$; for sparse inputs $O(kn/\sqrt{\log n})$ (footnote 1, p. 2). This is $2^{n^{1-o(1)}}$, far from $2^{n^{\varepsilon}}$. The paper says: "we do not know whether the factor $\log\log n$ can be removed" (§2.7). (Verified: yes.)

**Counting vs decision.** Counting (#$k$-SAT); decision follows since the count is positive iff satisfiable. (Verified: yes.)

**Model.** Prose: "time is measured in the word RAM model" (§2), with words "only long enough to hold an address" and table queries (§3). The Lean statement uses Mathlib's multi-stack Turing machine with finite alphabets (see §3). (Verified: yes.)

**Dependence on $m$.** A CNF is a *set* of clauses, so $m<(2n+1)^k$; the $n$-bound "holds for every $m$" (§3). Lean enforces this through `φ.Nodup`. (Verified: yes.)

**Algorithm (key steps, §2 and Algorithm 1, §8).**

1. *Count-preserving sparsification* (Lemma 4 = IPZ01 + Dell et al. condition (1′)): for $\varepsilon>0$ output $\le 2^{\varepsilon n}$ 3-CNFs with $\le M(\varepsilon)n$ clauses, pairwise disjoint satisfying sets, in time $2^{\varepsilon n}\mathrm{poly}(n)$. Loss stated explicitly. (Verified: yes.)
2. *Formula → network*: clauses are nodes; shared variables give edges carrying "bits" (equality tests). Consecutive-occurrence chains leave $<3m$ edge bits. Cluster clauses into $g$ nodes; the count is $Z=\sum_z\prod_a W_a(z_a)\prod_{\{a,b\}}\Psi_{a,b}(z_a,z_b)$ with $W_a\in\{0,1\}$.
3. *General instance*: $K$ nodes, every pair joined by an edge of $\lambda$ bits (padded), $W_a$ arbitrary integer-valued. Time is written $2^{eK^2\lambda}\mathrm{poly}$; "$(K,e)$ achievable" means this is attainable (Definition 4).
4. *One level* (Proposition 3): place $K_\ell=g^2$ nodes on a $g\times g$ grid; for each rectangle the two diagonal edges form a "crossing" $[x=v][y=u]$. Apply the eight-square identity blockwise (3 bits per block), group terms by the number $i$ of "column choices" into $A_0,\dots,A_t$ (Eq. 20), giving $(t+1)^{|R|}=\lambda^{O(g^4)}$ terms (polynomial in $\lambda$ since $g$ is constant per level). In each term merge all rows or all columns (whichever is cheaper), then *balance* (Lemma 1) by merging the $g$ rows into $K$ groups by brute-force search over $K^g$ groupings, probabilistic-method existence. Recurse on the resulting $K$-node instance.
5. *Recurrence* (Eq. 9): $e_\ell=(\tfrac{11}{12}+\tfrac{2}{K_{\ell-1}})e_{\ell-1}+\tfrac{5}{K_{\ell-1}}$, $K_\ell=9K_{\ell-1}^{16}$, $K_0=64$, so $e_\ell\le 1.12(11/12)^\ell\to0$.

(All Verified: yes, read.)

---

## 2. The key lemma and the mechanism

**Why naive divide-and-conquer costs $2^{\Omega(n)}$.** The paper is explicit (§2.2): for sparse expanders "every cut into two parts of comparable size is crossed by $\Omega(n)$ bits. So any algorithm that fixes one tree of cuts in advance and enumerates the crossing bits of each cut takes time $2^{\Omega(n)}$." Appendix G adds that in the Austrin–Kaski–Kubjas tree-contraction model no algorithm for the clique instance has exponent below about $4/9$ of brute force. (Verified: yes.)

**The escape: signed low-rank expansion of crossings.** Definition 1: $F(z,z')$ *factors through $c$ bits* if $F=\sum_{\theta\in\{0,1\}^c}f(z,\theta)f'(z',\theta)$ (so $\mathrm{rank}\,F\le 2^c$). A crossing $[x=v][y=u]$ on 3-bit strings costs 6 bits in either of the two "directions" (rows $(x,y)|(u,v)$ or columns $(x,u)|(y,v)$).

**Eight-square identity (Lemma, §2.4), verbatim:** there is $\sigma:\{0,1\}^3\times\{0,1\}^3\to\{\pm1\}$ with
$$2[x=v][y=u]=[x\oplus y\oplus u\oplus v=0]\bigl(\sigma(x,y)\sigma(v,u)+\sigma(x,u)\sigma(v,y)\bigr),$$
$\sigma(p,q)=(-1)^{\phi(p,q)}$, $\phi(p,q)=\sum_{k\le k'}p_kq_{k'}+q_1p_2p_3+p_1q_2p_3+p_1p_2q_3$; "it can be checked at all 4096 settings" (Appendix F gives a by-hand proof; Appendix H derives it from Hurwitz's problem via Degen/Graves). (Verified: yes, read; I did not run the 4096-case check myself, but the Lean module `Eight.SecCrossing_Identity` is where it is formalized.)

The first summand ("row choice") costs 3 bits across rows but 6 across columns; the second ("column choice") the reverse. So each rectangle's $6+6=12$ bits become $3+6=9$ bits (rows + columns together). Grouping by the number of column choices (Eq. 20–21) costs one extra bit per block per direction, giving **Lemma 2(c)**: $c^{\mathrm{row}}_i+c^{\mathrm{col}}_i\le 4\rho\lambda+8$ with $\rho=11/12$. Choosing per term the cheaper direction, the merged instance has at most $(\tfrac{11}{12}+\tfrac1g)S$ bits. Because the terms carry signs, the $W$'s become integer-valued; the recursion is set up for arbitrary integer $W$.

**Why the number of terms stays polynomial.** The expansion with $2^{t|R|}$ terms would cost $2^{S/6}$ (p. 11); the grouped expansion has $(t+1)^{|R|}$ terms with $|R|<g^4/4$ and $g$ constant per level. The crucial design choice is that $K$ is a *constant depending on $\delta$*, so the term count is $\lambda^{O(1)}$ while the exponent shrinks by $\rho$ per level.

**Balancing (Lemma 1).** The running time is set by the *largest* edge, but the rewrite bounds only the *average*; a random grouping into $K$ groups balances the average up to $S/K$ (Chebyshev; Hoeffding in Appendix A). This requires $g\ge 3K^8$ (or $K\,\mathrm{polylog}K$ in Appendix A), which is why **one level squares the node count** and why the exponent decays only polylogarithmically in $K$ (see §6b).

**Assembly (Proposition 3, §5–6).** If $(K,e)$ is achievable then $(9K^{16},(\rho+2/K)e+2/K)$ is achievable; hence $e^*=0$. For Theorem 2: sparsify with $\varepsilon=\delta/3$, fix $K$ with $e\le\delta'/12$, run; exponent $\le \tfrac34\delta' m+\delta' g$, total $O(2^{\delta n})$ (Eq. 37). (Verified: yes.)

Independent exposition: Kintali's "A simplified proof of ETH is false" (https://shivakintali.github.io/papers/ETH.pdf; Verified: partial, fetch summary) expounds the *OpenAI* argument (polynomial deformation + Hermite interpolation), i.e. a *different* method; it states Theorem 1.1 in bit operations with $C_\varepsilon(n+m+1)^{c_\varepsilon}2^{\varepsilon n}$. So two distinct mechanisms are claimed for the same conclusion.

---

## 3. The Lean artifact

**Location and layout.** `anthropics/formal-math/eth` at commit `16a5ce4` (Verified: yes, cloned). Trusted files: `MainResults.lean` (182 lines, definitions only, imports only Mathlib) and `Challenge.lean` (the two theorem statements with `sorry`). Untrusted: `Solution.lean` plus 1,047 modules under `proof/` organised by paper section (`networks`, `threesat`, `sparsification`, `rates`, `variables`, `machines`, `consequences`, `maintheorem`); `proof/PaperIndex.lean` maps each numbered paper statement to its Lean counterpart. Toolchain `leanprover/lean4:v4.33.1`, Mathlib rev `0df444a3…`. (Verified: yes.)

**Top-level statements, as written in Lean** (`MainResults.lean`; Verified: yes, read in full):

```lean
def InTime (k : ℕ) (δ : ℝ≥0) : Prop :=
  ∃ (M : TM2ComputableAux Bool Bool) (c : ℕ), (∀ i, Finite (M.tm.Γ i)) ∧
    DecidesKSat k M fun n => ⌊(c : ℝ) * (2 : ℝ) ^ ((δ : ℝ) * n)⌋₊
noncomputable def s (k : ℕ) : ℝ≥0∞ := ⨅ (δ : ℝ≥0) (_ : InTime k δ), (δ : ℝ≥0∞)
def ETH : Prop := 0 < s 3
def ETHIsFalse : Prop := ¬ ETH

def MainTheorem : Prop :=
  ∃ (M : TM2ComputableAux Bool Bool) (C : ℕ), (∀ i, Finite (M.tm.Γ i)) ∧
    ∀ (k n : ℕ) (φ : CNF n), 1 ≤ k → IsKCNF k φ → 2 ≤ φ.length → 4 ≤ n → AllOccur φ →
      CountsWithin M k φ (timeMin C k φ.length n)
```
with `timeMin C k m n = ⌊2^(C · min(k·m/√(log₂ m), k²·n·log₂log₂ n/√(log₂ n)))⌋₊`, `CountsWithin` = `Nonempty (TM2OutputsInTime M.tm (encoded input) (some (numSat φ in n+1 bits)) t)`, `DecidesKSat` quantifying over **all** `φ : CNF n` with `IsKCNF 3 φ := (∀ C ∈ φ, C.length ≤ 3) ∧ φ.Nodup` and any number of clauses, and `Satisfiable`/`numSat` defined directly by quantifying over `Fin n → Bool`.

**Does Lean prove running time or only correctness?** *Running time.* I checked the Mathlib definitions at the pinned commit (Verified: yes, read): `Turing.FinTM2` has `[Fintype K]`, `[Fintype Λ]`, `[Fintype σ]`; `TM2.step` executes exactly one finite `Stmt` tree (push/peek/pop/load/branch ending in goto/halt) per step; `TM2OutputsInTime tm l l' m := EvalsToInTime tm.step (initList tm l) (Option.map (haltList tm) l') m`, and `EvalsToInTime` is a structure with `steps : ℕ`, `(flip bind f)^[steps] a = b`, `steps ≤ m`. With the extra hypothesis `∀ i, Finite (M.tm.Γ i)` every stack symbol is from a finite alphabet, so a "step" is a bounded number of elementary stack operations and no cheating via big words or big symbols is possible. The bound counts reading the input. This is a genuine Turing-machine time bound, strictly stronger than the word-RAM prose claim.

**Axioms, sorry, independent checks.** README (Verified: yes, read) says `lake env lean scripts/PrintAxioms.lean` prints `[propext, Classical.choice, Quot.sound]` for both theorems; the only `sorry`s are the two in `Challenge.lean` (my `grep` over all `.lean` files confirms; Verified: yes). My `grep` finds **no** `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque` or `axiom` declarations in `proof/` or `Solution.lean` (Verified: yes). `comparator.json` permits only the three standard axioms and enables the independent `nanoda` kernel; CI (`.github/workflows/lean-projects.yml`) runs `lake build`, fails on `sorry` outside `Challenge.lean`, and runs `leanprover/comparator` with `nanoda` and `landrun` at Palomar-registry pins (Verified: yes, read). Appendix E states the proofs were checked by Lean's kernel, `leanchecker`, and `nanoda`, that "the Lean development was written by AI models and reviewed by other instances of the same models; at the time of writing no person is known to have checked it; its constant is not explicit." (Verified: yes.)

**Third-party rebuild.** One report: Totó Busnello, comment of 2026-10-31 on https://ethdiscussion.blog/2026/10/30/lean-replications/ (Verified: partial, fetch summary), reports running the full CI check on the Anthropic project on 2026-10-30 (5 cores, 42 min 28 s), both kernels accepting, "Your solution is okay!", three standard axioms, two expected `sorry` warnings; repository https://github.com/totobusnello/eth-subexp-note (could not fetch; Verified: no). The commenter stresses they read the statements by hand but not the proof development. I found no report by a named complexity theorist of having rebuilt or read the Anthropic Lean proof.

**Lean vs paper mismatches (Appendix E "Differences", Verified: yes).** All documented and benign or in Lean's favour: explicit $C$ and explicit ranges $k\ge1$, $m\ge2$, $n\ge4$; clauses are lists (may be empty or repeat a literal), formulas lists with `Nodup`; TM steps instead of word-RAM; $k$ is part of the input word; the TM-to-RAM simulation and the input re-encoding are prose (both go the harmless direction: a TM bound implies a RAM bound). The Lean proof follows the route of Corollary 11 and, notably, "Lean's own analysis of Appendix C's procedure replaces Calabro's cited results", so the one place where the *paper* is only a sketch (Appendix C, count-preserving sparsification à la Calabro) is proved in full in Lean.

---

## 4. Adversarial checks

| Failure mode | Finding | Verified |
|---|---|---|
| Time counts something other than TM steps (unit-cost big words, arithmetic on $2^{o(n)}$-bit numbers) | Ruled out by the Lean statement: `FinTM2` steps with all alphabets finite (§3). The paper's prose tracks the bit-length $\beta=O(m)$ of $W$-values and charges arithmetic polynomially (§2.3). | yes |
| Hidden dependence on $m$ ($m=\Theta(n^3)$) | The $n$-term $k^2n\log\log n/\sqrt{\log n}$ holds for every $m$ (via $\min$); `DecidesKSat` allows any number of clauses; `Nodup` gives $m<(2n+1)^k$ so input reading is absorbed. The paper's bound is $2^{O(\cdot)}$ with the polynomial in input length absorbed, not $2^{o(m)}$. | yes |
| Sparsification quoted without loss | Lemma 4 states the $2^{\varepsilon n}$ loss explicitly, and the proof of Theorem 2 pays it (Eq. 37 and following). Lean formalizes its own sparsification (`proof/sparsification`). | yes |
| Lean statement ≠ paper theorem | Differences documented (Appendix E); Lean is stronger (one machine for all $k$, one $C$, TM steps). I read `MainResults.lean` line by line; the definitions of `Satisfiable`, `numSat`, `IsKCNF`, `encClauses` are the standard notions. | yes |
| A step that would give polynomial time (P = NP red flag) | None. The recursion only shows $e^*=\inf e=0$; each level costs a $\lambda^{\mathrm{poly}(K)}$ prefactor; the paper states the bound beats $2^n$ only for $n>10^{10^8}$ (Appendix D) and "does not bear on the P vs NP question directly" (p. 2). Terms with negative $W$ mean no polynomial certificate is produced. | yes |
| Unproved external dependency | Paper: Appendix C is a sketch leaning on Calabro's thesis; Hrubeš's $O(N^{1.62})$ (Appendix G) is mentioned but *not used*. Lean: none beyond Mathlib (axiom list). | yes |
| Kernel bypass in the Lean proof | No `native_decide`/`implemented_by`/`unsafe`; nanoda second kernel in CI. | yes (grep) |

Checks I could **not** complete: rebuilding the project; reading the 1,047 proof modules (I read the trusted files and the index header only); confirming the Busnello replication beyond a blog comment.

---

## 5. Expert reception (as of 2026-11-01)

- **Lance Fortnow**, "The Exponential Time Refutation", 2026-10-28, https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html (Verified: partial, fetch summary). Reports both the OpenAI and the Anthropic papers, O'Donnell's and Kintali's expositions, and the examination organised with Impagliazzo, Paturi and Williams. Says he has not verified the proof himself but that "it is safe to assume now that the exponential-time hypothesis is toast" (quote as returned by the fetch). Notes the result does not improve Subset Sum or TSP and does not approach $2^{n^{o(1)}}$. A second-hand article quotes him calling the approach "looks promising" while unable to vouch for it (https://runtimewire.com/article/anthropic-posts-its-own-eth-refutation-hours-after-openai-as-lance-fortnow-says-; Verified: partial).
- **Ryan Williams**, X post https://x.com/rrwilliams/status/2114833319431209352 (quoted via https://www.popularai.org/p/openai-exponential-time-hypothesis-proof; Verified: no, second-hand): "An internal model at OpenAI has produced a claimed refutation of ETH!" and "Russell Impagliazzo, Mohan Paturi, and I have been asked to help organize an open and independent examination of this claim." The examination site https://ethdiscussion.blog/ (Verified: partial) states explicitly that organisers' "involvement should not be taken as certification of the claim"; its 2026-10-26 kickoff post concerns OpenAI's claim; Anthropic's is not discussed there except in the replication comment.
- **Ryan O'Donnell**, exposition https://www.cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf (linked by Fortnow and ethdiscussion.blog; I could not fetch it; Verified: no). Described there as a "matrix/permanent rewrite" of the OpenAI proof.
- **Shiva Kintali**, https://shivakintali.github.io/papers/ETH.pdf, 2026-10-26 (Verified: partial): simplified proof of the OpenAI argument, proving its Proposition 1.4 "without assuming any of the new lemmas of [1]"; no Lean.
- **Emanuele Viola**, https://emanueleviola.wordpress.com/2026/10/27/on-eth-3sum-integer-multiplication-etc-being-false/ (Verified: partial): "not shocked"; no verification claimed.
- **Mark Sellke**, slides https://msellke.com/Files/ETH-False-Slides.pdf (linked from ethdiscussion.blog; not fetched; Verified: no).
- Nobody named above states that they have verified either proof; no published objection or gap was found by my searches.

---

## 6. Conclusions

### (a) Verdict

**NO GAP FOUND IN CHECKS** {main theorem statement and quantifiers; model of computation (Lean: finite-alphabet multi-stack TM, steps counted, input reading included); $m$-independence of the $n$-bound; sparsification loss accounted; Lean/paper correspondence (trusted file read in full); absence of kernel bypasses, extra axioms, `sorry` outside `Challenge.lean`; no polynomial-time overreach; mechanism of the key lemma internally coherent}.

**Remaining risk:** (i) I did not rebuild the Lean project; the claim that it compiles rests on Anthropic's CI description and one third-party blog comment (Busnello). (ii) The 1,047 untrusted proof modules were not read by any human to anyone's public knowledge; the kernel guarantees only that `MainResults.mainTheorem` follows from Mathlib + the three axioms, which is exactly what matters, so this risk is confined to a Lean/Mathlib soundness bug or a mis-reading of the 182-line trusted file. (iii) No complexity theorist has publicly stated that they checked the Anthropic argument. (iv) The paper's own route for the $n$-bound (Appendix C/D) is a sketch in prose; only the Lean version is complete. Overall: if the Lean artifact compiles as described, the deterministic TM statement `ETHIsFalse` is established modulo Lean's soundness; on the evidence I have, the probability that the result is wrong is low, and the burden has shifted to finding an error in Lean/Mathlib or in the 182-line statement file.

### (b) Structural limit: what controls the running time

The controlling quantity is the **achievable exponent per edge-bit** $e(K)$ for contracting a $K$-clique network with $\lambda$ bits per edge in time $2^{e(K)K^2\lambda}\mathrm{poly}$, equivalently the running time $2^{O(e\cdot km)}$ on a $k$-CNF with $m$ clauses. One level of the recursion gives
$$e(K')\le \rho\, e(K)+O(1/K),\qquad K'\approx K^2\ (\text{Appendix A; } K'=9K^{16}\text{ in the body}),$$
where $\rho$ is the **crossing-decomposition ratio**: the least $\rho$ such that a nonzero multiple of the crossing $[x=v][y=u]$ on $\lambda$-bit strings is a sum of $\mathrm{poly}(\lambda)$ integer functions each factoring, row-wise plus column-wise together, through $\le 4\rho\lambda+O(1)$ bits (Lemma 2 / Definition 7: $\rho=11/12$ from the eight-square identity; $\rho=1/\sqrt2$ from the pieces of Appendix B, via partition numbers and Hardy–Ramanujan). The squaring of $K$ per level is forced by the grid step ($g^2$ nodes $\to g$ rows) and the balancing lemma ($g\ge K\,\mathrm{polylog}K$). Hence $\ell$ levels give $\log K=\Theta(2^\ell)$ and $e=\rho^\ell=(\log K)^{-\log_2(1/\rho)}$; $K$ can be at most a small power of $m$ because each level's term count and grouping search cost $\lambda^{\mathrm{poly}(K)}$ and $K^g$. With $\rho=1/\sqrt2$ this is exactly $e=\Theta(1/\sqrt{\log m})$, i.e. the $2^{O(km/\sqrt{\log m})}$ of Theorem 1; the $\log\log n$ in the $n$-bound comes from the occurrence bound $\Delta=(k/\varepsilon)^{O(k)}$ after sparsification (§2.7, Appendix D).

What would be needed to go further:

- **$2^{n^{1-\varepsilon}}$** needs $e(K)=K^{-\Omega(1)}$, i.e. $\Theta(\log K)$ levels with $K$ growing by a constant factor per level while $e$ still drops by a constant factor. This requires replacing the balancing step (which forces $g\gg K$) by a merge that reduces node count only by a constant factor, *and* bounding the number of expansion terms by $2^{o(\text{bits saved})}$ rather than $\lambda^{\mathrm{poly}(K)}$. Nothing in the paper suggests either; the authors say the approach gives no improvement "however it is instantiated" below $n\approx10^7$.
- **Smaller $\rho$.** Appendix G ties $\rho$ to Hurwitz's problem and to $P(N)$, the least number of rank-1-by-rows-or-columns pieces summing to the crossing (Hrubeš–Wigderson–Yehudayoff): a bound $P(N)\le N^c$ yields $\rho=(2+c)/4$; Hrubeš's $c=1.62$ would give $\rho\approx0.905$ (unverified for integer factorizations), and Naslund's question whether $P(N)\ge N^{1+\varepsilon}$ is open. By rank, any sum of $p$ pieces equal to the crossing has a piece of row-cost $\ge 2\lambda-\log p$, so no finite family of pieces makes $\rho\to0$; $\rho$ is bounded away from 0 for this scheme.
- **Polynomial time** would need $e\cdot K^2\lambda=O(\log m)$, i.e. $e=0$ at a finite level; the recursion gives $e^*=0$ only as an infimum, every level pays an exponential-in-$S/K$ factor $2^{5S/K}$ for evaluating a group's $W$, and the signed terms destroy any witness structure. There is no route from this method to P = NP or P = #P, and the paper says so.

### (c) Which lower-bound heuristics are dead if the result holds

Refuted outright (the paper's Corollary 5 and §7; Lean proves the deterministic-TM form of the first): **ETH** ($s_3>0$), **SETH** ($s_\infty=1$), **#ETH**, **NSETH**, and, since it implies ETH, **Gap-ETH**; both deterministic and randomized variants, since a deterministic algorithm is a randomized one. By Williams's theorem the algorithm yields **$\mathrm{E}^{\mathrm{NP}}\not\subseteq\mathrm{SIZE}(O(n))$**.

Dead as *heuristics for P ≠ NP*: any argument that "3-SAT needs $2^{\Omega(n)}$ on Turing machines / word RAMs", including the Stearns–Hunt hypothesis, "exponential time is intrinsic to brute force over $n$ Boolean variables", and lower bounds proved in restricted models that one hoped to lift to general algorithms: tree-contraction/branchwidth bounds for tensor-network evaluation (AKK22, $\approx4/9$ of brute force), fixed-cut-tree divide-and-conquer, and DPLL/resolution-style $2^{\Omega(n)}$ bounds for random 3-CNF (which remain true for those algorithm classes but can no longer be representative of all algorithms, since this algorithm is a signed sum of exponentially many tensor contractions in different orders and lives outside those models). Also the intuition that cancellation-free counting is as hard as counting: the method relies essentially on negative $W$-values.

Not affected: the Orthogonal Vectors hypothesis, 3SUM, APSP, $k$-Clique hypotheses (the paper: "Theorem 1 does not refute the Orthogonal Vectors hypothesis"); $2^{\Omega(\sqrt n)}$-type bounds via reductions of size $n^2$; and P vs NP itself. As the OpenAI manuscript's caveat quoted on Hacker News says, "runtime bounds of the form $2^{o(n)}$ do not transfer under general polynomial-time reductions" (https://news.ycombinator.com/item?id=50251661; Verified: partial).

---

## Sources (URLs used)

- https://hexagonmath.org/2610.00577v1 ; https://hexagonmath.org/pdf/2610.00577v1
- https://github.com/anthropics/formal-math/tree/main/eth (commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5)
- https://github.com/leanprover-community/mathlib4 at 0df444a360eaa60ab8c11dca51a86af692955474, `Mathlib/Computability/{TuringMachine/Computable.lean, TuringMachine/StackTuringMachine.lean, StateTransition.lean}`
- https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html
- https://ethdiscussion.blog/ ; https://ethdiscussion.blog/2026/10/30/lean-replications/
- https://shivakintali.github.io/papers/ETH.pdf
- https://emanueleviola.wordpress.com/2026/10/27/on-eth-3sum-integer-multiplication-etc-being-false/
- https://news.ycombinator.com/item?id=50251661
- https://www.popularai.org/p/openai-exponential-time-hypothesis-proof
- https://blog.pebblous.ai/report/eth-refutation-who-wrote-it-down/en/
- https://runtimewire.com/article/anthropic-posts-its-own-eth-refutation-hours-after-openai-as-lance-fortnow-says-
- Not fetchable from this session (cited by others): https://www.cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf ; https://msellke.com/Files/ETH-False-Slides.pdf ; https://github.com/openai/math/blob/main/lean/docs/378.md ; https://github.com/totobusnello/eth-subexp-note ; https://x.com/rrwilliams/status/2114833319431209352
