import numpy as np
rng=np.random.default_rng(3)
g=1-1/600; leak=2e-5; intake=1.5e-3; p=2
D=lambda d: d**p/p
def step(d,s,a):
    s2 = (1 if rng.random()<0.9 else s) if a==1 else (s if rng.random()<0.97 else 0)
    d2=np.clip(d+leak-intake*s2,0,1); return d2,s2
sp=lambda x: np.log1p(np.exp(x)); sg=lambda x:1/(1+np.exp(-x))
# W(d,s) = c*D(d) + d^(p-1) * softplus(u0 + u1*s): >=0 everywhere, s-term may have either sign, vanishes with d
th=np.array([0.0,0.0,0.0])  # [c_raw, u0, u1]
def W(d,s): return sp(th[0])*D(d)+d**(p-1)*sp(th[1]+th[2]*s)
def gradW(d,s): 
    h=th[1]+th[2]*s
    return np.array([sg(th[0])*D(d), d**(p-1)*sg(h), d**(p-1)*sg(h)*s])
def V(d,s): return D(d)-((1-g)/g)*W(d,s)
def Q(d,s,a,n):
    acc=0
    for _ in range(n):
        d2,s2=step(d,s,a); acc+=(D(d)-D(d2))+g*V(d2,s2)
    return acc/n
lr=0.3; d=rng.uniform(0,0.6); s=0; z=np.zeros(3)
for t in range(600000):
    if t%3000==0: d=rng.uniform(0,0.6); s=0; z[:]=0
    a=rng.integers(2)
    d2,s2=step(d,s,a)
    delta=D(d2)+g*W(d2,s2)-W(d,s)
    z=0.99*g*z+gradW(d,s); th+=lr*delta*z
    d,s=d2,s2
print("c,u0,u1:",round(float(sp(th[0])),3),round(float(th[1]),3),round(float(th[2]),3))
rng2=np.random.default_rng(9)
for dd in [0.0,0.05,0.3]:
    print(f"delta_b={dd}: dQ(seek-other) at s=0 = {Q(dd,0,1,6000)-Q(dd,0,0,6000):.3e}")
