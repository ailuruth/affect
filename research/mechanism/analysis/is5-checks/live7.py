import numpy as np
rng=np.random.default_rng(5)
J=0.6; mu=0.25; P0=0.95; per_sess=15  # probes per 30-min session
def llr(d,j,w,sig):  # log p_live(d|j) - log p_replay(d), replay = marginal of live (matched)
    # marginal of d under live: mixture over j~U(0,J) of N(w j+mu, sig^2) -> approximate by numeric integration
    jj=np.linspace(0,J,61)
    pl=np.exp(-(d-w*j-mu)**2/(2*sig**2))/np.sqrt(2*np.pi*sig**2)
    pm=np.mean(np.exp(-(d[:,None]-w*jj[None,:]-mu)**2/(2*sig**2))/np.sqrt(2*np.pi*sig**2),1)
    return np.log(pl)-np.log(pm)
def sessions_to(replay,w,sig,w_assumed,maxs=20,thr=0.1,trials=300):
    out=[]
    for _ in range(trials):
        lo=np.log(P0/(1-P0)); hit=None
        for s in range(1,maxs+1):
            lo=np.log(P0/(1-P0))   # per-session latent: restart from prior each session (no carry within a replay)
            j=rng.uniform(0,J,per_sess)
            if replay:
                j2=rng.uniform(0,J,per_sess); d=w*j2+mu+sig*rng.normal(size=per_sess)  # replay: same marginal, independent of the agent's jitter
            else:
                d=w*j+mu+sig*rng.normal(size=per_sess)
            lo+=np.sum(llr(d,j,w_assumed,sig))
            if 1/(1+np.exp(-lo))<thr: hit=s;break
        out.append(hit)
    return out
print("per-session latent, prior 0.95, 15 probes/session; P(live)<0.1 within a session:")
for sig in [0.3,0.45]:
    for w in [1.0,0.5,0.25]:
        R=sessions_to(True,w,sig,w); L=sessions_to(False,w,sig,w)
        fr=np.mean([r is not None and r==1 for r in R]); fa=np.mean([r is not None and r==1 for r in L])
        print(f" sigma={sig} w={w}: replay flagged in its session {fr:.2f} | live wrongly flagged in a session {fa:.3f}")
# carry-over variant: replay lasting k sessions with evidence carried (latent switches only at boundaries but prior = last posterior)
def multi(w,sig,k=6,trials=300):
    res=[]
    for _ in range(trials):
        lo=np.log(P0/(1-P0))
        for s in range(1,k+1):
            j=rng.uniform(0,J,per_sess); j2=rng.uniform(0,J,per_sess); d=w*j2+mu+sig*rng.normal(size=per_sess)
            lo+=np.sum(llr(d,j,w,sig)); lo=min(lo,np.log(P0/(1-P0)))
            if 1/(1+np.exp(-lo))<0.1: res.append(s);break
        else: res.append(None)
    return res
print("replay repeated over sessions, evidence carried:")
for sig in [0.3,0.45]:
    for w in [1.0,0.5]:
        r=multi(w,sig); ok=[x for x in r if x]
        print(f" sigma={sig} w={w}: detected within 6 sessions {len(ok)/len(r):.2f}; median sessions {np.median(ok) if ok else None}")
