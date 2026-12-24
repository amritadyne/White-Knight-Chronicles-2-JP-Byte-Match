# coordinate descent over named alternatives. alt(addr, sig, build(dict)->src, {name:[alts]}, rounds)
import os,sys,re,random,itertools
from concurrent.futures import ProcessPoolExecutor
import sweep, mab
S=os.environ['S']
def _w(a):
    return a[0], sweep.one(a[1])[0]
def alt(addr,sig,build,opts,rounds=3,pairs=0,flags=['-O3'],restarts=1,seed=1):
    sweep.flags(flags); random.seed(seed)
    cache={}; best=None
    def ev(ds,ex):
        ks=[]; js=[]
        for d in ds:
            k=tuple(sorted(d.items()))
            if k in cache: continue
            cache[k]=999
            mab.F.clear(); mab.C(addr,sig,build({n:opts[n][i] for n,i in d.items()}))
            l,s=mab.F[addr][0]; js.append((k,(addr,900+len(cache)%4000,l,s)))
        for k,r in ex.map(_w,js,chunksize=4): cache[k]=r
        return [(cache[tuple(sorted(d.items()))],d) for d in ds]
    with ProcessPoolExecutor(4) as ex:
        for rs in range(restarts):
            cur={n:0 if rs==0 else random.randrange(len(o)) for n,o in opts.items()}
            cs=ev([cur],ex)[0][0]
            for r in range(rounds):
                ds=[dict(cur,**{n:i}) for n,o in opts.items() for i in range(len(o)) if i!=cur[n]]
                for _ in range(pairs):
                    d=dict(cur)
                    for n in random.sample(list(opts),min(len(opts),random.choice((2,2,3,4)))): d[n]=random.randrange(len(opts[n]))
                    ds.append(d)
                rr=sorted(ev(ds,ex),key=lambda x:x[0])
                if r==0 and rs==0:
                    print('singles',[(sc,[n+str(i) for n,i in d.items() if i!=cur[n]]) for sc,d in rr[:10]])
                if not rr or rr[0][0]>cs or (rr[0][0]==cs and not pairs): break
                cs,cur=rr[0]
                if cs==0: break
            print('rs',rs,cs,{n:i for n,i in cur.items() if i})
            if best is None or cs<best[0]: best=(cs,cur)
            if cs==0: break
    mab.F.clear(); src=build({n:opts[n][i] for n,i in best[1].items()}); mab.C(addr,sig,src)
    l,s=mab.F[addr][0]; open(S+'/alt_%s.cpp'%addr,'w').write(s)
    if best[0]==0: open(S+'/hkok/%s.cpp'%addr,'w').write(s); print('KEPT',addr)
    return best
