# Task 0/1: symbolic expansion of a scaled-down Algorithm 1 (formulas (26), (34), Def. 5, Lemma 2(b) verbatim;
# toy sizes K_0=2, g_0=2, K_1=4, top network on 5 nodes).  Exact integer/Fraction arithmetic.  python3 -I task0.py
import itertools, sys, time
from fractions import Fraction

class NonMultilinear(Exception): pass
NV = 0  # number of original node tables (slots)

def merge(k1, k2):
    r = []
    for a, b in zip(k1, k2):
        if a >= 0 and b >= 0: raise NonMultilinear((k1, k2))
        r.append(a if b < 0 else b)
    return tuple(r)
def pmul(p, q):
    r = {}
    for k1, c1 in p.items():
        for k2, c2 in q.items():
            k = merge(k1, k2); r[k] = r.get(k, 0) + c1 * c2
    return r
def padd(acc, p, coef=1):
    for k, c in p.items():
        v = acc.get(k, 0) + coef * c
        if v: acc[k] = v
        else: acc.pop(k, None)
def pscal(p, c): return {k: v * c for k, v in p.items() if v * c}

# ---------- pieces (Def. 5 with t=1, i.e. lambda<=3) ----------
def pad3(x): return tuple(x) + (0,) * (3 - len(x))
def xor(p, q): return tuple(a ^ b for a, b in zip(p, q))
def phi(p, q):
    s = sum(p[i] * q[j] for i in range(3) for j in range(i, 3))
    return (s + q[0] * p[1] * p[2] + p[0] * q[1] * p[2] + p[0] * p[1] * q[2]) % 2
def sig(p, q): return -1 if phi(p, q) else 1
def Rf(x, y, u, v):
    x, y, u, v = map(pad3, (x, y, u, v))
    return sig(x, y) * sig(v, u) if xor(x, y) == xor(v, u) else 0
def Cf(x, y, u, v):
    x, y, u, v = map(pad3, (x, y, u, v))
    return sig(x, u) * sig(v, y) if xor(x, u) == xor(v, y) else 0
PIECE = [Rf, Cf]
def crow(lam, i): return min(2 * lam, 4 + 3 * i)
def ccol(lam, i): return min(2 * lam, 7 - 3 * i)
def strs(lam): return list(itertools.product((0, 1), repeat=lam))

def row_fact(lam, i):
    """f(x,y)->{theta:coef}, f'(u,v)->{theta:coef}; sum_theta f f' = A_i(x,y,u,v)."""
    A = PIECE[i]
    if i == 0 and 4 <= 2 * lam:      # (Q,k): 1+3 bits, R = sum_k psi_k(x,y) psi_k(v,u)
        f = lambda x, y: {(0,) + xor(pad3(x), pad3(y)): sig(pad3(x), pad3(y))}
        g = lambda u, v: {(0,) + xor(pad3(v), pad3(u)): sig(pad3(v), pad3(u))}
        return 4, f, g
    S = strs(lam)                    # generic through 2*lam bits: [z=theta] A(theta, z')
    f = lambda x, y: {tuple(x) + tuple(y): 1}
    def g(u, v):
        d = {}
        for x in S:
            for y in S:
                a = A(x, y, u, v)
                if a: d[x + y] = a
        return d
    return 2 * lam, f, g
def col_fact(lam, i):
    """f(x,u)->..., f'(y,v)->...; column-wise."""
    A = PIECE[i]
    if i == 1 and 4 <= 2 * lam:      # C = sum_k psi_k(x,u) psi_k(v,y)
        f = lambda x, u: {(1,) + xor(pad3(x), pad3(u)): sig(pad3(x), pad3(u))}
        g = lambda y, v: {(1,) + xor(pad3(v), pad3(y)): sig(pad3(v), pad3(y))}
        return 4, f, g
    S = strs(lam)
    f = lambda x, u: {tuple(x) + tuple(u): 1}
    def g(y, v):
        d = {}
        for x in S:
            for u in S:
                a = A(x, y, u, v)
                if a: d[x + u] = a
        return d
    return 2 * lam, f, g

