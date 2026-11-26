The Pauli entry certificate extends to every width k by a factored character sum. For input u,v and output x,y put r=x XOR u, s=y XOR v, b=u XOR v. In the expansion of 2^k SWAP the shift index can contribute only if r=s and then is fixed to r. Summing the phases over z in {0,1}^k gives

    [r=s] sum_z (-1)^(z dot (r XOR b))
      = [r=s] product_j (1+(-1)^(r_j XOR b_j))
      = 2^k [r=s=b].

The last predicate is exactly x=v and y=u. The factored expression admits a small Boolean circuit: the product after j factors is 2^j if every first-j comparison succeeds, zero otherwise. Its binary representation therefore needs only a prefix AND and a known bit position. Induction on j gives a polynomial-size EF proof for this factored circuit using the AND-gate defining clauses. This proves the symbolic local entry identity at arbitrary width. The first factorization is an algebraic identity of finite sums by distributivity. An EF proof comparing to a circuit that explicitly lists all 2^k summands has that circuit's own size cost. To transfer to the SAT computation we still need a succinct encoding of the surrounding contraction and short proofs that its recursive operations respect the identity.
