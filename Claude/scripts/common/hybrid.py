# hybrid H_j: j Anthropic levels (factor rho=2^(alpha-1) each, log K halves) on top of an OpenAI-type base
# with exponent C*(log2 K_base)^(-gamma).  X=log2 K_top.  Exact recurrence (40) with zeta_l, 3/K_l terms.
import math
def H(X,j,alpha,gamma,C=1.0):
    rho=2**(alpha-1); x=X/2**j; e=min(0.5,C*x**(-gamma))
    for l in range(j):
        zeta=2.0**(-(l+5)); e=(rho+3*zeta)*e+3*2.0**(-x); x*=2
    return e
for alpha,gamma in ((.5,.5),(.4,.5),(.5,.6),(.4,.6),(.6,.4),(1/3,.5)):
    for X in (2**10,2**20,2**40):
        J=int(math.log2(X/18))
        row=[-math.log(H(X,j,alpha,gamma))/math.log(X) for j in range(0,J+1,max(1,J//6))]
        print(f"alpha={alpha:.3f} gamma={gamma} log2K=2^{int(math.log2(X))} J={J}: effective exponent c_j =",[round(c,3) for c in row])
