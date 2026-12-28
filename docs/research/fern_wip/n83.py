from n80 import *
import random,time; TL=int(os.environ.get("TL","85"))
def mk(o,hp,sty):
    s=['%s%s = 0;'%('v->' if k>=4 else '','xyzw'[k%4]) for k in o]; s.insert(hp,'unsigned long long h = (u32)this; V* v = (V*)(u32)h;')
    i=min(j for j,k in enumerate(o) if k>=4)
    if hp>i: return None
    return W+'struct V { int x, y, z, w; ~V() { %s } };'%' '.join(s)+'\nstruct Bs { virtual ~Bs() { fn_00085244(this); } static void operator delete(void* p) { fn_00085244(p); } };\nstruct Cl : Bs { u32 q[9]; V a, b, c, d, e, f; virtual ~Cl(); };\nCl::~Cl() { }\n'
pool=ThreadPool(2); seen={}; t0=time.time(); random.seed(int(os.environ.get("SEED","5"))); cnt=0
def ev(L):
    global cnt
    J=[]
    for o,h in L:
        if (o,h) in seen: continue
        x=mk(o,h,0)
        if x is None: seen[(o,h)]=9999; continue
        seen[(o,h)]=None; J.append((x,(o,h,'-fno-exceptions')))
    for r in pool.map(g,[(k,j) for k,j in enumerate(J)]): seen[r[1][:2]]=r[0]
best=[]
while time.time()-t0<TL:
    c=(tuple(random.sample(range(8),8)),0) if random.random()<.6 or not best else best[0][1]
    ev([c]); cur=seen[c]
    while time.time()-t0<TL:
        N=[]
        o,h=c
        for i in range(8):
            for j in range(8):
                if i!=j:
                    l=list(o); l.insert(j,l.pop(i)); N.append((tuple(l),h))
        N+=[(o,k) for k in range(0,8)]; N=random.sample(N,24); ev(N)
        b=min(N,key=lambda n:seen[n])
        if seen[b]<cur: cur=seen[b]; c=b
        else: break
    best=sorted(set(best+[(cur,c)]))[:5]
print(len(seen),*best,sep='\n'); open(S+'/bea_%s.cpp'%os.environ.get("SEED","5")+'','w').write(mk(*best[0][1],0))
