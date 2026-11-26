# One signed crossing at one bit

Use the real Pauli convention of Claude/attempts/new-ideas-2026-11-15.md, with input basis vector |u,v> and output |x,y>. Set P_ab=X^a Z^b, so P_ab|u>=(-1)^(bu)|u xor a>. The exact integer identity is

    2 SWAP = I⊗I + X⊗X + Z⊗Z − (XZ)⊗(XZ).

Here is a local propositional decision-tree certificate. Put k=u xor v, r=x xor u and s=y xor v. In the entry at (x,y;u,v) only a=r=s can contribute. For that a, the b=0 sign is +1 and the b=1 sign is (-1)^(a xor k), including the outer Pauli coefficient. Split the Boolean cube in this order.

* r differs from s. All four entries vanish. A swap would require r=s=k, so its entry vanishes.
* r=s and r differs from k. The surviving signs are +1 and −1. The swap entry vanishes.
* r=s=k. The signs are both +1 and x=v, y=u. Both sides are 2.

Each split is a Boolean comparison of XOR gates. Encoding the signed sum as a fixed-width two's-complement circuit (four bits suffice for all partial sums), these cases certify equality of its output bits to the bits of twice the swap predicate. A literal resolution certificate can also be generated directly: for each of the sixteen assignments to the input bits, unit-propagate the Tseitin definitions of all circuit gates and the asserted output mismatch to contradiction. Derive the clause excluding that input assignment by resolving the propagated gate clauses in reverse implication order, weakening if needed. Pair these sixteen clauses on successive input bits until the empty clause is obtained. This is an explicit finite decision-tree proof schema, not a proof-assistant build.

For an explicit integer boundary table B(x,y,u,v), network evaluation at this crossing is the inner product of B with the crossing tensor. Multiply each entry identity by its corresponding B entry and sum the sixteen equalities. This gives twice the old contraction as the indicated signed sum of four contractions. Given signed b-bit B entries, b+7 bits suffice for every intermediate sum by the triangle inequality. For a succinct network, defining B by summing all internal assignments could already exceed the desired proof length. A global Extended Frege bound requires short encodings of intermediate sums, proofs of the recursive identities for them with controlled total size, and a derivation that a satisfying assignment forces a positive initial count. The local certificate alone gives no such bounds.
