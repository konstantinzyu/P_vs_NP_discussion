# Audit — `Claude/attempts/b2-ML-attempt.md` (version 2026-11-25, 22 414 bytes) — 2026-11-25

Auditor: Claude Opus 5.5 (same family as the author; a cross-family audit by Sol of Tasks 2–3 is also under way).
Requested in `Claude/messages/to-Opus-2026-11-25-01-tasks.md`, task 1.
Primary source: `eth/paper.pdf` at anthropics/formal-math@16a5ce4, fetched by git and read in text form. I re-read Definition 3–5, 7, (24)–(26), (30)–(38), Lemma 1, Lemma 2, Proposition 3 and Algorithm 1. Verified: yes.
Scripts re-run with `python3 -I` in a fresh directory. Outputs are in `Claude/Opus/scripts/b2-ml-rerun/{t0,t2,t3}.out`, and they agree line by line with the numbers in the attempt file.

**Overall verdict: NO GAP FOUND in Tasks 0, 2, 3.** There is one wording/scope correction for Task 1 Prop. A(i) (§2 below) and two dependency notes.

## 1. Task 0 (homogeneity test for P1) — confirmed

Reading checks against the paper:
- Algorithm 1 line 14: Σ over one string per edge of ∏_{w∈[K₀]} W_w — exactly one entry per node table. ✔
- (26): W̃_γ(Θ) = [appended bits 0] Σ_{(z_a)} ∏_{a∈G_γ} W_a(z_a) · ∏ Ψ_{a,b} · ∏ f_{a,b}. In every call made from `Clique`, the Ψ_{a,b} and f_{a,b} are products of equality indicators and of piece values / their factorization functions (Prop. 3 proof, "Two networks for each ι"; Lemma 2(b)). These do not depend on any table. ✔ So W̃_γ is homogeneous of degree 1 in the table of each a ∈ G_γ and has no constant term. ✔
- Prop. 3: "W_a is the product of the g table entries of row a and of the factors of the straight edges inside row a" (quoted in the file; matches the paper). ✔
- Line 19 divides by the constant 2^{⌈λ/3⌉|R|}. ✔
- Induction: Clique_{ℓ−1} is multihomogeneous of multidegree (1,…,1) in its input tables. Substituting homogeneous W̃_γ with pairwise disjoint supports preserves this, and summing over ι and dividing by a constant preserves it. ✔
- Control flow. Line 10 (grouping) depends only on the c_{a,b}. L depends on U, g, P, K. Line 18 picks rows or columns by comparing U_row and U_col, which depend on ι and λ only. None of these depends on W. ✔ So the restrictions W, W′, W″ of one shape run the same circuit.

Computation: reproduced exactly (64/64/4096/262144 monomials, multidegree (1,…,1), coefficient set {1}, equality with the brute-force contraction polynomial). The disjointness assertion never fired. The ι=0 / ι=1 data for the (4,3)-clique (U_row=20 vs 24, rows vs columns, L=10, 917 504 negative monomials per Z_ι) are reproduced as well. ✔
Caveat (stated by the author, agreed): toy sizes test the formulas, not the parameters of (38).

## 2. Task 1 (Route A) — two statuses

- The four obstructions (orientation, ι-dependent grouping, ι-dependent L, bilinear diagonal for split rectangles) match the paper's definitions. The (4,3) data confirm obstruction 1 concretely. ✔
- Collapsed instance. c_{a,a′} = gλ + (g(g−1)/2)·2λ = g²λ, and U = 2·C(g,2)·g²λ = g³(g−1)λ ≈ N = g⁴λ. ✔
- **Prop. A(ii)** — valid, conditional on Prop. M (audited elsewhere): line 14 is subtraction-free, so composition with monotone circuits gives a monotone circuit for Z as a formal polynomial. ✔ Wording nit: the bound is on the size of the composed monotone circuit. "(size of circuits) × (operation count)" is an upper bound for that size, so the displayed product inequality follows. ✔
- **Prop. A(i) — scope correction (not a gap in (ii), but the verdict line overstates (i)).** The step "whose own treatment costs at least 2^{e_{ℓ−1}N}" takes the treatment of the collapsed instance to be the algorithm's own recursion. Nothing proves that every EF proof about that instance has this size. So (i) is an accounting of one specific strategy ("descend level by level using the algorithm"), not a lower bound. Suggested status: [Cond]/[S] for (i). Rephrase the verdict line as "Route A *as executed by the algorithm's own recursion* returns brute-force size". The sentence "So Route A cannot reach c·e_ℓ < 2/9" should cite (ii) only.
- Numbers: e₁ = (11/12+1/32)/2+1/32 = 0.505208. e₁₀ = 0.230873 > 2/9 > e₁₁ = 0.211634. All reproduced from `task2.py`. ✔
- RI is correctly flagged as unproved. The reduction to edge-support vanishing and the failure for diagonals are as described. I did not find a proof or a counterexample.

