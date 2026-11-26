# Boolean circuit lower bounds for explicit functions — literature map

Compiled 2026-11-01. "Explicit" means the function is in $\mathrm{P}$ or $\mathrm{NP}$ unless a larger uniform class is named. Each item gives the statement, authors/year/venue, URL and a verification line. "Verified: abstract" means the statement was checked against the primary source's abstract/front matter this session; "Verified: secondary" means checked only via a reliable secondary source (survey, later paper's related-work section); "Verified: standard" means a classical result cited from memory of the standard reference, not re-fetched.

---

## 1. General Boolean circuits (basis $B_2$, all 16 fan-in-2 gates)

**Theorem (Blum 1984).** An explicit function needs $B_2$-circuits of size $3n-o(n)$. *Verified: standard* (Blum, TCS 28, 1984).

**Theorem (Find–Golovnev–Hirsch–Kulikov, FOCS 2016).** An explicit affine disperser for dimension $o(n)$ needs $B_2$-circuits of size $(3+\tfrac1{86})n - o(n)$. https://edwardahirsch.github.io/edwardahirsch/papers/386.pdf *Verified: secondary* (cited as prior work in Li–Yang and in TR26-260).

**Theorem (Li–Yang, STOC 2022).** There is an explicit function (affine disperser for sublinear dimension) needing $B_2$-circuits of size $3.1n - o(n)$. DOI 10.1145/3519935.3519976. *Verified: secondary* (DOI page refused the fetch; statement confirmed via TR26-260's abstract, which names it as the previous record).

**Theorem (Mishra–Santhanam, ECCC TR26-260, 19 Oct 2026) — NEW RECORD.** "There is a Boolean function in $\mathrm{P}$ which requires $B_2$ circuits of size $3.5n - O(\log n)$" (Thm 1.1; abstract states $3.5n-o(n)$). General form (Thm 4.1): any affine disperser for dimension $d$ needs size $3.5n - 7d$; instantiated with Xin Li's polynomial-time affine disperser for dimension $O(\log n)$. Technique: gate elimination with substitutions on independent *parameters* specifying input values rather than on inputs themselves. https://eccc.weizmann.ac.il/report/2026/260/ *Verified: abstract + full text (Thm 1.1, Thm 4.1, §1.5).* Preprint, not yet refereed.

**Barrier (Golovnev–Hirsch–Knop–Kulikov 2016).** Gate elimination by variable substitutions cannot prove bounds above $5n$; TR26-260 §1.5 states it is unclear what limit applies to parameter substitution. *Verified: via TR26-260 §1.5.*

**De Morgan basis $U_2$:** $5n-o(n)$ (Iwama–Morizumi 2002). *Verified: standard.*

**Related (not explicit): near-maximum bounds for uniform exponential-time classes.**
- Chen–Hirahara–Ren (STOC 2024, arXiv:2309.12912): $\mathrm{S_2E}/_1 \not\subset \mathrm{SIZE}[2^n/n]$ (infinitely often); corollaries for $\Sigma_2\mathrm{E}$, $\mathrm{ZPE^{NP}}/_1$. Proof relativizes. *Verified: abstract.*
- Z. Li (STOC 2024, arXiv:2310.17762): $\mathrm{S_2E}\not\subset \text{i.o.-}\mathrm{SIZE}[2^n/n]$, no advice; a.e. near-maximum bounds for $\Sigma_2\mathrm{E}\cap\Pi_2\mathrm{E}$ and $\mathrm{ZPE^{NP}}$. *Verified: abstract.*
- Ren–Williams (ECCC TR26-118, July 2026): near-maximum $2^n/n$ bound for $\mathrm{E^{prMA}}/_1$ (exponential time with promise-MA oracle, one advice bit), via iterative win-win + range avoidance + PCP. https://eccc.weizmann.ac.il/report/2026/118/ *Verified: abstract* (i.o./a.e. quantifier not stated in abstract).
These do not bear directly on $\mathrm{NP}$: the classes are above $\mathrm{NP}$ and the bounds come from diagonalization-type (relativizing) arguments.

**Open.** Any superlinear ($\omega(n)$) size lower bound for an explicit function against $B_2$ circuits. Any $\mathrm{SIZE}[n^k]$ bound for $\mathrm{NP}$ with $k>1$ is open for all fixed $k$ (Kannan's $\Sigma_2\mathrm{P}\not\subset\mathrm{SIZE}[n^k]$ is the known analogue).

---

## 2. De Morgan formulas and formula depth

**Theorem (Håstad 1998, SICOMP).** Andreev's function needs De Morgan formulas of size $n^{3-o(1)}$ (shrinkage exponent $\Gamma=2$). *Verified: standard.*

**Theorem (Tal 2014, FOCS; Tal 2017, STOC "Computing requires larger formulas than approximating", ECCC TR16-179).** Tightened to $\tilde\Omega(n^3)$; TR16-179 states its improvement is "roughly a $\log n$ factor" over previous bounds. The bound as quoted by Wang (TR26-127) is $\Omega(n^3/(\log n(\log\log n)^2))$. https://eccc.weizmann.ac.il/report/2016/179/ *Verified: abstract (order of magnitude only).*

**Y. Wang (ECCC TR26-127, July 2026).** Every $n$-leaf De Morgan formula has a $1/3$-approximating polynomial of degree $O(\sqrt n)$ with coefficient $\ell_1$-norm $2^{O(\sqrt n)}$ (tight). Claimed application: Andreev-type lower bound improves to $\Omega(n^3/(\log n\log\log n))$. https://eccc.weizmann.ac.il/report/2026/127/download/ *Verified: abstract; the lower-bound corollary is the author's claim, log-factor level only.*

**Cubic via majority compositions (Gál–Tal–Trejo Nuñez, ITCS 2019)** — alternative $\tilde\Omega(n^3)$ family. *Verified: search result (LIPIcs.ITCS.2019.35), not fetched.*

**Full binary basis formulas:** Nechiporuk (1966) $\Omega(n^2/\log n)$. *Verified: standard.*

**Depth.** Best explicit De Morgan depth lower bound is $(3-o(1))\log_2 n$ (Håstad). Bathie–Williams (ITCS 2024, ECCC TR23-184): (i) conditional — a slightly faster #SAT algorithm for conjunctions of $n^{1-\varepsilon}$ subformulas of size $n^{1+3\varepsilon}$ would give $(3+\varepsilon)\log_2 n$ depth; (ii) unconditional — SAT requires polylog-time-uniform NAND circuits of depth $\ge 3.603\log_2 n$ (uniform only). https://eccc.weizmann.ac.il/report/2023/184 *Verified: abstract.*

**KRW conjecture (Karchmer–Raz–Wigderson 1995): open.** $D(f\diamond g)\approx D(f)+D(g)$ would give $\mathrm{P}\not\subset\mathrm{NC}^1$. Status of partial results: proven for composition with universal relation and for certain inner functions (Edmonds–Impagliazzo–Rudich–Sgall; Håstad–Wigderson; Gavinsky–Meir–Weinstein–Wigderson 2014; Dinur–Meir 2016; de Rezende–Meir–Nordström–Pitassi–Robere 2020 for strong composition; Meir ECCC TR23-078 for "semi-monotone" composition). Chukhin–Kulikov–Mihajlin (arXiv:2410.10189, v3 Jan 2025): strong composition $\mathrm{KW}_{\oplus}\circledast \mathrm{KW}_f$ for random $f$ needs $n^{3-o(1)}$ leaves w.h.p.; the authors state this does not transfer to formula depth and gives no new explicit bound. *Verified: abstract (CKM); others: standard/secondary.*

---

## 3. Constant depth

### $\mathrm{AC}^0$
**Theorem (Håstad 1986).** Parity needs depth-$d$ circuits of size $2^{\Omega(n^{1/(d-1)})}$; tight. *Verified: standard.*

**Korten (ECCC TR26-221, Sept 2026).** Purely top-down proof of $\exp(\varepsilon_d n^{1/(d-1)})$ for Parity at every constant depth — new technique, not a quantitative improvement. https://eccc.weizmann.ac.il/report/2026/221/ *Verified: abstract.*

**Li–Zhong (ECCC TR26-261, 19 Oct 2026).** For fixed $d\ge3$, three explicit polynomial-time functions (inverse trace over binary fields, Goldreich–Tal trilinear function, a polynomial-evaluator) need depth-$d$ AND/OR circuits of size $2^{\Omega_d((n\log n)^{1/(d-1)})}$ — exceeds Håstad's parity bound by a $\log$ factor inside the exponent. https://eccc.weizmann.ac.il/report/2026/261/ *Verified: abstract only; preprint.*

### $\mathrm{AC}^0[p]$
**Theorem (Razborov 1987, Smolensky 1987).** For primes $p\ne q$, $\mathrm{MOD}_q$ and Majority need depth-$d$ $\mathrm{AC}^0[p]$ circuits of size $2^{\Omega(n^{1/(2(d-1))})}$ (exponent as cited by Oliveira–Santhanam–Srinivasan and Grewal–Kumar). *Verified: secondary.*

**Theorem (Oliveira–Santhanam–Srinivasan, CCC 2019).** Majority needs depth-$d$ $\mathrm{AC}^0[\oplus]$ size $2^{\Omega(n^{1/(2d-4)})}$ for $d\ge3$; tight $2^{\tilde\Theta(n^{1/2})}$ at $d=3$ and $2^{\tilde\Theta(n^{1/4})}$ at $d=4$; upper bound $\exp(\tilde O(n^{\frac{2}{3}\cdot\frac{1}{d-4}}))$ for $d\ge5$. DOI 10.4230/LIPIcs.CCC.2019.23 *Verified: abstract.*

**Grewal–Kumar (arXiv:2408.16406, 2024).** Razborov–Smolensky-type bounds $2^{\Omega(n^{1/2(d-1)})}$ lift without loss to $\mathrm{GC}^0(k)[p]$ (gates arbitrary on low-Hamming-weight inputs, $k=\Theta(n^{1/2d})$); algorithmic-method bounds lift to $\mathrm{GCC}^0$. *Verified: abstract.*

**Open.** Any superpolynomial bound for $\mathrm{AC}^0[m]$, $m$ composite (e.g. $m=6$) by combinatorial methods; $\mathrm{NP}\not\subset\mathrm{AC}^0[6]$ is open.

### $\mathrm{ACC}^0$ (algorithmic method)
**Theorem (Williams, CCC 2011 / JACM 2014).** $\mathrm{NEXP}\not\subset\mathrm{ACC}^0$. *Verified: secondary* (lacker.io summary; standard).

**Theorem (Murray–Williams, STOC 2018; SICOMP 2020).** For all $k,d,m$: some language in $\mathrm{NTIME}[n^{\log^{e} n}]$ ($e=e(k,d,m)$) has no depth-$d$ $\mathrm{AC}^0[m]$ circuits of size $n^{\log^k n}$, even with $n^{\log^k n}$ linear-threshold gates at the bottom layer ($\mathrm{ACC}^0\circ\mathrm{THR}$). I.e. $\mathrm{NQP}\not\subset\mathrm{ACC}^0\circ\mathrm{THR}$. https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf *Verified: full text (Thm 1.3).*

**Theorem (Chen–Ren, STOC 2020; SICOMP 2022).** For every $a$, $\mathrm{NQP}$ cannot be $(\tfrac12+2^{-\log^a n})$-approximated by $2^{\log^a n}$-size $\mathrm{ACC}^0$ circuits. *Verified: abstract (IAS seminar listing).*

**Theorem (Chen–Lyu–Williams, FOCS 2020).** For every $d,m$ there is $\varepsilon>0$ and $L\in\mathrm{E^{NP}}$ such that for all large $n$, $L_n$ cannot be $(\tfrac12+2^{-n^\varepsilon})$-approximated by $\mathrm{AC}^0_d[m]\circ\mathrm{THR}$ circuits of size $2^{n^\varepsilon}$ — almost-everywhere, strongly average-case. Also a.e. $\mathrm{E^{NP}}$-constructible rigid matrices and probabilistic-degree $\Omega(n/\log^2 n)$ bounds. https://ieee-focs.org/FOCS-2020-Papers/pdfs/FOCS2020-SFPLmbQgSLgOwZlanGgzq/962100a001/962100a001.pdf *Verified: full text.* (Note: the a.e. results are for $\mathrm{E^{NP}}$; the $\mathrm{NQP}$ bound remains i.o.)

**L. Chen (ECCC TR22-183).** $\mathrm{MA}$-type ($\mathrm{MA_{ACC^0}}$) lower bounds; $\mathrm{NEXP}$ size bound improved from sub-third-exponential to sub-half-exponential. *Verified: secondary (lacker.io).*

**2023–2026:** no result separating $\mathrm{NP}$ (or anything below $\mathrm{NQP}$) from poly-size $\mathrm{ACC}^0$, and no $\mathrm{NEXP}\not\subset\mathrm{TC}^0$ was found (searches of ECCC "circuit lower bounds" tag 2025–26 and web, 2026-11-01). Grewal–Kumar 2024 extends the method to $\mathrm{GCC}^0$ ($\mathrm{E^{NP}}$ vs depth-$d$ $\mathrm{GCC}^0(k)$, Thm 1.7) but not the class separated.

### $\mathrm{TC}^0$
**Theorem (Impagliazzo–Paturi–Saks, SICOMP 1997).** Parity needs depth-$d$ threshold circuits with $n^{1+c^{-d}}$ wires, $c\approx2.41$; matching-shape upper bounds exist. *Verified: secondary (lacker.io, Chen–Tell abstract).* Average-case version with $n^{1+\varepsilon_d}$ wires: Chen–Santhanam–Srinivasan (CCC 2016). *Verified: secondary.*

**Theorem (Kane–Williams, STOC 2016, arXiv:1511.07860).** Andreev's function cannot be computed on a $(\tfrac12+\varepsilon)$ fraction of inputs ($\varepsilon\gg\sqrt{\log n/n}$) by depth-2 LTF circuits with $o(\varepsilon^3 n^{3/2}/\log^3 n)$ gates or $o(\varepsilon^3 n^{5/2}/\log^{7/2}n)$ wires; an explicit function in $\mathrm{P}$ (small-biased sets) cannot be computed by a majority of depth-2 LTF circuits ($\mathrm{MAJ}\circ\mathrm{THR}\circ\mathrm{THR}$) with $o(n^{3/2}/\log^3 n)$ gates or $o(n^{5/2}/\log^{7/2}n)$ wires. *Verified: abstract.* This is the only known superlinear-gate bound at depth 3 for an explicit function, and it is restricted to a majority top gate.

**Theorem (Chen–Tal–Wang, STOC 2026, ECCC TR26-039).** For every $\varepsilon>0$ some $f\in\mathrm{E^{NP}}$ needs $\mathrm{THR}\circ\mathrm{THR}$ circuits of $n^{2.5-\varepsilon}$ gates (previously only sub-quadratic gate bounds for $\mathrm{E^{NP}}$: Tamaki 2016, Alman–Chan–Williams FOCS 2016). Via a $2^{n-n^{\Omega(\varepsilon)}}$-time acceptance-probability estimator and Williams' method. https://eccc.weizmann.ac.il/report/2026/039/ *Verified: abstract.* (Not an explicit function in $\mathrm{NP}$.)

**Nag (ECCC TR26-167, Sept 2026).** For each $c>0$, an $\mathrm{E^{NP}}$ language is $(\tfrac12+n^{-c})$-hard a.e. for $\mathrm{SYM}\circ\mathrm{THR}$ with $O(n^3/\log^{10}n)$ wires and $\mathrm{THR}\circ\mathrm{THR}$ with $O(n^3/\log^{12}n)$ wires. https://eccc.weizmann.ac.il/report/2026/167/ *Verified: abstract.* Caveat: public ECCC comment (Goldreich) questions presentation and novelty relative to Chen–Tal–Wang; treat as unrefereed.

**Conditional (Chen–Tell, STOC 2019, ECCC TR18-199).** If for every $c>1$ and large $d$, depth-$d$ $\mathrm{TC}^0$ circuits need $n^{1+c^{-d}}$ wires for an $\mathrm{NC}^1$-complete function, then $\mathrm{TC}^0\ne\mathrm{NC}^1$; known only for $c\approx2.41$. Also: a $2^{n^{o(1)}}$-time quantified derandomization for depth-$d$ $\mathrm{TC}^0$ with $n^{1+1.61^{-d}}$ wires implies $\mathrm{NEXP}\not\subset\mathrm{TC}^0$. https://eccc.weizmann.ac.il/report/2018/199/ *Verified: abstract.*

**Open.** Any superpolynomial lower bound for depth-3 $\mathrm{TC}^0$; even $\mathrm{NEXP}\not\subset\mathrm{TC}^0$ and $n^{1+\varepsilon}$ (fixed $\varepsilon$, all depths) wire bounds.

---

## 4. Branching programs

**Theorem (Nechiporuk 1966).** Deterministic BP size $\Omega(n^2/\log^2 n)$ for explicit functions (Element Distinctness, Indirect Storage Access); this is the limit of the method (Wegener 1987; optimal constant Alon–Zwick 1989). Nondeterministic BPs: $\Omega(n^{3/2}/\log n)$ (Pudlák 1987; Razborov 1991), also the method's limit (Beame–McKenzie, "A note on Nečiporuk's method for nondeterministic branching programs"). https://homes.cs.washington.edu/~beame/papers/neci.pdf *Verified: full text of the Beame–McKenzie note.*

**Volk (arXiv:2607.05944, 2026).** Read-once parity BPs (non-layered, non-oblivious): $\Omega(n^2/\log^2 n)$ for an explicit function in $\mathrm{P}\cap\oplus\mathrm{P}$, up from $\tilde\Omega(n^{1.5})$. *Verified: abstract.* Restricted model.

**Time–space tradeoffs** (Ajtai 1999; Beame–Saks–Sun–Vee 2003): $T=\Omega(n\sqrt{\log n/\log\log n})$ at space $n^{1-\varepsilon}$. *Verified: standard.*

**Open.** Any $\omega(n^2)$ bound for general BPs; any superpolynomial bound (would give $\mathrm{NP}\not\subset\mathrm{L}/\mathrm{poly}$).

---

## 5. Monotone circuits

**Theorems (classical).** Razborov 1985: $k$-Clique needs $n^{\Omega(k)}$ for $k\le\log n$; Matching needs $n^{\Omega(\log n)}$. Alon–Boppana 1987: $k$-Clique $n^{\Omega(\sqrt k)}$ for $k\le n^{2/3-o(1)}$, and $2^{\Omega((n/\log n)^{1/3})}$ for an explicit function. Andreev 1987, Harnik–Raz 2000: $2^{\Omega((n/\log n)^{1/3})}$ for a function in $\mathrm{NP}$. Tardos 1988: $2^{n^{\Omega(1)}}$ for a function in $\mathrm{P}$. *Verified: secondary (CKR22 and CGRSS25 related-work).*

**Theorem (Cavalar–Kumar–Rossman, LATIN 2020 / Algorithmica 2022, arXiv:2012.03883).** Harnik–Raz function needs monotone circuits of size $2^{\Omega(n^{1/2}/\log n)}$ (via Alweiss–Lovett–Wu–Zhang robust sunflowers); $k$-Clique needs $n^{\Omega(\delta^2 k)}$ for $k\le n^{1/3-\delta}$. *Verified: abstract.* This $2^{n^{1/2-o(1)}}$ is the strongest monotone circuit bound in terms of input length as of today (confirmed as such by CGRSS 2025).

**Theorem (Cavalar–Göös–Riazanov–Sofronova–Sokolov, ECCC TR25-102, rev. Nov 2025).** Bipartite perfect matching needs monotone circuits of size $2^{n^{1/3-o(1)}}$ ($n$ = number of vertices), improving Razborov's $n^{\Omega(\log n)}$; also $2^{n^{\Omega(1)}}$ for Odd Factor. https://eccc.weizmann.ac.il/report/2025/102/ *Verified: abstract + Thm 1.*

**Theorem (Rao, Sept 2026).** Distinguishing $n$-vertex bipartite graphs with a perfect matching from those with no matching of size $n/4$ needs monotone circuits of size $\exp(\Omega(\sqrt n))$ (general form $\exp(\Omega(q/\sqrt k))$ for $k$-vs-$q$ matchings), via a "spread matching lemma". https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf *Verified: abstract/Thm 1, Cor 2.* Preprint.

**Theorem (Pitassi–Robere, STOC 2017, ECCC TR16-188).** An explicit monotone function in $\mathrm{NP}$ ($\mathrm{SAT}_{X,H}$, Tseitin on expanders) needs size $2^{\Omega(N)}$ in monotone formulas, switching networks, real monotone span programs and comparator circuits — but **not** monotone circuits. *Verified: abstract + Thm 1.1.* Lifting-based $2^{n^{\Omega(1)}}$ monotone-circuit bounds: Garg–Göös–Kamath–Sokolov (STOC 2018) for $\mathbb{Z}_2$-SAT-type functions. *Verified: secondary.*

**Open.** $2^{\Omega(n)}$ monotone circuit lower bound for any explicit function (CGRSS 2025 state this explicitly). Note monotone bounds cannot give $\mathrm{P}\ne\mathrm{NP}$: Razborov (1985) and Tardos (1988) show functions in $\mathrm{P}$ with exponential monotone complexity.

---

## 6. Status summary

| Model | Best explicit lower bound | Year | Type |
|---|---|---|---|
| $B_2$ circuits | $3.5n-o(n)$ (Mishra–Santhanam) | 2026 | theorem (preprint) |
| $U_2$ circuits | $5n-o(n)$ (Iwama–Morizumi) | 2002 | theorem |
| De Morgan formulas | $\Omega(n^3/(\log n\log\log n))$ (Wang; Tal) | 2026/2017 | theorem (2026 part preprint) |
| Formula depth | $(3-o(1))\log n$ (Håstad) | 1998 | theorem; KRW open |
| $\mathrm{AC}^0$ depth $d$ | $2^{\Omega((n\log n)^{1/(d-1)})}$ (Li–Zhong; Håstad $2^{\Omega(n^{1/(d-1)})}$) | 2026/1986 | preprint / theorem |
| $\mathrm{AC}^0[\oplus]$, Majority | $2^{\Omega(n^{1/(2d-4)})}$ (OSS) | 2019 | theorem |
| $\mathrm{ACC}^0$ | $\mathrm{NQP}\not\subset\mathrm{ACC}^0\circ\mathrm{THR}$ (Murray–Williams); a.e. avg-case for $\mathrm{E^{NP}}$ (CLW) | 2018/2020 | theorem |
| $\mathrm{TC}^0$ depth 2 | $n^{3/2}$ gates, $n^{5/2}$ wires explicit (KW); $n^{2.5-\varepsilon}$ gates for $\mathrm{E^{NP}}$ (CTW) | 2016/2026 | theorem |
| $\mathrm{TC}^0$ depth $d\ge3$ | $n^{1+c^{-d}}$ wires (IPS) | 1997 | theorem |
| Branching programs | $\Omega(n^2/\log^2 n)$ (Nechiporuk) | 1966 | theorem |
| Monotone circuits | $2^{\Omega(n^{1/2}/\log n)}$ (CKR) | 2020 | theorem |

---

## 7. What would be needed for $\mathrm{P}\ne\mathrm{NP}$ from this direction

**Sufficient lower bounds (with quantifiers).**
1. $\exists L\in\mathrm{NP}\ \forall k\ \exists^\infty n:\ \mathrm{SIZE}_{B_2}(L_n)>n^k$, i.e. $\mathrm{NP}\not\subset\mathrm{P/poly}$. Since $\mathrm{P}\subseteq\mathrm{P/poly}$, this gives $\mathrm{P}\ne\mathrm{NP}$. By NP-completeness it suffices to prove it for SAT. (Converse fails: $\mathrm{P}\ne\mathrm{NP}$ does not imply $\mathrm{NP}\not\subset\mathrm{P/poly}$; Karp–Lipton 1980 only gives $\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\mathrm{PH}=\Sigma_2^p$.)
2. Weaker targets on the way: $\mathrm{NP}\not\subset\mathrm{NC}^1$ (superpolynomial formula size for some $L\in\mathrm{NP}$), $\mathrm{NP}\not\subset\mathrm{TC}^0$, $\mathrm{NP}\not\subset\mathrm{ACC}^0$ — none implies $\mathrm{P}\ne\mathrm{NP}$, but each is open and strictly beyond all known techniques. The current frontier for $\mathrm{NP}$ itself is linear ($3.5n$) for circuits and $\tilde\Theta(n^3)$ for formulas.
3. Hardness magnification (Oliveira–Santhanam FOCS 2018, ECCC TR18-139; McKay–Murray–Williams STOC 2019; Chen–Jin–Williams STOC 2020): e.g. if $\mathrm{MCSP}[2^{\sqrt n}]$ cannot be solved on average with zero error by formulas of linear size, then $\mathrm{NP}$ has no polynomial-size formulas; if a certain $\mathrm{MKtP}$ gap problem needs circuits of size $N^{1+\delta}$ then $\mathrm{EXP}\not\subset\mathrm{SIZE(poly)}$. *Verified: TR18-139 abstract.* These convert "slightly superlinear" bounds for specific meta-complexity problems into superpolynomial ones.

**Barriers.**
- *Relativization* (Baker–Gill–Solovay 1975): diagonalization-style arguments relativize, and $\mathrm{P}$ vs $\mathrm{NP}$ has contradictory relativizations; the near-maximum $\mathrm{S_2E}$ bounds above explicitly relativize and so cannot reach $\mathrm{NP}$. *Verified: standard; CHR abstract notes relativization.*
- *Natural proofs* (Razborov–Rudich 1997): any lower-bound technique that is constructive and large (as all combinatorial bounds in §§2–3 and §5 are) cannot prove superpolynomial bounds against $\mathrm{P/poly}$, $\mathrm{TC}^0$ (or any class containing pseudorandom functions, assuming e.g. factoring is hard; Naor–Reingold PRFs lie in $\mathrm{TC}^0$). The algorithmic method (§3, $\mathrm{ACC}^0$) avoids this barrier, and natural proofs do not obviously apply to $\mathrm{ACC}^0$ itself. *Verified: standard.*
- *Algebrization* (Aaronson–Wigderson 2009): techniques that relativize with respect to low-degree extensions of oracles (arithmetization/interactive-proof methods) cannot separate $\mathrm{P}$ from $\mathrm{NP}$; this limits what the PCP/IP ingredients in the $\mathrm{E^{prMA}}$ and $\mathrm{MA}$ bounds can yield. *Verified: standard.*
- *Locality* (Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam, ITCS 2020, DOI 10.4230/LIPIcs.ITCS.2020.70): the meta-problems in magnification theorems have very efficient circuits once small-fan-in oracle gates are allowed, while known weak-model lower-bound techniques extend to such oracle circuits; hence those techniques cannot prove the magnification hypotheses. *Verified: abstract.*
- *Gate elimination ceiling* (Golovnev–Hirsch–Knop–Kulikov 2016): variable-substitution gate elimination cannot exceed $5n$; whether parameter substitution (Mishra–Santhanam) has an analogous ceiling is stated as unknown in TR26-260. *Verified: via TR26-260 §1.5.*
- *Method limits in restricted models*: Nechiporuk's method is capped at $\Theta(n^2/\log^2 n)$ (BPs) and $n^2/\log n$ (formulas); shrinkage-based formula bounds are capped at $n^3$ by the shrinkage exponent $\Gamma=2$ being tight; the approximation method for monotone circuits has no known cap but has not reached $2^{\Omega(n)}$.
