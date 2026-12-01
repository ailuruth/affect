import numpy as np
rng=np.random.default_rng(7)
# (2) switching contingency with EXOGENOUS probes (acts G did not choose: reflex/dither events, Poisson)
def detect(live, Gam, T=3000, lat=20, probe_rate=0.02, sig=1.0, rho=0.95, prior_tau=2.0):
    probes=(rng.random(T)<probe_rate).astype(float)
    a=np.zeros(T)
    for t in range(1,T):
        a[t]=rho*a[t-1]+(Gam*probes[t-lat] if (live and t>=lat) else 0)+sig*np.sqrt(1-rho**2)*rng.normal()
    # features: probe-locked response (lag window 10..40), AR residual
    X=np.array([probes[t-40:t-10].sum() for t in range(40,T)]);A=a[39:T-1];Y=a[40:T]
    r=Y-rho*A; s2=sig**2*(1-rho**2)
    # Bayes factor with Gaussian prior on gamma_eff ~ N(0, prior_tau^2 * s2) (Occam term included), closed form
    XX=X@X; XY=X@r; v0=prior_tau**2
    logBF=-0.5*np.log(1+v0*XX/s2*s2/s2) + 0.5*(XY**2/s2**2)/(XX/s2+1/(v0*s2)) 
    return logBF
for Gam in [1.0,0.3,0.1]:
    L=[detect(True,Gam) for _ in range(20)]; R=[detect(False,Gam) for _ in range(20)]
    print(f"Gamma={Gam}sd  live logBF median {np.median(L):.1f}  P(logBF>2.3) {np.mean(np.array(L)>2.3):.2f} | replay median {np.median(R):.2f}  false-live {np.mean(np.array(R)>2.3):.2f}")
# replay-timing attack: agent times its CHOSEN acts to a remembered replay's warmth; probes are exogenous so the test ignores chosen acts
print("attack: chosen acts excluded from the test by construction; replay vs exogenous probes -> see replay false-live rate above")
# (3) bounded episodic bias: retrieval accuracy vs mu*range(b)
N,d=200,16; X=rng.normal(size=(N,d)); X/=np.linalg.norm(X,axis=1,keepdims=True); b=rng.normal(size=N)
beta=8.0
def acc(mu,trials=300):
    ok=0
    for _ in range(trials):
        j=rng.integers(N); q=X[j]+0.15*rng.normal(size=d)
        xi=q.copy()
        for it in range(20):
            z=beta*X@xi-mu*b; p=np.exp(z-z.max()); p/=p.sum(); xi=0.5*xi+0.5*(X.T@p+q*0.0+ (q-xi)*0.0)
        z=beta*X@q-mu*b; p=np.exp(z-z.max()); p/=p.sum()
        ok+= np.argmax(p)==j
    return ok/trials
sims=X@X.T; np.fill_diagonal(sims,-1); margin=np.median(1-sims.max(1))
for mu in [0.0,0.5,1.0,2.0,4.0]:
    print(f"mu={mu} mu*range(b)={mu*(b.max()-b.min()):.1f} beta*margin={beta*margin:.2f} retrieval acc {acc(mu):.2f}")