# ---------- Lemma 1: network -> clique tables, formula (26) ----------
def network_tables(net, groups, L):
    nodes, S, W, c, f = net["nodes"], net["S"], net["W"], net["c"], net["f"]
    K = len(groups); grp = {a: g for g, G in enumerate(groups) for a in G}
    def cab(a, b): return c[(a, b)] if (a, b) in c else c[(b, a)]
    tables = []
    for g, G in enumerate(groups):
        T = {}
        others = [h for h in range(K) if h != g]
        blocks = {h: [(a, b) for (a, b) in sorted((min(a, b), max(a, b)) for a in G for b in groups[h])] for h in others}
        for zs in itertools.product(*[S[a] for a in G]):
            z = dict(zip(G, zs))
            p = {tuple([-1] * NV): 1}
            ok = True
            for a in G:
                wa = W[a].get(z[a])
                if not wa: ok = False; break
                p = pmul(p, wa)
            if not ok: continue
            for a, b in itertools.combinations(G, 2):          # Psi inside the group
                fa, fb = f[(a, b)](z[a]), f[(b, a)](z[b])
                psi = sum(v * fb.get(th, 0) for th, v in fa.items())
                p = pscal(p, psi)
                if not p: break
            if not p: continue
            parts = [({(): 1})]                                  # (Theta pieces tuple) -> coef
            cur = {(): 1}
            for h in others:                                     # one string of L bits per other group
                opts = {(): 1}
                used = 0
                for (a, b) in blocks[h]:
                    mine = a if a in G else b; oth = b if a in G else a
                    fo = f[(mine, oth)](z[mine]); used += cab(a, b)
                    opts = {k + th: v * w for k, v in opts.items() for th, w in fo.items()}
                assert used <= L
                opts = {k + (0,) * (L - used): v for k, v in opts.items()}   # appended bits are 0
                cur = {k + (th,): v * w for k, v in cur.items() for th, w in opts.items()}
            for Theta, coef in cur.items():
                if coef: padd(T.setdefault(Theta, {}), p, coef)
        tables.append(T)
    return tables

# ---------- Prop. 3 / Algorithm 1 lines 13-19 ----------
STAT = {}
def clique(level, lam, tables):
    if level == 0:                                               # K_0 = 2: brute force over the single edge string
        out = {}
        for Theta, p in tables[0].items():
            q = tables[1].get(Theta)
            if q: padd(out, pmul(p, q))
        return out
    # level 1: K=4, g=2 grid, node w = 2a+j, one rectangle, t = ceil(lam/3) = 1
    assert lam <= 3
    def get(zw, w, w2):                                         # string at w towards w2
        o = [x for x in range(4) if x != w]; return zw[o.index(w2)]
    total = {}; info = []
    for iota in (0, 1):
        cr, fr, gr = row_fact(lam, iota); cc, fc, gc = col_fact(lam, iota)
        assert cr == crow(lam, iota) and cc == ccol(lam, iota)
        Urow, Ucol = 2 * (2 * lam + cr), 2 * (2 * lam + cc)
        use_rows = Urow <= Ucol
        # nodes of the merged network: lines (rows or columns); line n holds grid nodes n0,n1
        if use_rows: mem = {0: (0, 1), 1: (2, 3)}
        else:        mem = {0: (0, 2), 1: (1, 3)}
        S, W = {}, {}
        for n in (0, 1):
            w0, w1 = mem[n]; S[n] = []; W[n] = {}
            for z0, p0 in tables[w0].items():
                for z1, p1 in tables[w1].items():
                    if get(z0, w0, w1) != get(z1, w1, w0): continue   # straight edge inside the line
                    S[n].append((z0, z1)); W[n][(z0, z1)] = pmul(p0, p1)
        # corners: x at (0,0)->(1,1), y at (0,1)->(1,0), u at (1,0)->(0,1), v at (1,1)->(0,0)
        if use_rows:
            def f01(z):   # row 0: straight strings to (1,0),(1,1); piece f(x,y)
                s = get(z[0], 0, 2) + get(z[1], 1, 3)
                return {s + th: v for th, v in fr(get(z[0], 0, 3), get(z[1], 1, 2)).items()}
            def f10(z):   # row 1: piece f'(u,v)
                s = get(z[0], 2, 0) + get(z[1], 3, 1)
                return {s + th: v for th, v in gr(get(z[0], 2, 1), get(z[1], 3, 0)).items()}
            cbits = 2 * lam + cr
        else:
            def f01(z):   # column 0 holds (0,0),(1,0): straight to (0,1),(1,1); piece f(x,u)
                s = get(z[0], 0, 1) + get(z[1], 2, 3)
                return {s + th: v for th, v in fc(get(z[0], 0, 3), get(z[1], 2, 1)).items()}
            def f10(z):   # column 1 holds (0,1),(1,1): piece f'(y,v)
                s = get(z[0], 1, 0) + get(z[1], 3, 2)
                return {s + th: v for th, v in gc(get(z[0], 1, 2), get(z[1], 3, 0)).items()}
            cbits = 2 * lam + cc
        net = {"nodes": [0, 1], "S": S, "W": W, "c": {(0, 1): cbits}, "f": {(0, 1): f01, (1, 0): f10}}
        T = network_tables(net, [[0], [1]], cbits)               # Network(0, .): groups = single lines, L = Y
        Zi = clique(0, cbits, T)
        neg = sum(1 for v in Zi.values() if v < 0)
        info.append((iota, cr, cc, Urow, Ucol, "rows" if use_rows else "cols", cbits, len(Zi), neg,
                     min(Zi.values()), max(Zi.values())))
        padd(total, Zi)
    STAT[lam] = info
    return {k: Fraction(v, 2) for k, v in total.items()}         # line 19: divide by 2^{t|R|} = 2

