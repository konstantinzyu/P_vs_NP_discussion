import numpy as np, itertools
from math import log2, sqrt
# Idea 6: flattening ranks of the clique tensor Z_{K,Q}[z_1..z_K] = prod_{w<w'} [z_w(w') = z_{w'}(w)]
def clique_flat(K,Q):
    labs=list(itertools.product(range(Q),repeat=K-1))   # z_w: one label per neighbour (ordered by neighbour index)
    def lab(w,z,wp): return z[wp if wp<w else wp-1]
    res={}
    for r in range(1,K//2+1):
        S=list(range(r)); Sc=list(range(r,K))
        rows=list(itertools.product(labs,repeat=r)); cols=list(itertools.product(labs,repeat=K-r))
        M=np.zeros((len(rows),len(cols)),dtype=np.int8)
        for i,zr in enumerate(rows):
            if not all(lab(S[a],zr[a],S[b])==lab(S[b],zr[b],S[a]) for a in range(r) for b in range(a+1,r)): continue
            for j,zc in enumerate(cols):
                if not all(lab(Sc[a],zc[a],Sc[b])==lab(Sc[b],zc[b],Sc[a]) for a in range(K-r) for b in range(a+1,K-r)): continue
                if all(lab(S[a],zr[a],Sc[b])==lab(Sc[b],zc[b],S[a]) for a in range(r) for b in range(K-r)): M[i,j]=1
        res[r]=(np.linalg.matrix_rank(M.astype(float)),Q**(r*(K-r)),int(M.sum()))
    return res
print("Idea 6 flattening ranks (rank, Q^{|S||S^c|}, #nonzeros=Q^{K(K-1)/2}):")
print("  K=3,Q=2:",clique_flat(3,2)); print("  K=3,Q=3:",clique_flat(3,3)); print("  K=4,Q=2:",clique_flat(4,2))
# Idea 4: k-clique through the (K,lambda)-clique: Q=n^2 => time n^{2 e K^2}; brute force n^K; FMM n^{0.79K}
print("Idea 4: e needed for n^{o(K)}: e=o(1/K); generic-table floor e>=1/K; paper e(K)~0.645*(log2 K)^(-1/2) (grid, App. B pieces)")
for K in (10,100,10**4,10**8):
    e=0.645/sqrt(log2(K)); print(f"  K={K}: exponent of n: 2eK^2={2*e*K*K:.3g} vs brute force K={K} vs needed <0.79K={0.79*K:.3g}")
# Idea 8: verifier-size principle. H_circ: #SAT of circuits with S gates in 2^{C S/sqrt(log2 S)}; beats 2^w iff S < w sqrt(log2 S)/C
print("Idea 8: MCSP[s] on t sampled rows: witness w=s(2log2 s+2) bits, verifier S>=t*s gates, t>=w")
for s in (40,10**3,10**6):
    w=s*(2*log2(s)+2); S=w*s; print(f"  s={s}: w={w:.3g}, S={S:.3g}, S/sqrt(log2 S)={S/sqrt(log2(S)):.3g}  (ratio to w: {S/sqrt(log2(S))/w:.3g})")
# Idea 5: Toda/VV amplification
print("Idea 5: Sigma_2-3SAT, n_x=n_y=n/2: t>=n_x/log2(8/7) hashes; variables n_x+t*n_y")
for n in (100,1000,10**4):
    t=(n/2)/log2(8/7); N=n/2+t*n/2; print(f"  n={n}: t={t:.0f}, N={N:.3g}, N/sqrt(log2 N)={N/sqrt(log2(N)):.3g} vs n={n}")
