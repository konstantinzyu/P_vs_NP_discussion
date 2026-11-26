# Idea 1: S_lam-symmetric Pauli-diagonal pieces. Minimal budget Theta = max_piece (log2|supp f| + log2|supp fhat|)
# (class weights, max-term in place of sum => exact up to O(log lam) bits) such that beta=(-1)^{n_Y} is a sum of pieces.
import sys, numpy as np
from math import comb, log2, factorial
P=2147483647
def rref_null(M):
    """nullspace basis (rows) of M mod P; M int64 array r x c"""
    M=M.copy()%P; r,c=M.shape; piv=[]; row=0
    for col in range(c):
        if row>=r: break
        nz=np.nonzero(M[row:,col])[0]
        if len(nz)==0: continue
        k=row+nz[0]
        if k!=row: M[[row,k]]=M[[k,row]]
        inv=pow(int(M[row,col]),P-2,P)
        M[row]=(M[row]*inv)%P
        f=M[:,col].copy(); f[row]=0
        idx=np.nonzero(f)[0]
        if len(idx): M[idx]=(M[idx]-(f[idx,None]*M[row][None,:])%P)%P
        piv.append(col); row+=1
    free=[j for j in range(c) if j not in set(piv)]
    N=np.zeros((len(free),c),dtype=np.int64)
    for t,j in enumerate(free):
        N[t,j]=1
        for i,pc in enumerate(piv): N[t,pc]=(-M[i,j])%P
    return N
def rank(M):
    M=M.copy()%P; r,c=M.shape; row=0
    for col in range(c):
        if row>=r: break
        nz=np.nonzero(M[row:,col])[0]
        if len(nz)==0: continue
        k=row+nz[0]
        if k!=row: M[[row,k]]=M[[k,row]]
        inv=pow(int(M[row,col]),P-2,P)
        M[row]=(M[row]*inv)%P
        f=M[row+1:,col].copy(); idx=np.nonzero(f)[0]
        if len(idx): M[row+1+idx]=(M[row+1+idx]-(f[idx,None]*M[row][None,:])%P)%P
        row+=1
    return row
def polymul(a,b):
    r={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            r[(i+k,j+l)]=r.get((i+k,j+l),0)+x*y
    return r
def polypow(a,n):
    r={(0,0):1}
    for _ in range(n): r=polymul(r,a)
    return r
def setup(lam,mode):
    if mode==2:   # classes (j=n_XZ,k=n_Y)
        T=[(j,k) for j in range(lam+1) for k in range(lam+1-j)]
        w=[factorial(lam)//(factorial(lam-j-k)*factorial(j)*factorial(k))*2**j for j,k in T]
        A={(0,0):1,(1,0):2,(0,1):1}; B={(0,0):1,(0,1):-1}; C={(0,0):1,(1,0):-2,(0,1):1}
        pa=[polypow(A,n) for n in range(lam+1)]; pb=[polypow(B,n) for n in range(lam+1)]; pc=[polypow(C,n) for n in range(lam+1)]
        K=np.zeros((len(T),len(T)),dtype=np.int64)
        for r,(mj,mk) in enumerate(T):
            poly=polymul(polymul(pa[lam-mj-mk],pb[mj]),pc[mk])
            for c,(j,k) in enumerate(T): K[r,c]=poly.get((j,k),0)%P
        beta=np.array([(-1)**k%P for j,k in T],dtype=np.int64)
    else:         # one parameter: k=n_Y ; dual z=n_0
        T=list(range(lam+1)); w=[comb(lam,k)*3**(lam-k) for k in T]
        K=np.zeros((lam+1,lam+1),dtype=np.int64)
        for z in T:
            poly=[0]*(lam+1)
            for a in range(z+1):
                for b in range(lam-z+1):
                    poly[a+b]+=comb(z,a)*3**(z-a)*comb(lam-z,b)*(-1)**(lam-z-b)
            for k in T: K[z,k]=poly[k]%P
        beta=np.array([(-1)**k%P for k in T],dtype=np.int64)
    return T,[log2(x) for x in w],K,beta
def costs(lw,upper):
    lw=np.array(lw); ths=sorted(set(np.round(lw,9)))
    if not upper: return ths,ths
    return ths,[log2(sum(2.0**x for x in lw if x<=t+1e-9)) for t in ths]
def feasible(Theta,T,lw,K,beta,upper=False):
    D=len(T); lw=np.array(lw); vecs=[]
    ths,cs=costs(lw,upper)
    for tau,ct in zip(ths,cs):
        if ct>Theta+1e-9: break
        ok=[t for t,c in zip(ths,cs) if c<=Theta-ct+1e-9]
        if not ok: continue
        S=np.nonzero(lw<=tau+1e-9)[0]; Sp=lw<=ok[-1]+1e-9
        rows=np.nonzero(~Sp)[0]
        if len(rows)==0:
            N=np.eye(len(S),dtype=np.int64)
        else:
            N=rref_null(K[np.ix_(rows,S)])
        if len(N)==0: continue
        E=np.zeros((len(N),D),dtype=np.int64); E[:,S]=N; vecs.append(E)
    if not vecs: return False
    M=np.vstack(vecs); r0=rank(M)
    if r0==D: return True
    return rank(np.vstack([M,beta[None,:]]))==r0
def best(lam,mode,upper):
    T,lw,K,beta=setup(lam,mode)
    ths,cs=costs(lw,upper)
    cands=sorted(set(round(a+b,6) for a in cs for b in cs))
    lo,hi=0,len(cands)-1
    assert feasible(cands[hi]+1e-5,T,lw,K,beta,upper)
    while lo<hi:
        mid=(lo+hi)//2
        if feasible(cands[mid]+1e-5,T,lw,K,beta,upper): hi=mid
        else: lo=mid+1
    return cands[lo]
mode=int(sys.argv[1]); 
for lam in map(int,sys.argv[2:]):
    lo=best(lam,mode,False); up=best(lam,mode,True) if mode==1 else float("nan")
    print(f"mode {mode} lam {lam:3d}  rho_lower(max-term) {lo/(4*lam):.4f}  rho_upper(full-sum cost, a valid family) {up/(4*lam):.4f}",flush=True)
