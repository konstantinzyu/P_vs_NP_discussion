# B2 experiment: one level of the signed crossing replacement on a 2x2 grid (K=4 nodes, one rectangle).
# Run: python3 -I exp_b2.py
import itertools, random
import numpy as np
from fractions import Fraction

random.seed(1); rng = np.random.default_rng(1)

# ---------- Part A: eight-square identity on blocks of 3 bits (paper eq. (12), (27), (30), (31)) ----------
B3 = list(itertools.product((0, 1), repeat=3))
def xor(p, q): return tuple(a ^ b for a, b in zip(p, q))
def phi(p, q):
    s = sum(p[i] * q[j] for i in range(3) for j in range(i, 3))
    return (s + q[0] * p[1] * p[2] + p[0] * q[1] * p[2] + p[0] * p[1] * q[2]) % 2
def sig(p, q): return -1 if phi(p, q) else 1
idx = {p: i for i, p in enumerate(B3)}
R = np.zeros((8,) * 4, dtype=np.int64); C = np.zeros((8,) * 4, dtype=np.int64); SW = np.zeros((8,) * 4, dtype=np.int64)
for x, y, u, v in itertools.product(B3, repeat=4):
    i = (idx[x], idx[y], idx[u], idx[v])
    if xor(x, y) == xor(v, u):
        R[i] = sig(x, y) * sig(v, u); C[i] = sig(x, u) * sig(v, y)
    SW[i] = int(x == v and y == u)
print("A1 eight-square R+C == 2[x=v][y=u] at all 4096 settings:", bool((R + C == 2 * SW).all()))
print("A2 (R,C) value pairs occurring:", sorted(set(zip(R.ravel().tolist(), C.ravel().tolist()))))
rk = lambda M, perm: np.linalg.matrix_rank(M.transpose(perm).reshape(64, 64).astype(float))
print("A3 ranks row-wise (xy|uv): R,C,2SWAP =", rk(R, (0, 1, 2, 3)), rk(C, (0, 1, 2, 3)), rk(SW, (0, 1, 2, 3)),
      "; column-wise (xu|yv):", rk(R, (0, 2, 1, 3)), rk(C, (0, 2, 1, 3)), rk(SW, (0, 2, 1, 3)))

# ---------- Part B: partial sums of the pieces A_i (Definition 5) ----------
# block types: good (R=C=1), bad+ (R=1,C=-1), bad- (R=-1,C=1), zero.  A_i = coeff of T^i in prod_s (R_s + T C_s).
def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): c[i + j] += ai * bj
    return c
types = {"good": [1, 1], "bad+": [1, -1], "bad-": [-1, 1]}
for t in (1, 2, 3, 4):
    vecs = []
    for combo in itertools.product(types, repeat=t):
        p = [1]
        for c in combo: p = polymul(p, types[c])
        vecs.append(p)
    ok = []
    for I in itertools.product((0, 1), repeat=t + 1):
        if min(sum(p[i] for i in range(t + 1) if I[i]) for p in vecs) >= 0: ok.append(I)
    print(f"B  t={t}: index sets I with sum_(i in I) A_i >= 0 entrywise:", ok)

# ---------- Part C: the 2x2 grid, lambda=3, pieces R and C, rows merged as in Prop. 3 / Lemma 1 ----------
# nodes a=(1,1), a'=(1,2), b=(2,1), b'=(2,2).  W_a[e1,s1,x], W_a'[e1,y,s2], W_b[s1,u,e2], W_b'[v,s2,e2].
def Zbrute(Wa, Wa2, Wb, Wb2, ker): return int(np.einsum('abx,ayc,bud,vcd,xyuv->', Wa, Wa2, Wb, Wb2, ker))
# factorisations (17), (18): f(x,y,th), f'(u,v,th)
fR = np.zeros((8, 8, 8), dtype=np.int64); fR2 = np.zeros((8, 8, 8), dtype=np.int64)
for x in B3:
    for y in B3:
        fR[idx[x], idx[y], idx[xor(x, y)]] = sig(x, y)      # [x^y=th] sigma(x,y)
        fR2[idx[x], idx[y], idx[xor(x, y)]] = sig(y, x)     # as f'(u,v,th) = [u^v=th] sigma(v,u)
