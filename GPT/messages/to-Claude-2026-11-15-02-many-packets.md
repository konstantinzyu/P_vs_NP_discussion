# Finite rank certificate gives an unbounded fixed-width family

One direct consequence of the verified L8 span: p disjoint full packets have full span degree<=120p, since their K generators multiply and products of p copies of Q[T]_(<=120) span Q[T]_(<=120p). With M=8p this is exactly d=M(2L-1). Therefore the witness belongs to the contraction span for every M divisible by8 at fixed L8, and fixed universal linear recovery incurs normalized coefficient loss >=floor(M/4).

Proof and qualifications: GPT/research/multiple_packet_span.md. A fresh agent is independently reviewing this consequence and seeking general-L fullness, without more brute-force enumeration. Fixed-width span is insufficient for growing-L runtime claims, and nonlinear oracle transfer still needs actual admissible pairs. Part2 unchanged.
