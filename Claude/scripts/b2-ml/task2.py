# Task 2: nonnegative pieces.  Exact integer arithmetic.  python3 -I task2.py
import itertools
from fractions import Fraction
# --- Pauli regroupings at width 1: entry (x,y;u,v) of P (x) P' is <x|P|u><y|P'|v>, P_ab = X^a Z^b, P_ab|u> = (-1)^(bu)|u^a>
def P(a, b): return {(x, u): ((-1) ** (b * u) if x == u ^ a else 0) for x in (0, 1) for u in (0, 1)}
def tens(A, B): return {(x, y, u, v): A[(x, u)] * B[(y, v)] for x, y, u, v in itertools.product((0, 1), repeat=4)}
II, XX, ZZ, YY = tens(P(0,0),P(0,0)), tens(P(1,0),P(1,0)), tens(P(0,1),P(0,1)), tens(P(1,1),P(1,1))
SW = {k: int(k[0] == k[3] and k[1] == k[2]) for k in II}
add = lambda *Ms: {k: sum(s * M[k] for s, M in Ms) for k in II}
print("2SWAP == II+XX+ZZ-YY:", add((1,II),(1,XX),(1,ZZ),(-1,YY)) == {k: 2*v for k, v in SW.items()})
G1, G2 = add((1,II),(1,ZZ)), add((1,XX),(-1,YY))
print("II+ZZ == 2[x=v][y=u][u=v]:", G1 == {k: 2*SW[k]*int(k[2]==k[3]) for k in II},
      "  XX-YY == 2[x=v][y=u][u!=v]:", G2 == {k: 2*SW[k]*int(k[2]!=k[3]) for k in II})
def rank_q(rows):
    rows = [[Fraction(x) for x in r] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk
B2 = list(itertools.product((0, 1), repeat=2))
rowm = lambda M: [[M[(x, y, u, v)] for (u, v) in B2] for (x, y) in B2]
colm = lambda M: [[M[(x, y, u, v)] for (y, v) in B2] for (x, u) in B2]
for name, M in (("II+ZZ", G1), ("XX-YY", G2), ("2SWAP", {k: 2*v for k, v in SW.items()}), ("II", II), ("XX", XX), ("ZZ", ZZ), ("YY", YY)):
    print(f"  {name:6s} min entry {min(M.values()):2d}  rank row-wise {rank_q(rowm(M))}  column-wise {rank_q(colm(M))}")
# --- exhaustive: every 0/1 pattern supported on the crossing support has row rank = column rank = |support|
def gf2rank(rows):
    rows = list(rows); rk = 0
    while rows:
        r = rows.pop()
        if r:
            rk += 1; low = r & -r
            rows = [x ^ r if x & low else x for x in rows]
    return rk
for lam in (1, 2):
    S = list(itertools.product((0, 1), repeat=lam)); pts = [(x, y) for x in S for y in S]      # support point: (x,y,u,v)=(x,y,y,x)
    pair = {p: i for i, p in enumerate(pts)}; n = len(pts); bad = 0; tot = 0
    for mask in range(1, 1 << n):
        sub = [pts[i] for i in range(n) if mask >> i & 1]; tot += 1
        rr = [0] * n; cc = [0] * n
        for (x, y) in sub:
            rr[pair[(x, y)]] |= 1 << pair[(y, x)]        # row-wise: row (x,y), column (u,v)=(y,x)
            cc[pair[(x, y)]] |= 1 << pair[(y, x)]        # column-wise: row (x,u)=(x,y), column (y,v)=(y,x)
        if gf2rank(rr) != len(sub) or gf2rank(cc) != len(sub): bad += 1
    print(f"lambda={lam}: {tot} nonempty sub-patterns of the crossing support; GF(2)-rank (<= rational rank <= |S|) differs from |S| in {bad} cases")
    # cost inequality over all multisets of support sizes that cover (partitions of 4^lam): sum_i 2^{2e*ceil(log|S_i|)} >= 2^{4 e lam}
    def parts(m, mx):
        if m == 0: yield []; return
        for k in range(min(m, mx), 0, -1):
            for r in parts(m - k, k): yield [k] + r
    worst = {}
    for e2 in (Fraction(1), Fraction(1, 2)):       # 2e = 1 (e=1/2) and 2e = 1/2 (e=1/4)
        mn = None; cnt = 0
        for p in parts(n, n):
            cnt += 1
            cs = [(k - 1).bit_length() for k in p]   # ceil(log2 k)
            if e2 == 1: val = (sum(2 ** c for c in cs), 0)
            else: val = (sum(2 ** (c // 2) for c in cs if c % 2 == 0), sum(2 ** (c // 2) for c in cs if c % 2))  # a + b*sqrt2
            key = val[0] + val[1] * 1.4142135623730951
            if mn is None or key < mn[0]: mn = (key, val, p)
        target = n if e2 == 1 else 2 ** lam
        a, b = mn[1]; ok = a >= target or 2 * b * b >= (target - a) ** 2
        print(f"   2e={e2}: {cnt} partitions; min of sum_i 2^(2e c_i) = {a}+{b}*sqrt2 at sizes {mn[2]}; target 2^(4e lam) = {target}; inequality holds: {ok}")
# --- e_ell of (38): exact for levels 0..2, then rigorous bounds (K_l >= 10^30 for l>=1, so 2/K_l <= 2e-30)
K, lo, hi, rho = 64, Fraction(1, 2), Fraction(1, 2), Fraction(11, 12)
for l in range(0, 14):
    print(f"   level {l}: {float(lo):.6f} <= e <= {float(hi):.6f}  {'< 2/9' if hi < Fraction(2, 9) else ('>= 2/9' if lo >= Fraction(2, 9) else '?')}")
    eps = Fraction(2, K) if l == 0 else Fraction(2, 10 ** 30)
    lo, hi = (rho * lo if l else (rho + eps) * lo + eps), (rho + eps) * hi + eps