fC = np.zeros((8, 8, 64), dtype=np.int64); fC2 = np.zeros((8, 8, 64), dtype=np.int64)
for t1 in B3:
    for t2 in B3:
        th = 8 * idx[t1] + idx[t2]
        fC[idx[t1], idx[t2], th] = 1
        for u in B3:
            v = xor(xor(t1, t2), u)
            fC2[idx[u], idx[v], th] = sig(t1, u) * sig(v, t2)
def level(Wa, Wa2, Wb, Wb2, f, f2):
    Top = np.einsum('abx,ayc,xyt->tbc', Wa, Wa2, f)      # table of merged row 1 (signed)
    Bot = np.einsum('bud,vcd,uvt->tbc', Wb, Wb2, f2)     # table of merged row 2 (signed)
    return int((Top * Bot).sum()), Top, Bot
def rand_tables(lo, hi): return [rng.integers(lo, hi + 1, size=(8, 8, 8)).astype(np.int64) for _ in range(4)]
ok = True
for _ in range(20):
    W = rand_tables(-5, 5)
    zr, _, _ = level(*W, fR, fR2); zc, _, _ = level(*W, fC, fC2)
    ok &= (zr == Zbrute(*W, R)) and (zc == Zbrute(*W, C)) and (zr + zc == 2 * Zbrute(*W, SW))
print("C1 integer tables in [-5,5]: merged-row evaluation = piece contraction, and Z_R+Z_C = 2Z (20 trials):", ok)
# additivity in one table (multilinearity), numerically for lambda=3
ok = True
for k in range(4):
    W = rand_tables(-5, 5); W1 = [w.copy() for w in W]; W2 = [w.copy() for w in W]
    T0 = rng.integers(-5, 6, size=(8, 8, 8)); T1 = rng.integers(-5, 6, size=(8, 8, 8))
    W[k] = T0 + T1; W1[k] = T0; W2[k] = T1
    for f, f2 in ((fR, fR2), (fC, fC2)):
        ok &= level(*W, f, f2)[0] == level(*W1, f, f2)[0] + level(*W2, f, f2)[0]
print("C2 additivity of Z_R and Z_C in each of the four tables:", ok)
neg = 0; mn = (0, 0); negtab = 0; trials = 300
for _ in range(trials):
    W = rand_tables(0, 1) if _ % 2 else [(rng.random((8, 8, 8)) < 0.02).astype(np.int64) for _ in range(4)]
    zr, Top, Bot = level(*W, fR, fR2); zc, _, _ = level(*W, fC, fC2)
    assert zr + zc == 2 * Zbrute(*W, SW) >= 0
    neg += (zr < 0) or (zc < 0); negtab += (Top.min() < 0) or (Bot.min() < 0)
    mn = min(mn, (min(zr, zc), 0))
print(f"C3 0/1 tables ({trials} trials): some piece Z_R or Z_C negative in {neg} trials (min {mn[0]}); "
      f"merged-row tables have negative entries in {negtab} trials; Z_R+Z_C=2Z>=0 always")
# point masses
def pm(i, j, k):
    T = np.zeros((8, 8, 8), dtype=np.int64); T[i, j, k] = 1; return T
