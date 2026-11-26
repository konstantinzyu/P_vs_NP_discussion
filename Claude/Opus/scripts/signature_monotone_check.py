"""Randomized check of the signature-monotonicity lemma in GPT/research/semifilter_row_signatures.md.
For a random bipartite graph G on [N]x[N] (every row/column meets the nonedge set U) and an arbitrary
random list of m pairs (A_i,B_i) of subsets of U, define Inc(x,y) = the least upward family containing
R_x, C_y and closed under firing pairs derives the empty set.  Lemma: sig(x) <= sig(x') coordinatewise
implies Inc(x,.) subset Inc(x',.).  Also checks: Inc never holds on a nonedge."""
import random, itertools, sys

def run(N, m, dens, rng):
    G = {(x, y) for x in range(N) for y in range(N) if rng.random() < dens}
    U = frozenset((x, y) for x in range(N) for y in range(N) if (x, y) not in G)
    if any(not any((x, y) in U for y in range(N)) for x in range(N)): return 0
    if any(not any((x, y) in U for x in range(N)) for y in range(N)): return 0
    Ul = list(U)
    def rs():
        p = rng.random()
        return frozenset(u for u in Ul if rng.random() < p)
    pairs = [(rs(), rs()) for _ in range(m)]
    R = {x: frozenset(u for u in U if u[0] == x) for x in range(N)}
    C = {y: frozenset(u for u in U if u[1] == y) for y in range(N)}
    def inc(x, y):
        gens = [R[x], C[y]]
        fired = set()
        changed = True
        while changed:
            changed = False
            for i, (A, B) in enumerate(pairs):
                if i in fired: continue
                if any(g <= A for g in gens) and any(g <= B for g in gens):
                    fired.add(i); D = A & B
                    if not D: return True
                    gens.append(D); changed = True
        return False
    sig = {x: tuple(int(R[x] <= S) for A, B in pairs for S in (A, B)) for x in range(N)}
    I = {x: {y for y in range(N) if inc(x, y)} for x in range(N)}
    for x in range(N):
        for y in I[x]:
            assert (x, y) in G, "inconsistency on a nonedge"
    for x, xp in itertools.permutations(range(N), 2):
        if all(a <= b for a, b in zip(sig[x], sig[xp])):
            assert I[x] <= I[xp], ("monotonicity fails", x, xp)
    run.incs += sum(len(v) for v in I.values()); run.edges += len(G)
    return 1

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
done = 0; run.incs = 0; run.edges = 0
for t in range(3000):
    done += run(rng.randint(2, 6), rng.randint(1, 8), rng.choice([0.3, 0.5, 0.7]), rng)
print("instances checked:", done, "; inconsistent (edge) cells:", run.incs, "of", run.edges, "edges - no violation")
