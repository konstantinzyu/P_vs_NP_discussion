"""Deterministic exact finite-field certificate of rational packet-span fullness.
The integer-scaled generators are products of rows of C(T)/(T-(y-x)).
A nonzero square minor modulo a prime proves nonzero over Q.
"""
from pathlib import Path
import json
import sympy as sp

P=1000000007
assert sp.isprime(P)

def mul(f,g):
    out=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        if x:
            for j,y in enumerate(g):
                out[i+j]=(out[i+j]+x*y)%P
    return out

def run(L):
    d=L*(2*L-1)
    W={delta: [1] for delta in range(-L+1,L)}
    for delta in W:
        for t in range(-L,L):
            if t!=delta: W[delta]=mul(W[delta],[-t%P,1])
    echelon={}
    selected=[]
    tested=0
    for X in range(1<<L):
        forms=[]
        for x in range(L):
            f=[0]*(2*L)
            for y in range(L):
                if (X>>y)&1:
                    f=[(u+v)%P for u,v in zip(f,W[y-x])]
            forms.append(f)
        products=[[1]]
        for x in range(L):
            products += [mul(f,forms[x]) for f in products]
        for R,f in enumerate(products):
            tested+=1
            row=f+[0]*(d+1-len(f))
            for col in range(d+1):
                if not row[col]: continue
                if col in echelon:
                    factor=row[col]
                    b=echelon[col]
                    row[col:]=[(x-factor*y)%P for x,y in zip(row[col:],b[col:])]
                else:
                    pivot=row[col]
                    inv=pow(pivot,-1,P)
                    row[col:]=[x*inv%P for x in row[col:]]
                    echelon[col]=row
                    selected.append({'R':R,'X':X,'pivot_column':col,'pivot_before_normalization':pivot})
                    break
            if len(echelon)==d+1: break
        if len(echelon)==d+1: break
    out={'L':L,'M':L,'prime':P,'degree_bound':d,'ambient_dimension':d+1,'rank_mod_prime':len(echelon),'full_rational_span_certified':len(echelon)==d+1,'generators_tested':tested,'basis':selected}
    Path(f'GPT/experiments/packet_span_modular_L{L}.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:out[k] for k in out if k!='basis'},flush=True)
    return out

if __name__=='__main__':
    for L in (2,4,8): run(L)