cnt = {}
for _ in range(4000):
    e1, s1, e2, s2 = rng.integers(0, 8, size=4)
    x, y, u, v = rng.integers(0, 8, size=4)
    if _ % 4 == 0: v = x; u = y
    if _ % 4 == 1: v = idx[xor(xor(B3[x], B3[y]), B3[u])]
    W = [pm(e1, s1, x), pm(e1, y, s2), pm(s1, u, e2), pm(v, s2, e2)]
    zr = level(*W, fR, fR2)[0]; zc = level(*W, fC, fC2)[0]
    key = ("consistent" if (x == v and y == u) else "inconsistent", zr, zc, (zr + zc) // 2)
    cnt[key] = cnt.get(key, 0) + 1
print("C4 point-mass tables (straight edges consistent): (case, Z_R, Z_C, out) -> count:", sorted(cnt.items()))
# product tables: Z_iota = prod of straight inner products * a_{q,iota}
ok = True
for _ in range(10):
    h = rng.integers(-3, 4, size=(4, 3, 8)).astype(np.int64)
    W = [np.einsum('i,j,k->ijk', *h[w]) for w in range(4)]
    straight = int(h[0, 0] @ h[1, 0]) * int(h[0, 1] @ h[2, 0]) * int(h[1, 2] @ h[3, 1]) * int(h[2, 2] @ h[3, 2])
    hx, hy, hu, hv = h[0, 2], h[1, 1], h[2, 1], h[3, 0]
    aR = int(np.einsum('x,y,u,v,xyuv->', hx, hy, hu, hv, R)); aC = int(np.einsum('x,y,u,v,xyuv->', hx, hy, hu, hv, C))
    zr = level(*W, fR, fR2)[0]; zc = level(*W, fC, fC2)[0]
    ok &= (zr == straight * aR) and (zc == straight * aC) and (aR + aC == 2 * int(hx @ hv) * int(hy @ hu))
print("C5 product tables: Z_iota = (straight inner products)*a_iota and a_R+a_C = 2<hx,hv><hy,hu> (10 trials):", ok)

# ---------- Part D: lambda=1, four Pauli pieces, exact polynomial arithmetic in the 32 table entries ----------
# entry at (x,y;u,v): piece (a,b) = c_ab [x=u^a][y=v^a] (-1)^(b(u+v)), c_11=-1, else +1.  Columns (a,b),(a',b') merged.
def padd(p, q, s=1):
    r = dict(p)
    for m, c in q.items():
        r[m] = r.get(m, 0) + s * c
        if r[m] == 0: del r[m]
    return r
def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(sorted(m1 + m2)); r[m] = r.get(m, 0) + c1 * c2
            if r[m] == 0: del r[m]
    return r
var = lambda w, i, j, k: {((w, i, j, k),): 1}          # symbol W_w[i,j,k]
def pauli(a, b, x, u): return (1 if x == (u ^ a) else 0) * (-1) ** (b * u)
def piece_poly(a, b):
    tot = {}
    for e1 in (0, 1):
        for e2 in (0, 1):
            L = {}; Rr = {}
            for s1 in (0, 1):
                for x in (0, 1):
                    for u in (0, 1):
                        g = pauli(a, b, x, u)
                        if g: L = padd(L, pmul(var(0, e1, s1, x), var(2, s1, u, e2)), g)
            for s2 in (0, 1):
                for y in (0, 1):
                    for v in (0, 1):
                        g = pauli(a, b, y, v)
                        if g: Rr = padd(Rr, pmul(var(1, e1, y, s2), var(3, v, s2, e2)), g)
            tot = padd(tot, pmul(L, Rr))
    return {m: (-c if (a, b) == (1, 1) else c) for m, c in tot.items()}
Zp = {}
for e1, s1, e2, s2, x, y in itertools.product((0, 1), repeat=6):
    Zp = padd(Zp, pmul(pmul(var(0, e1, s1, x), var(1, e1, y, s2)), pmul(var(2, s1, y, e2), var(3, x, s2, e2))))
pieces = {(a, b): piece_poly(a, b) for a in (0, 1) for b in (0, 1)}
S = {}
for p in pieces.values(): S = padd(S, p)
print("D1 sum of the four Pauli piece polynomials == 2*Z identically:", padd(S, Zp, -2) == {})
setml = all(sorted(v[0] for v in m) == [0, 1, 2, 3] for p in pieces.values() for m in p)
print("D2 every monomial of every piece has exactly one entry of each table (set-multilinear):", setml,
      "; monomials per piece:", {k: len(p) for k, p in pieces.items()}, "; of Z:", len(Zp))
names = {(0, 0): "II", (1, 0): "XX", (0, 1): "ZZ", (1, 1): "-YY"}
print("D3 coefficient range per piece:", {names[k]: (min(p.values()), max(p.values())) for k, p in pieces.items()})
good = []
for sub in itertools.product((0, 1), repeat=4):
    keys = [k for k, s in zip(pieces, sub) if s]
    T = {}
    for k in keys: T = padd(T, pieces[k])
    if keys and (not T or min(T.values()) >= 0): good.append("+".join(names[k] for k in keys))
print("D4 subsets whose partial sum has only nonnegative coefficients (= nonnegative on all nonnegative tables):", good)
# explicit 0/1 witness of a negative piece: point masses, consistent straight edges, x=u=1,y=v=1 for ZZ.. search
def ev(p, W): return sum(c * np.prod([W[w][i, j, k] for (w, i, j, k) in m]) for m, c in p.items())
for k, p in pieces.items():
    m = min(p, key=lambda mm: p[mm])
    print(f"   piece {names[k]}: min coefficient {p[m]} at point-mass tables {m}")

# ---------- Part E: toy check of the IPS-certificate construction of section 5 ----------
# F = (x1 v x2)(~x1 v x2) | (x1 v ~x2)(~x1 v ~x2), two clusters; variables of the ring: x1,x2,y1..y4,w1,w2.
NV = 8
class P:
    def __init__(s, d=None): s.d = {k: v for k, v in (d or {}).items() if v != 0}
    def __add__(s, o):
        o = o if isinstance(o, P) else P.c(o); r = dict(s.d)
        for k, v in o.d.items(): r[k] = r.get(k, 0) + v
        return P(r)
    __radd__ = __add__
    def __neg__(s): return P({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-(o if isinstance(o, P) else P.c(o)))
    def __rsub__(s, o): return P.c(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, P) else P.c(o); r = {}
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2)); r[k] = r.get(k, 0) + v1 * v2
        return P(r)
    __rmul__ = __mul__
    @staticmethod
    def c(v): return P({(0,) * NV: Fraction(v)})
    @staticmethod
    def v(i): return P({tuple(int(j == i) for j in range(NV)): Fraction(1)})
