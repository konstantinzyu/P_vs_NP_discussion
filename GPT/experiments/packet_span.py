"""Exact linear spans of K_(R,X) for a single full packet.
Uses integer-scaled W; scaling generators individually does not change Q-span.
"""
from pathlib import Path
import json
import sympy as sp

T = sp.Symbol('T')

def coeffs(poly, d):
    p = sp.Poly(poly, T)
    return [p.nth(k) for k in range(d+1)]

def run(L):
    a = L.bit_length()-1
    d = L*(2*L-1)
    C = sp.Poly(sp.prod(T-t for t in range(-L,L)), T)
    W = [[C.exquo(sp.Poly(T-(y-x), T)) for y in range(L)] for x in range(L)]
    rows=[]
    labels=[]
    for X in range(1<<L):
        forms=[sum((W[x][y] for y in range(L) if (X>>y)&1),sp.Poly(0,T)) for x in range(L)]
        products=[sp.Poly(1,T)]
        for x in range(L):
            products += [p*forms[x] for p in products]
        for R,p in enumerate(products):
            rows.append([p.nth(k) for k in range(d+1)])
            labels.append((R,X))
    A=sp.Matrix(rows)
    basis_indices=A.T.rref()[1]
    basis=A[list(basis_indices),:]
    constraints=basis.nullspace()
    h=L//(a+1)
    P=sp.Poly(sp.prod((T-t)**(h*(a+1-((abs(t)&-abs(t)).bit_length()-1))) for t in range(-L,L) if t),T)
    pv=sp.Matrix([P.nth(k) for k in range(d+1)])
    witness_obstructions=[(v.T*pv)[0] for v in constraints]
    out={'L':L,'a':a,'M':L,'degree_bound':d,'generator_count':len(rows),'rank':len(basis_indices),'codimension':len(constraints),'basis_labels':[labels[i] for i in basis_indices], 'coefficient_constraints':[[str(c) for c in v] for v in constraints], 'witness_h':h,'witness_degree':P.degree(),'witness_in_span':not any(witness_obstructions),'witness_constraint_values':[str(c) for c in witness_obstructions]}
    Path(f'GPT/experiments/packet_span_L{L}.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:out[k] for k in ['L','degree_bound','rank','codimension','witness_degree','witness_in_span','witness_constraint_values']})

if __name__=='__main__':
    for L in (2,4): run(L)
