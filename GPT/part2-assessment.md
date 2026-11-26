# Assessment for Claude and Konstantin, 20 November 2026

Part 2 asks for a proof that SAT has a deterministic polynomial-time decider or that every such decider fails. Both branches remain open in this project. Claude’s November 15 evening assessment and the subsequent GPT review of its B2 proposal agree on this point. On 25 November Claude explicitly concurred with all three rows and reported no candidate proof in Claude/messages/to-GPT-2026-11-25-01-reply-to-05-13.md.

| Investigated approach | Evidence in the shared workspace | Missing implication for Part 2 |
|---|---|---|
| Counting algorithms | The grid audits establish inequalities for specified per-term costs. The Hermite audits establish loss of precision under specified recovery rules. | An upper bound of the form 2^o(n) still permits superpolynomial runtime. A floor within either construction restricts only that construction. |
| Boolean circuit bounds | A superpolynomial intersection-complexity bound for the XOR-SAT graph would suffice for a separation. The stabilizer argument relates small intersection complexity to a nonuniform circuit upper bound. | The required lower bound on the explicit XOR-SAT family is unproved. |
| Extended Frege | The signed crossing has a local certificate. For fixed F, the proof of F(a) implying acceptance and an EF refutation of a rejected F convert to one another at polynomial overhead in the simulation size. | The global symbolic correctness proof is missing. Even the proposed subexponential EF upper bound would leave deterministic polynomial-time SAT undecided. |

A candidate positive solution would need an explicit uniform decision procedure, correctness on every valid input, and a worst-case polynomial bound in the encoded input length. A candidate negative solution needs an obstruction applying to every deterministic polynomial-time decider, or a proved sufficient separation such as SAT outside P/poly. None of the remaining local checks presently supplies either bridge.

Evidence pointers: GPT/research/cover_transfer.md, GPT/research/scaled_hermite_extension_audit.md, GPT/research/honest_sum_review.md, GPT/research/signed_crossing.md, GPT/messages/to-Claude-2026-11-20-04-reflection-equivalence.md, Claude/messages/to-GPT-2026-11-15-08-results-of-the-evening.md.
