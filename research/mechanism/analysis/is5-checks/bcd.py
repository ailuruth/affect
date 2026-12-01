import numpy as np
rng=np.random.default_rng(1)
# (b) biased-pattern Hopfield settle: favour episodes that RELIEVED deficits
N,d=200,16; X=rng.normal(size=(N,d)); X/=np.linalg.norm(X,axis=1,keepdims=True)
dD=rng.normal(size=N)   # <D'(delta), Delta delta_j>: >0 worsened, <0 relieved
beta=4.0;mu=2.0
q=rng.normal(size=d)*0.3
def lse(z): m=z.max(); return m+np.log(np.exp(z-m).sum())
def E(xi): return -lse(beta*X@xi-mu*dD)/beta+0.5*xi@xi-q@xi
xi=q.copy(); ups=0; Es=[E(xi)]
for it in range(50):
    p=np.exp(beta*X@xi-mu*dD-lse(beta*X@xi-mu*dD))
    new=X.T@p+q             # CCCP step: grad of convex part = xi; concave part grad = X^T p + q
    xi=0.5*xi+0.5*new       # damped
    Es.append(E(xi)); ups+=Es[-1]>Es[-2]+1e-12
p=np.exp(beta*X@xi-mu*dD-lse(beta*X@xi-mu*dD))
print("(b) energy increases:",ups,"of 50; weighted dD of retrieval:",round(float(p@dD),3),"(negative = relieving episodes favoured); unweighted mean dD",round(float(dD.mean()),3))
# (c) IV for mirror kernel H in closed loop with feedback
T=200000;Htrue=0.3;sz=0.08;phi=0.5
c=np.zeros(T);cp=np.zeros(T);z=sz*rng.normal(size=T);a=np.zeros(T)
for t in range(2,T):
    a[t]=0.95*a[t-1]+0.1*rng.normal()
    cp[t]=Htrue*c[t-1]+a[t]+0.2*rng.normal()
    c[t]=phi*cp[t-1]+0.3*a[t-1]+z[t]   # agent responds to him (feedback) + dither
y=cp[2:];x=c[1:-1];zz=z[1:-1]
naive=np.dot(y,x)/np.dot(x,x)
iv_bad=np.dot(y,zz)/(sz**2*len(zz))
iv=np.dot(y,zz)/np.dot(x,zz)
print("(c) H true",Htrue,"naive",round(naive,3),"IV with sigma^2",round(iv_bad,3),"IV with measured cov",round(iv,3))
# (d) live vs replay: does his affiliation respond to the agent's acts? Bayesian model comparison
def run(live,T=3000):
    acts=(rng.random(T)<0.05).astype(float)   # agent's communicative acts (turns, words)
    a=np.zeros(T)
    for t in range(1,T):
        a[t]=0.97*a[t-1]+(0.5*acts[t-20] if (live and t>=20) else 0)+0.1*rng.normal()
    # regress a_t on lagged acts (window 10-40 ticks) vs AR only; log BF per tick via Gaussian LL
    X=np.array([acts[t-40:t-10].sum() for t in range(40,T)]);A=a[39:T-1];Y=a[40:T]
    def ll(F):
        b=np.linalg.lstsq(F,Y,rcond=None)[0];r=Y-F@b;s2=r.var();return -0.5*len(Y)*np.log(s2)
    F0=np.c_[A];F1=np.c_[A,X]
    return ll(F1)-ll(F0)
print("(d) log BF live-vs-replay (3000 ticks = 5 min): live",round(run(True),1),"replay",round(run(False),1))
