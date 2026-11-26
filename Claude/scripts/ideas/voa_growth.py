# Idea 2: rho(h) = log2(sum_{E<=2h} dim V_E) / (2 log2 dim V_h) for graded characters of vertex algebras.
# Paper (App. B, eq. 77): pieces factor through weights <= 2h+s and <= 2h-s; lambda = log2 dim V_h.
from math import log2, sqrt
def series(parts_mult, N):
    """coefficients of prod_n (1-q^n)^(-m(n)) (m>0 bosonic) or (1+q^n)^(m) (m<0 -> |m| fermionic) up to N"""
    d=[0]*(N+1); d[0]=1
    for n in range(1,N+1):
        m=parts_mult(n)
        for _ in range(abs(m)):
            if m>0:
                for E in range(n,N+1): d[E]+=d[E-n]
            else:
                for E in range(N,n-1,-1): d[E]+=d[E-n]
    return d
N=3200
fams={
 "Heisenberg c=1 (paper)": lambda n:1,
 "2 free bosons":          lambda n:2,
 "8 free bosons":          lambda n:8,
 "free fermion (distinct)":lambda n:-1,
 "Lee-Yang M(2,5) vacuum (parts = 2,3 mod 5)": lambda n:1 if n%5 in (2,3) else 0,
 "Ising-like: parts odd (c=1/2 growth)": lambda n:1 if n%2 else 0,
 "subVOA parts >= 8":      lambda n:1 if n>=8 else 0,
 "parts >= 40":            lambda n:1 if n>=40 else 0,
 "NOT a VOA: parts <= 6 (poly growth)": lambda n:1 if n<=6 else 0,
 "NOT a VOA: binary partitions": lambda n:1 if n&(n-1)==0 else 0,
}
print("target 1/sqrt2 = %.4f"%(1/sqrt(2)))
for name,f in fams.items():
    d=series(f,N); out=[]
    for h in (25,50,100,200,400,800,1600):
        if d[h]<2: out.append("   -  "); continue
        lam=log2(d[h]); tot=log2(sum(d[:2*h+1]))
        out.append("%.4f(lam=%d,log|I|/lam=%.2f)"%(tot/(2*lam),lam,log2(4*h+1)/lam))
    print(name); print("   h=25..1600:"," ".join(out))
