# Task 3: residues of the sibling sum  sum_j Z(G_j(a))  on small satisfiable 3-CNFs (network of Sec. 6, value (24) by brute force).
# Under H_arith, out = Z on all integer tables, so these are the algorithm's outputs.  python3 -I task3.py
import itertools
def network(clauses, clusters):
    """clusters: list of lists of clause indices.  Returns per-cluster occurrence lists, in-cluster tests, cross tests."""
    occ = [(ci, lit) for ci, cl in enumerate(clauses) for lit in cl]
    cl_of = {ci: a for a, C in enumerate(clusters) for ci in C}
    byvar = {}
    for o in occ: byvar.setdefault(abs(o[1]), []).append(o)
    tests = [(os[i], os[i + 1]) for os in byvar.values() for i in range(len(os) - 1)]
    occs = [[o for o in occ if cl_of[o[0]] == a] for a in range(len(clusters))]
    return occs, tests, cl_of
def supports(clauses, clusters):
    occs, tests, cl_of = network(clauses, clusters)
    S = []
    for a, oa in enumerate(occs):
        sup = []
        for bits in itertools.product((0, 1), repeat=len(oa)):
            z = dict(zip(oa, bits))
            ok = all(any((z[(ci, l)] == 1) == (l > 0) for l in clauses[ci]) for ci in clusters[a])
            ok = ok and all(z[o] == z[o2] for o, o2 in tests if cl_of[o[0]] == a and cl_of[o2[0]] == a)
            if ok: sup.append(z)
        S.append(sup)
    cross = [(o, o2) for o, o2 in tests if cl_of[o[0]] != cl_of[o2[0]]]
    return S, cross, cl_of
def value(tables, cross, cl_of):
    """(24) with integer tables given as lists of (setting, weight)."""
    Z = 0
    for combo in itertools.product(*tables):
        w = 1
        for z, c in combo: w *= c
        if w and all(combo[cl_of[o[0]]][0][o] == combo[cl_of[o2[0]]][0][o2] for o, o2 in cross): Z += w
    return Z
def analyse(name, clauses, clusters, mods):
    S, cross, cl_of = supports(clauses, clusters)
    g = len(clusters); W = [[(z, 1) for z in s] for s in S]
    Z = value(W, cross, cl_of)
    # satisfying assignments as consistent tuples of settings
    sats = [c for c in itertools.product(*S) if all(c[cl_of[o[0]]][o] == c[cl_of[o2[0]]][o2] for o, o2 in cross)]
    assert len(sats) == Z
    sums = set(); sibsets = set(); mn = None
    for a in sats:
        sib = []
        for j in range(g):
            T = [[(a[i], 1)] for i in range(j)] + [[(z, 1) for z in S[j] if z != a[j]]] + [W[i] for i in range(j + 1, g)]
            sib.append(value(T, cross, cl_of))
        sums.add(sum(sib)); sibsets.add(tuple(sib))
    print(f"{name}: clauses={clauses} clusters={clusters}\n   Z=#SAT={Z}; sibling sum over all {len(sats)} satisfying a: {sorted(sums)} (= Z-1: {sums == {Z - 1}});"
          f" sibling vectors (first 4): {sorted(sibsets)[:4]}")
    print("   moduli M with sibling sum == -1 (mod M):", [M for M in mods if (Z - 1 + 1) % M == 0])
    return Z
mods = list(range(2, 17))
analyse("I1 NAE", [(1, 2, 3), (-1, -2, -3)], [[0], [1]], mods)
analyse("I2 #SAT=210", [(1, 2, 3), (-1, -2, -3), (4, 5, 6), (4, 5, -6), (4, -5, 6), (7, 8, 9)], [[0, 2], [1, 3], [4, 5]], mods)
analyse("I3 #SAT=11", [(1, 2, 3), (-1, -2, -3), (1, 2, 4)], [[0], [1], [2]], mods)
analyse("I4 #SAT=13", [(1, 2, 3), (1, 2, 4)], [[0], [1]], mods)
# exhaustive: all 3-CNFs with <=3 clauses of exactly 3 distinct variables out of 4: which residues of #SAT mod M occur among satisfiable ones
lits = [l for v in range(1, 5) for l in (v, -v)]
cls = [c for c in itertools.combinations(lits, 3) if len({abs(l) for l in c}) == 3]
seen = {}
for k in (1, 2, 3):
    for F in itertools.combinations(cls, k):
        used = sorted({abs(l) for c in F for l in c}); n = len(used)
        cnt = sum(1 for bits in itertools.product((0, 1), repeat=n)
                  if all(any((dict(zip(used, bits))[abs(l)] == 1) == (l > 0) for l in c) for c in F))
        if cnt: seen.setdefault(cnt, F)
print("exhaustive (<=3 clauses, 4 variables): values of #SAT that occur for satisfiable formulas:", sorted(seen))
for M in mods:
    hit = sorted(c for c in seen if c % M == 0)
    print(f"   M={M:2d}: satisfiable instance with #SAT == 0 mod M (sibling sum == -1): {('#SAT=%d %s' % (hit[0], seen[hit[0]])) if hit else 'none in this range'}")
analyse("I5 #SAT=12", [(1, 2, 3), (1, -2, 4)], [[0], [1]], mods)
analyse("I6 #SAT=144", [(1, 2, 3), (1, -2, 4), (5, 6, 7), (5, -6, 8)], [[0, 2], [1, 3]], mods)
