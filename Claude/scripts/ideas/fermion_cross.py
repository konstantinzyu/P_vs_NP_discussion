# Idea 3: bundle crossing = 1/2 * F * (1 + Px + Py - Px Py), F = product of elementary fermionic swaps (matchgates),
# Px, Py = parity operators of the two bundles (Gaussian). Check for bundles of l qubits, and report ranks of the 4 terms.
import numpy as np, itertools
def run(l):
    n=2*l; dim=2**n
    def perm_swap(i):  # fSWAP on adjacent qubits i,i+1 : |ab> -> (-1)^{ab}|ba>
        M=np.zeros((dim,dim))
        for s in range(dim):
            b=[(s>>(n-1-k))&1 for k in range(n)]
            sign=-1 if b[i]&b[i+1] else 1
            b[i],b[i+1]=b[i+1],b[i]
            t=sum(v<<(n-1-k) for k,v in enumerate(b)); M[t,s]=sign
        return M
    F=np.eye(dim)
    # move each y wire leftwards across all x wires
    for j in range(l):
        for i in range(l-1+j, j-1, -1): F=perm_swap(i)@F
    par=lambda idx: np.diag([(-1)**sum((s>>(n-1-k))&1 for k in idx) for s in range(dim)]).astype(float)
    Px=par(range(l)); Py=par(range(l,n)); I=np.eye(dim)
    SW=np.zeros((dim,dim)); Q=2**l
    for a in range(Q):
        for b in range(Q): SW[b*Q+a,a*Q+b]=1
    terms=[F, F@Px, F@Py, -F@Px@Py]
    ok=np.allclose(0.5*sum(terms),SW)
    rk=[]
    for T in terms:
        A=T.reshape(Q,Q,Q,Q); rk.append((np.linalg.matrix_rank(T),np.linalg.matrix_rank(A.transpose(0,2,1,3).reshape(Q*Q,Q*Q))))
    print(f"l={l}: SWAP_bundle = (1/2) sum of 4 Gaussian terms: {ok}; (row rank, column rank) of the terms: {rk}, Q^2={Q*Q}")
for l in (1,2,3): run(l)
