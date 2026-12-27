# rj.rand(addr, opts, gen, secs, start): random joint sampling around the best of some keys
import json,os,random,time,bat
from fx import *
def rand(a,o,g,T,keys,base=None,seed=1):
    random.seed(seed); cur=dict(base or {k:v[0] for k,v in o.items()}); t=time.time(); best=None; Q=[]; seen=set()
    while time.time()-t<T:
        B=[]
        while len(B)<200:
            c=dict(cur)
            for k in random.sample(keys,random.choice((1,1,1,2,2,3,random.randint(2,len(keys)))) if best is not None or base else random.randint(2,len(keys))): c[k]=random.choice(o[k])
            B.append(c)
        r,D=bat.score(a,[g(c)+'\n// as ._Z1f 0' for c in B]); Q+=[x for x in r]; i=min(range(len(B)),key=lambda j:r[j])
        if best is None or r[i]<best: best=r[i]; print(best,{k:o[k].index(B[i][k]) for k in keys}); D0=D[i]; cur=B[i]; json.dump(cur,open(os.environ['S']+'/keep/rj_%s.json'%a,'w')); open(os.environ['S']+'/keep/rj_%s.cpp'%a,'w').write(g(cur)+'\n// as ._Z1f 0')
        elif r[i]==best: cur=B[i]
        if best==0: F.clear(); add(a,g(B[i])); sys.argv=sys.argv[:1]; run(100); return
    import collections; print('hist',sorted(collections.Counter(Q).items())[:6],sum(x>=999 for x in Q),len(Q)); bat.show(a,D0,900)

def go(a,H,B,o,T,seed=0):
    "o: {letter or word: [variants]}, @{key} in H/B; prints errors of the first variant, then samples"
    import ce,re
    def sub(x,c):
        for _ in range(9):
            y=re.sub(r'@\{(\w+)\}',lambda m:c[m[1]],x)
            if y==x: break
            x=y
        return x
    from h0 import H0
    g=lambda c: H0+'\n'+sub(H+'\n'+B,c)
    ce.err(g({k:v[0] for k,v in o.items()}),a); ks=[k for k in o if len(o[k])>1]
    if len(ks)<2: o['_1']=['','']; o['_2']=['','']; ks+=['_1','_2']
    b=None; f=os.environ['S']+'/keep/rj_%s.json'%a
    if os.path.exists(f): b={k:v[0] for k,v in o.items()}; b.update({k:v for k,v in json.load(open(f)).items() if v in o.get(k,[])})
    rand(a,o,g,T,ks,b,seed=seed or int(time.time()))
