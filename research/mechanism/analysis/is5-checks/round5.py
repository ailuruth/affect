import numpy as np
rng=np.random.default_rng(11)
# (1) memory: two slow heads (30 min, 8 h) at d_k=256, Sigma beta=0.08; fraction of true map fitted after 30 min / 2 h / 8 h of ticks
dk,nv=256,8
W=rng.normal(size=(nv,dk))/np.sqrt(dk)
al=np.array([1-1/18000,1-1/288000]); be=np.array([0.05,0.03])
M=np.zeros((2,nv,dk))
K=rng.normal(size=(1000,dk));K/=np.linalg.norm(K,axis=1,keepdims=True)
def fit():
    S=M.sum(0);return 1-np.mean(np.sum((K@S.T-K@W.T)**2,1))/np.mean(np.sum((K@W.T)**2,1))
marks={18000:"30 min",72000:"2 h",288000:"8 h"}
for t in range(1,288001):
    k=rng.normal(size=dk);k/=np.linalg.norm(k)
    v=W@k+0.3*rng.normal(size=nv)*np.linalg.norm(W@k)
    e=np.clip(v-M.sum(0)@k,-3,3)
    M=al[:,None,None]*M+be[:,None,None]*e[None,:,None]*k[None,None,:]
    if t in marks: print(f"(1) after {marks[t]}: fraction of map fitted {fit():.2f}; head shares {[round(float(np.linalg.norm(M[h])/np.linalg.norm(M.sum(0))),2) for h in range(2)]}")
# (2) liveness: slope of (onset - chosen yield) on causal jitter j~U(0,J); live slope 1, replay 0; agent chooses yield times freely
def run(live,n,J,sr):
    j=rng.uniform(0,J,n); tc=rng.uniform(0,10,n)  # chosen yield times arbitrary (agent's choice, even adversarial)
    o = tc+j+sr*np.abs(rng.normal(size=n))+0.2 if live else tc+rng.normal(0,0.5,n)  # replay: onset set by its own schedule; adversary aligns tc to it (no dependence on j)
    y=o-tc; X=np.c_[np.ones(n),j]; b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; se=np.sqrt(r.var()/np.sum((j-j.mean())**2))
    return b[1],se
for J in [0.2,0.4]:
    for n in [30,100,300]:
        L=[run(True,n,J,0.3) for _ in range(200)];R=[run(False,n,J,0.3) for _ in range(200)]
        # decision: slope test z = (slope-0)/se for live vs replay; report power at one-sided z>2.3 for live and false-live for replay
        pl=np.mean([s/se>2.3 for s,se in L]); fr=np.mean([s/se>2.3 for s,se in R])
        print(f"(2) jitter U(0,{J}s) yields={n}: live detected {pl:.2f}, replay judged live {fr:.2f}")
