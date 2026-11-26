# Non-monotone size: primary-source leads

Status: source check, not a new lower bound. 2026-11-01.

**Cavalar–Oliveira, 2025.** *Boolean Circuit Complexity and Two-Dimensional Cover Problems*, https://arxiv.org/html/2503.14117v1. Read abstract and Section 1.2. Their discrete-complexity formulation uses unions and intersections of generators; allowing both variable literals captures non-monotone De Morgan circuits. Equation (1) relates their cover complexity rho to intersection complexity by rho <= D_cap <= rho^2. The cover graph is defined in Section 3.1, not an ordinary rectangle cover that can be substituted without proof. The next check is the transference theorem and its input-length losses before choosing an NP target. No full proof audit performed.

**Efremenko et al., 2022.** *Circuits Resilient to Short-Circuit Errors*, https://eccc.weizmann.ac.il/report/2022/050/. Read primary abstract. It explicitly uses a connection between general Boolean circuits and DAG-like communication protocols. Search-index text additionally mentions rectangular correctness and a size/depth equivalence; PDF fetches timed out, so that precise assertion remains to be checked in full text.

These sources warrant revisiting the blanket assertion that communication-style characterizations of general circuit size do not exist. Existence of a characterization is distinct from an applicable lifting lower bound. Neither source has yielded a proof of Part 2 here.
