# Idea 1 sanity: Pauli-diagonal pieces A_f = sum_g f(g) U_g on V(x)V, V=(C^2)^{(x)lam}.
# Claims: (i) sum_g 2^-lam beta(g) U_g = SWAP (crossing [x=v][y=u]); (ii) row rank (xy|uv) = |supp fhat|;
# (iii) column rank (xu|yv) = |supp f|.
import numpy as np, itertools, random
I2=np.eye(2); X=np.array([[0,1],[1,0.]]); Z=np.diag([1.,-1]); XZ=X@Z   # XZ = -iY, real
site=[I2,X,XZ,Z]            # labels 0=I,1=X,2=Y,3=Z ; U_g = P(x)P with U_Y := (XX)(ZZ) = XZ(x)XZ
beta_site=[1,1,-1,1]
def kron(*a):
    r=np.array([[1.]])
    for m in a: r=np.kron(r,m)
    return r
def check(lam,trials=200):
    Q=2**lam; G=list(itertools.product(range(4),repeat=lam))
    P={g:kron(*[site[i] for i in g]) for g in G}
    U={g:np.kron(P[g],P[g]) for g in G}        # acts on V(x)V, index (x,y),(u,v)
    for g in G:  # U_Y site = XZ(x)XZ = (XX)(ZZ) ; fine
        pass
    SW=np.zeros((Q*Q,Q*Q))
    for a in range(Q):
        for b in range(Q): SW[a*Q+b,b*Q+a]=1
    S=sum(np.prod([beta_site[i] for i in g])*U[g] for g in G)/Q
    print("lam",lam,"SWAP identity:",np.allclose(S,SW))
    # characters: chi_s(g) = prod over sites of (-1)^{omega(s_i,g_i)}, omega symplectic on Z2^2
    vec={0:(0,0),1:(1,0),2:(1,1),3:(0,1)}
    def chi(s,g):
        e=0
        for si,gi in zip(s,g):
            a,b=vec[si]; c,d=vec[gi]; e^=(a&d)^(b&c)
        return -1 if e else 1
    bad=0
    for _ in range(trials):
        k=random.randint(1,len(G)); sup=random.sample(G,k)
        f={g:random.choice([-3,-2,-1,1,2,3]) for g in sup}
        if random.random()<0.5:   # structured: coset-character
            f={g:(1 if all(i in (0,1) for i in g) else 0) for g in G}; f={g:v for g,v in f.items() if v}
        A=sum(v*U[g] for g,v in f.items())
        rr=np.linalg.matrix_rank(A)
        T=A.reshape(Q,Q,Q,Q)                    # x,y,u,v
        B=T.transpose(0,2,1,3).reshape(Q*Q,Q*Q) # (x,u)|(y,v)
        rc=np.linalg.matrix_rank(B)
        fh=[sum(v*chi(s,g) for g,v in f.items()) for s in G]
        sf=sum(1 for v in fh if v!=0)
        if rc!=len(f) or rr!=sf: bad+=1
    print("  mismatches (row rank vs |supp fhat|, col rank vs |supp f|):",bad,"of",trials)
check(1); check(2)
