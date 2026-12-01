import numpy as np
def run(beta,alphas,T=100000,dk=32,nv=6,seed=0,noise=0.1):
    rng=np.random.default_rng(seed)
    W=rng.normal(size=(nv,dk))/np.sqrt(dk)
    H=len(alphas);M=np.zeros((H,nv,dk));al=np.array(alphas)
    for t in range(T):
        k=rng.normal(size=dk);k/=np.linalg.norm(k)
        v=W@k+noise*rng.normal(size=nv)
        e=np.clip(v-M.sum(0)@k,-3,3)
        M=al[:,None,None]*M+beta*e[None,:,None]*k[None,None,:]
    # read error on fresh keys
    K=rng.normal(size=(2000,dk));K/=np.linalg.norm(K,axis=1,keepdims=True)
    S=M.sum(0)
    return np.sqrt(np.mean(np.sum((K@S.T-K@W.T)**2,1)))/np.sqrt(np.mean(np.sum((K@W.T)**2,1)))
for beta in [0.3,0.1,0.03,0.01]:
    print("beta",beta,"H=4 rel read err",round(run(beta,[0.9,0.99,0.999,0.9999]),3),"| slow-only",round(run(beta,[0.9999]),3),"| fast-only",round(run(beta,[0.9]),3))