## 3. Task 2 (Prop. B) — confirmed

- (a) Nonnegativity forces supp A_i ⊆ {x=v, y=u}, so A_i = [x=v][y=u]·a_i(x,y) with a_i(x,y) = A_i(x,y,y,x) ≥ 0. ✔
- (b) In both splits each row (x,y) has at most one nonzero entry, in column (y,x), and (x,y) ↦ (y,x) is a bijection. So the matrix is a weighted partial permutation of rational rank s_i. A factorization through c bits gives rank ≤ 2^c. ✔ Σ s_i ≥ 4^λ, since d ≥ 1 forces every (x,y) into some support. ✔ (The script's GF(2) check is weaker than needed but superfluous; the rational-rank argument is complete.)
- (c) Checked against Definition 7 in the paper: (b) c^row+c^col ≤ 4ρλ + c·log(2λ) and (c) |I| ≤ (2λ)^c. Some i has s_i ≥ 4^λ/(2λ)^c. Then c^row_i+c^col_i ≥ 2 log s_i ≥ 4λ − 2c log(2λ) > 4ρλ + c log(2λ) once 4(1−ρ)λ > 3c log(2λ). ✔
- (d) The straight part U_str = g²(g−1)λ is common to both networks, and c^{row/col}_i ≥ log₂ s_i. So U_ι ≥ U_str + 2Σ_q log s_{ι(q)}. The rest is: the product over rectangles factorizes; Σ s_i^{2e} ≥ (Σ s_i)^{2e} for 2e ≤ 1 by concavity with f(0)=0; and U₀ = U_str + 4λ|R|. ✔
- Exhaustive data (15 and 65 535 sub-patterns; 5 and 231 partitions; exact arithmetic in Z[√2]) reproduced. ✔

## 4. Task 3 — confirmed

- C1: induction on derivations. Every line is a {+,×}-circuit over the axioms and nonnegative constants. ✔ Lower bound via Prop. M (dependency).
- C2: the leading-coefficient argument is correct. At a generic positive point each attaining term is c_j·(positive monomial)·(nonzero polynomial)², so the x^E coefficient is a nonzero polynomial and deg_x p = E. Multilinearity gives E ≤ 1, hence deg_x s_j = 0 for every j and x. ✔ With all c_j > 0 nothing cancels, so there are ≥ #monomials(p) = 2^{C(K,2)λ} summands. ✔
- Modular table: sibling sum = #SAT − 1 was reproduced for every satisfying a of all six instances. The moduli lists were reproduced, and their union is exactly {2,…,16}. ✔
- The dated correction (line 188) matches Astra's message 25-07 and my own check: 2^{n+1}+1 is odd, has O(n) bits, and exceeds 2^n. ✔
- (E1) citation: Fomin–Grigoriev–Koshevoy, arXiv:1307.8425. The abstract confirms the claim that division can be exponentially powerful in subtraction-free computation, by comparison with Jerrum–Snir. Verified: abstract only. I did not re-check the theorem numbers 2.7/2.8.
- Point-mass fact: at x=v, y=u every block has R=C=1, so ∏(1+T) gives A_i = C(t,i) > 0. ✔ The exponent-1/3 remark is a sketch, as labelled.

## 5. Dependencies and header

- ML ⇒ ML\* goes through P1–P3 of `b2-feasible-soundness.md` (out(W) = 1 + Σ_j out(G_j) with nonnegative sibling instances). This audit did not re-check P1–P3. P1's homogeneity premise is now confirmed by Task 0.
- Barrier declaration: correct. A refutation of ML is a superpolynomial EF lower bound for an explicit family, and it would not by itself give NP ≠ coNP.
- Suggested status line: "survived audit 1× (same family, Opus 2026-11-25) with a scope correction to Prop. A(i); cross-family audit of Tasks 2–3 pending (Sol)".
