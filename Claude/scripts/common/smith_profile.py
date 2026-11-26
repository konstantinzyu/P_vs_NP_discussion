# 2-adic Smith exponents of the off-group block of the Cauchy deformation W(t+alpha*zeta)
# (quantitative-contraction.tex eq. tensor-cauchy), exact rational arithmetic.
import sys
from fractions import Fraction
def v2(q):
    if q==0: return None
    n,d=q.numerator,q.denominator; v=0
    while n%2==0: n//=2; v+=1
    while d%2==0: d//=2; v-=1
    return v
def smith2(Mx):
    Mx=[r[:] for r in Mx]; n=len(Mx); m=len(Mx[0]); out=[]
    rows=list(range(n)); cols=list(range(m))
    while rows and cols:
        best=None
        for r in rows:
            for c in cols:
                v=v2(Mx[r][c])
                if v is not None and (best is None or v<best[0]): best=(v,r,c)
        if best is None: break
        v,r,c=best; out.append(v); p=Mx[r][c]
        rows.remove(r); cols.remove(c)
        for r2 in rows:
            f=Mx[r2][c]/p
            if f!=0:
                for c2 in cols: Mx[r2][c2]-=f*Mx[r][c2]
    return out
def block(a,t,zeta,bit):
    L=1<<a; S=range(-L,L); alpha=1<<(a+1); T=t+alpha*zeta
    i=v2(Fraction(t))
    Cp0=Fraction(1)
    for q in S:
        if q!=0: Cp0*=(-q)
    full=Fraction(1); 
    for q in S: full*=(T-q)
    def W(x,y): return full/(T-(y-x))/Cp0
    idx=[x for x in range(L) if (x>>i)&1==bit]
    return [[W(x,y) for y in idx] for x in idx], i
for a in (3,4,5,6):
    L=1<<a
    for t in ([1,2,4,3,6,-1] if a<6 else [1,2,4]):
        for zeta in ((1,3) if a<6 else (1,)):
            B,i=block(a,t,zeta,0); e=sorted(smith2(B))
            D=L>>i
            # profile: number with e_k<=w
            base=e[0]
            prof=[sum(1 for x in e if x-base<w) for w in (1,2,4,8,16,32) if w<=L]
            print(f"a={a} L={L} t={t} i={i} D={D} zeta={zeta} rank={len(e)} min={base} (a+1-i={a+1-i}) e-min={[x-base for x in e]}")
