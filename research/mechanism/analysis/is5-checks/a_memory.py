import numpy as np
rng=np.random.default_rng(0)
dk,nv,T=32,6,200000
H=4; beta=0.3; alphas=np.array([0.9,0.99,0.999,0.9999])
Wtrue=rng.normal(size=(nv,dk))/np.sqrt(dk)
M=np.zeros((H,nv,dk)); E=3.0
C=np.eye(dk)/dk  # E[kk^T] for unit random keys
Cvk=Wtrue@C
c=np.sum(beta/(1-alphas))
S_pred=Cvk@np.linalg.inv(C+np.eye(dk)/c)
errs=[];maxn=0
for t in range(T):
    k=rng.normal(size=dk);k/=np.linalg.norm(k)
    v=Wtrue@k+0.1*rng.normal(size=nv)
    e=np.clip(v-M.sum(0)@k,-E,E)
    M=alphas[:,None,None]*M+beta*e[None,:,None]*k[None,None,:]
    maxn=max(maxn,np.linalg.norm(M.sum(0)))
S=M.sum(0)
print("H*beta",H*beta,"rel err S vs ridge pred",np.linalg.norm(S-S_pred)/np.linalg.norm(S_pred))
print("rel err S vs Wtrue",np.linalg.norm(S-Wtrue)/np.linalg.norm(Wtrue))
print("head shares",[round(np.linalg.norm(M[h])/np.linalg.norm(S),3) for h in range(H)],"pred",np.round((1/(1-alphas))/np.sum(1/(1-alphas)),3))
print("max ||S||",round(maxn,2),"per-head bounds",[round(beta*E*np.sqrt(nv)/(1-a),1) for a in alphas])
# instability check
for b in [0.45,0.55]:
    M=np.zeros((H,nv,dk));ok=True
    for t in range(3000):
        k=rng.normal(size=dk);k/=np.linalg.norm(k);v=Wtrue@k
        e=v-M.sum(0)@k
        M=alphas[:,None,None]*M+b*e[None,:,None]*k[None,None,:]
        if not np.isfinite(M).all() or np.linalg.norm(M)>1e6: ok=False;break
    print("beta",b,"H*beta",H*b,"unclipped stable:",ok)
