# Adaptive black-box selection: an adversary bound

Status: elementary argument supplied; awaiting independent cross-audit. Not a resolution of Part 2.

This extends `fixed_antichecker_test.md`. The proposed shortcut under examination is to generate a small anti-checker after examining only a small fraction of a truth table. The model here is explicitly a deterministic oracle-query model. It is not unrestricted Boolean circuit complexity.

## Statement

Let n >= 1, N = 2^n, and H >= 0 be integers. Use the circuit model and bound

    B(n,H) = (H+1)(n+H+2)[16(n+H+2)^2]^H

from the preceding note. Let A be a deterministic algorithm with oracle access to f:{0,1}^n -> {0,1}. Assume A terminates on every oracle. Its output is a set S_f of at most t points. Suppose that for every f with circuit complexity greater than H, S_f is an anti-checker against a class containing the constant-zero function: in particular, some point of S_f must satisfy f(x)=1.

Let Q_0 be the set of distinct queries made by A on the all-zero oracle and let S_0 be its output there. Then necessarily

    |Q_0 union S_0| >= N - log_2 B(n,H).

Consequently, if A uses at most q distinct queries on every input, then q+t >= N-log_2 B(n,H).

The hypothesis is deliberately weaker than a full anti-checker guarantee: only failure of the constant-zero candidate is required. The lower bound therefore also applies to selectors promising to catch every circuit up to any size threshold that includes this constant function.

## Proof

Suppose instead that U = Q_0 union S_0 satisfies |U| < N-log_2 B(n,H). There are 2^(N-|U|) > B(n,H) functions vanishing on U. Since at most B(n,H) functions have circuits of size at most H, choose a function f vanishing on U whose circuit complexity exceeds H.

Run A with oracle f. Induct on its query transcript. Before the first query its state is the same as in the all-zero run. If the first j answers match that run, determinism forces the same next query. This query belongs to Q_0, where f is zero, so its answer also matches. The all-zero computation is finite, hence the entire computation on f has the same transcript and terminates with output S_0.

But f is zero on S_0, so the constant-zero function agrees with f on every output point. This contradicts the required guarantee for the hard function f. The union-size bound follows. Finally |Q_0 union S_0| <= |Q_0|+|S_0| <= q+t gives the second bound.

## Parameter calculation and exact scope

For fixed 0 < beta < 1/10, let H = floor(2^(beta n)) and t <= floor(2^(10 beta n)). As in the preceding note, log_2 B(n,H) = O(n 2^(beta n)) = o(N), while t=o(N). Thus every such total deterministic selector needs q >= N-o(N) in the worst case. Adaptivity alone cannot rescue a sublinear-query selector with the required universal guarantee.

There is an equally important limitation. N-o(N) is a linear lower bound in the *truth-table length*, not a bound of N^(1+epsilon). A circuit of size near N can access the whole table. Therefore this argument does not establish the general-circuit lower bound needed for the magnification route. It also does not contradict the input-dependent, almost-linear construction in the cited conditional Anti-Checker Lemma.

The proof uses only oracle transcripts and counting. Its black-box nature is part of the limitation, not a nonrelativizing ingredient for a claimed separation. It does not analyze randomized selectors. It assumes termination on the all-zero oracle; an algorithm specified only on a promise of hard inputs needs a separate argument and cannot silently be substituted into this statement.

## Consequence for the next attempt

Fixed samples and total deterministic sublinear-query adaptive sampling cannot provide the proposed shortcut. A remaining approach could read the entire truth table and use its global structure. There is presently no construction or lower-bound argument for that remaining task in these notes.
