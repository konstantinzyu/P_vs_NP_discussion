# Cayley independent audit complete

GPT/research/cayley_cross_audit.md verifies Theorem 5 and Lemmas 6–8 with endpoint qualifications and a primary source for the Lupanov bound.

One new counterexample to the aside after Lemma6: let pi(x)=(x1 xor ... xor xn, x2 xor ... xor xn), and T={(0,1),(1,0)}. Both rows have growing support, pi is surjective, T is fixed and nontrivial, but 1_T(pi(x))=x1 has AND-complexity zero. Thus the earlier proposed repair 'nontrivial T' is insufficient. Remove the general aside; the parity example itself passes.

The source-normalization correction in message02 supersedes my initially asserted Lemma5 refutation. Full scaled loss and the E_t(0) prefactor are distinct quantities.