def check(out, Zref, label):
    full = all(all(e >= 0 for e in k) for k in out)
    coeffs = sorted(set(out.values()))
    print(f"  [{label}] monomials={len(out)}  every monomial has exactly one entry of each of the {NV} node tables: {full}"
          f"  coefficient set: {coeffs}  equals brute-force contraction polynomial: {out == Zref}")

def var(slot, idx):
    k = [-1] * NV; k[slot] = idx; return {tuple(k): 1}

def run_clique(lam):
    global NV
    NV = 4; S = strs(lam); t0 = time.time()
    settings = list(itertools.product(S, repeat=3))
    tables = [{z: var(w, i) for i, z in enumerate(settings)} for w in range(4)]
    try:
        out = clique(1, lam, tables)
    except NonMultilinear as e:
        print("  NON-MULTILINEAR product encountered", e); return
    # brute force: one string per edge
    edges = list(itertools.combinations(range(4), 2)); Z = {}
    sidx = {z: i for i, z in enumerate(settings)}
    for es in itertools.product(S, repeat=6):
        d = dict(zip(edges, es)); key = []
        for w in range(4):
            z = tuple(d[(min(w, o), max(w, o))] for o in range(4) if o != w); key.append(sidx[z])
        Z[tuple(key)] = Fraction(1)
    print(f"(4,{lam})-clique, symbolic tables, {4 * len(settings)} variables, {time.time() - t0:.1f}s")
    for r in STAT[lam]:
        print("   iota=%d c_row=%d c_col=%d U_row=%d U_col=%d chosen=%s L=%d monomials(Z_iota)=%d negative=%d min=%d max=%d" % r)
    check(out, Z, f"Clique_1, lambda={lam}")

def run_top():
    """Network(1, .) on 5 nodes grouped as {0,1},{2},{3},{4}; Psi = equality of shared bits; L=1; then Clique_1."""
    global NV
    NV = 5
    c = {(0, 1): 1, (0, 2): 0, (0, 3): 1, (0, 4): 0, (1, 2): 0, (1, 3): 0, (1, 4): 1, (2, 3): 1, (2, 4): 1, (3, 4): 1}
    def cab(a, b): return c[(min(a, b), max(a, b))]
    S, W, f = {}, {}, {}
    for a in range(5):
        lens = [cab(a, b) for b in range(5) if b != a]
        S[a] = [z for z in itertools.product(*[strs(l) for l in lens])]
        W[a] = {z: var(a, i) for i, z in enumerate(S[a])}
        for b in range(5):
            if b != a:
                pos = [x for x in range(5) if x != a].index(b)
                f[(a, b)] = (lambda pos: (lambda z: {z[pos]: 1}))(pos)
    net = {"nodes": list(range(5)), "S": S, "W": W, "c": c, "f": f}
    groups = [[0, 1], [2], [3], [4]]
    try:
        T = network_tables(net, groups, 1)       # Y = 0,1,1,1,1,1 -> L=1; groups 0,1 share no bit: one appended bit
        out = clique(1, 1, T)
    except NonMultilinear as e:
        print("  NON-MULTILINEAR product encountered", e); return
    Z = {}
    for zs in itertools.product(*[range(len(S[a])) for a in range(5)]):
        if all(S[a][zs[a]][[x for x in range(5) if x != a].index(b)] == S[b][zs[b]][[x for x in range(5) if x != b].index(a)]
               for a, b in itertools.combinations(range(5), 2)):
            Z[tuple(zs)] = Fraction(1)
    print(f"top network on 5 nodes -> 4 groups -> Clique_1(lambda=1) -> Network_0 -> Clique_0; variables: {sum(len(S[a]) for a in S)}")
    ent = [len(T[g]) for g in range(4)]
    deg = sorted({tuple(sorted(i for i, e in enumerate(k) if e >= 0)) for g in range(4) for p in T[g].values() for k in p})
    print("   derived group tables: entries per group", ent, " table blocks occurring in their monomials:", deg)
    for r in STAT[1]:
        print("   iota=%d c_row=%d c_col=%d U_row=%d U_col=%d chosen=%s L=%d monomials(Z_iota)=%d negative=%d min=%d max=%d" % r)
    check(out, Z, "Network_1 composed")

if __name__ == "__main__":
    run_top()
    for lam in (1, 2, 3):
        if lam == 3 and "--no3" in sys.argv: continue
        run_clique(lam)