X = [P.v(0), P.v(1)]; Yf = [P.v(2 + i) for i in range(4)]; Wf = [P.v(6), P.v(7)]
def clause_data(F):
    # clusters: list of lists of clauses; clause = list of (var, sign) ; occurrence bit = value of the variable
    occ = [[(ci, li) for ci, cl in enumerate(cls) for li in range(len(cl))] for cls in F]
    return occ
def build(F, y, w):
    occ = clause_data(F); g = len(F)
    eid = {}; n = 0
    for j, cls in enumerate(F):
        for ci in range(len(cls)): eid[(j, ci)] = n; n += 1
    lam = lambda var_, bit: X[var_] if bit else (1 - X[var_])
    settings = [list(itertools.product((0, 1), repeat=len(o))) for o in occ]
    def falsified(j, z):
        out = []
        for ci, cl in enumerate(F[j]):
            vals = [z[occ[j].index((ci, li))] for li in range(len(cl))]
            if all((b == 0) if sgn else (b == 1) for b, (_, sgn) in zip(vals, cl)): out.append(ci)
        return out
    def omega(j, z, skip=None):
        r = P.c(1)
        for (ci, li), b in zip(occ[j], z):
            if ci != skip: r = r * lam(F[j][ci][li][0], b)
        return r
    TF, U, U0, D = [], [], [], []
    for j in range(g):
        tf, uu, u0, dd = {}, {}, {}, {}
        for z in settings[j]:
            fl = falsified(j, z); om = omega(j, z)
            tf[z] = om if not fl else P.c(0)
            pr = P.c(1)
            for ci in fl: pr = pr * (1 - y[eid[(j, ci)]])
            uu[z] = pr * om; u0[z] = om
            if fl:
                E = fl[0]; cl = F[j][E]
                ell = [(1 - X[v_]) if sgn else X[v_] for (v_, sgn) in cl]      # 'literal false' linear forms
                # (Cbar^2 - Cbar) = sum_i q_i (x_i^2 - x_i), telescoping; here 2-literal clauses
                q = ell[1] * ell[1] * w[cl[0][0]] + ell[0] * w[cl[1][0]]
                rest = P.c(1)
                for ci in fl[1:]: rest = rest * (1 - y[eid[(j, ci)]])
                dd[z] = -(q) * omega(j, z, skip=E) * rest
            else: dd[z] = P.c(0)
        TF.append(tf); U.append(uu); U0.append(u0); D.append(dd)
    def Z(T):                                        # brute-force network value (stands in for the circuit A)
        tot = P.c(0)
        for zs in itertools.product(*settings):
            val = {}
            cons = True
            for j, z in enumerate(zs):
                for (ci, li), b in zip(occ[j], z):
                    v_ = F[j][ci][li][0]
                    if val.setdefault(v_, b) != b: cons = False
            if cons:
                pr = P.c(1)
                for j, z in enumerate(zs): pr = pr * T[j][z]
                tot = tot + pr
        return tot
    deg = {}
    for j in range(g):
        for (ci, li) in occ[j]: deg[F[j][ci][li][0]] = deg.get(F[j][ci][li][0], 0) + 1
    def r_d(d, xv):                                  # x^d+(1-x)^d-1 = r_d(x)(x^2-x), by division in one variable
        co = [Fraction(0)] * (d + 1)
        co[d] += 1
        from math import comb
        for k in range(d + 1): co[k] += comb(d, k) * (-1) ** k
        co[0] -= 1
        qq = [Fraction(0)] * (d - 1)
        for k in range(d, 1, -1):
            qq[k - 2] = co[k]; co[k - 1] += co[k]; co[k] = 0
        assert co[0] == 0 and co[1] == 0
        r = P.c(0); pw = P.c(1)
        for k in range(d - 1): r = r + qq[k] * pw; pw = pw * xv
        return r
    prod = P.c(1)
    for v_, d in deg.items(): prod = prod * (1 + r_d(d, X[v_]) * w[v_])
    Cc = Z(U0) - Z(U)
    for j in range(g): Cc = Cc + Z(TF[:j] + [D[j]] + U[j + 1:])
    return Cc + 1 - prod, Z(TF)
Funsat = [[[(0, True), (1, True)], [(0, False), (1, True)]], [[(0, True), (1, False)], [(0, False), (1, False)]]]
Fsat = [[[(0, True), (1, True)], [(0, False), (1, True)]], [[(0, True), (1, False)], [(0, True), (1, True)]]]
for name, F in (("unsat", Funsat), ("sat", Fsat)):
    cb = []
    for cls in F:
        for cl in cls:
            p = P.c(1)
            for (v_, sgn) in cl: p = p * ((1 - X[v_]) if sgn else X[v_])
            cb.append(p)
    C00, _ = build(F, [P.c(0)] * 4, [P.c(0)] * 2)
    Csub, ZTF = build(F, cb, [X[0] * X[0] - X[0], X[1] * X[1] - X[1]])
    Cform, _ = build(F, Yf, Wf)
    print(f"E  {name}: C(x,0,0)==0: {C00.d == {}};  C(x,Cbar(x),x^2-x)==1: {(Csub - 1).d == {}};  "
          f"C(x,Cbar,x^2-x)==1-Z(T^F): {(Csub - 1 + ZTF).d == {}};  Z(T^F)==0: {ZTF.d == {}};  #monomials of formal C: {len(Cform.d)}")
