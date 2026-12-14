"""SDR V01 BCF, frozen-model interface; no training or forward on import."""
import math
GAMMA=.04999
def constants(theta):
    R,M,V=theta["R"],theta["M"],theta["V"]
    P=[]
    for row in R:
        row=[float(v) for v in row]
        e=[math.exp(v-max(row)) for v in row]
        P.append([v/math.fsum(e) for v in e])
    L=math.fsum(abs(float(V[1][h])-float(V[0][h]))*(abs(float(M[h][0]))+abs(float(M[h][1]))) for h in range(32))
    delta=min(P[i][i]-.5 for i in range(4))
    rho=min(.125,delta/4,GAMMA/(4*L)) if L>0 else min(.125,delta/4)
    if not (math.isfinite(L) and L>=0 and delta>0 and math.isfinite(rho) and rho>=2**-40):
        raise ValueError("BCF infeasible")
    return dict(L=L,delta=delta,rho=rho,eps=rho/8,tau=rho*GAMMA/4,feasible=True)
def feedback(D,c):
    eps,tau=c["eps"],c["tau"]
    return eps+(1-2*eps)*(.5+D/(2*(abs(D)+tau)))
