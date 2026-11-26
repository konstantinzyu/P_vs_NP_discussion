# rho_eff check: weighted budget alpha*c_row + (1-alpha)*c_col <= B (c_row = log|supp fhat|, c_col = log|supp f|), max-term costs.
import sys, numpy as np
sys.argv=[sys.argv[0],'0']  # prevent pauli_sym main loop
import importlib.util
spec=importlib.util.spec_from_file_location('ps','pauli_sym.py'); ps=importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
def feasible(B,al,T,lw,K,beta):
    D=len(T); lw=np.array(lw); vecs=[]; ths=sorted(set(np.round(lw,9)))
    for tau in ths:                       # tau = column cost (supp f), tau' = row cost (supp fhat)
        rem=(B-(1-al)*tau)/al
        if rem<ths[0]-1e-9: continue
        S=np.nonzero(lw<=tau+1e-9)[0]; Sp=lw<=rem+1e-9; rows=np.nonzero(~Sp)[0]
        N=np.eye(len(S),dtype=np.int64) if len(rows)==0 else ps.rref_null(K[np.ix_(rows,S)])
        if len(N)==0: continue
        E=np.zeros((len(N),D),dtype=np.int64); E[:,S]=N; vecs.append(E)
    if not vecs: return False
    M=np.vstack(vecs); r0=ps.rank(M)
    return r0==D or ps.rank(np.vstack([M,beta[None,:]]))==r0
for lam in (8,12,16):
    T,lw,K,beta=ps.setup(lam,2)
    for al in (0.2,0.35,0.5):
        lo,hi=0.0,2.0*lam
        while hi-lo>0.02*lam/8:
            mid=(lo+hi)/2
            if feasible(mid,al,T,lw,K,beta): hi=mid
            else: lo=mid
        print(f"lam {lam} alpha {al}: rho_eff-type bound B/(2 lam) = {hi/(2*lam):.4f}",flush=True)
