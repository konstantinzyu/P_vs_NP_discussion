# (1) linear complexity (Berlekamp-Massey mod p) of f(r)=r*[r in S], r=1..N : finite-order generalised
#     exchange identity P(w1,w2)[J_S(w1),J_S(w2)]=0  <=>  f satisfies a constant-coefficient recurrence.
# (2) local growth exponent of p_S(E) = #partitions of E with parts in S.
import math
P=(1<<61)-1
def bm(s):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%P
        if d==0: m+=1
        else:
            T=C[:]; coef=d*pow(b,P-2,P)%P
            C=C+[0]*(len(B)+m-len(C))
            for i,x in enumerate(B): C[i+m]=(C[i+m]-coef*x)%P
            if 2*L<=n: L=n+1-L;B=T;b=d;m=1
            else: m+=1
    return L
def pS(S,E):
    p=[1]+[0]*E
    for j in sorted(S):
        if j>E: break
        for e in range(j,E+1): p[e]+=p[e-j]
    return p
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
sets={
 'all':lambda r:True,'even':lambda r:r%2==0,'odd':lambda r:r%2==1,'1,4 mod 5':lambda r:r%5 in(1,4),
 '3 mod 7, r>20':lambda r:r%7==3 and r>20,
 'powers of 2':lambda r:r&(r-1)==0,'squares':lambda r:math.isqrt(r)**2==r,
 'cubes':lambda r:round(r**(1/3))**3==r,'primes':isprime,
 'r=floor(k^1.5)':None}
fl={int(k**1.5) for k in range(1,2000)}
sets['r=floor(k^1.5)']=lambda r:r in fl
print("set | lin.complexity at N=100,200,400 | local exponent log2(ln p_S(2E)/ln p_S(E)) at E=2000,4000,8000 | predicted kappa/(kappa+1)")
for name,ind in sets.items():
    lc=[bm([r*(1 if ind(r) else 0) for r in range(1,N+1)]) for N in (100,200,400)]
    S=[r for r in range(1,16001) if ind(r)]
    p=pS(S,16000)
    ex=[]
    for E in (2000,4000,8000):
        # use cumulative counts to avoid zeros
        c1=sum(p[:E+1]); c2=sum(p[:2*E+1])
        ex.append(round(math.log2(math.log(c2)/math.log(c1)),3))
    print(name,'|',lc,'|',ex)
