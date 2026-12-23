# near.py LIST OUT.pkl FORM[,FORM] ...: each group of forms applied in turn (one level per argument) to the best saved states
import os,sys,glob,pickle,time; sys.path.insert(0,'tools')
from beam import *
import beam, multiprocessing
def load():
    best={}
    for f in glob.glob('build/beam/*.near'):
        try: d=pickle.load(open(f,'rb'))
        except Exception: continue
        for a,(s,st) in d.items():
            if a not in best or s<best[a][0]: best[a]=(s,st)
    return best
def fnof(n): return getattr(F,n,None) or getattr(P,n,None) or getattr(beam.L if hasattr(beam,'L') else F,n)
def one(t):
    a,(s,(trail,d,c,k)),levels=t; cur=[(s,trail,d,c,k)]; best=(s,trail,d,c,k)
    for forms in levels:
        nxt=[]; seen=set()
        for _,tr,d,c,k in cur:
            for n in forms:
                try: r=beam._apply(fnof(n),d,c,k,a)[:1500 if n=='any_moves' else 90]
                except Exception: continue
                for x in r:
                    if x[1] not in seen or 1:
                        key=(''.join(x[0]),x[1])
                        if key not in seen: seen.add(key); nxt.append((tr+' '+n,*x))
        if not nxt: break
        res=compile_texts({str(i):file_text([],x[3],[(a,x[1],x[2])]) for i,x in enumerate(nxt)},{str(i):P.flags_at(a) for i in range(len(nxt))},1) if False else compile_texts({str(i):file_text([],x[3],[(a,x[1],x[2])]) for i,x in enumerate(nxt)},{str(i):P.flags_at(a) for i in range(len(nxt))})
        sc=[(beam._score((str(i),res[str(i)],a))[1][0],i) for i in range(len(nxt)) if not isinstance(res[str(i)],str)]
        sc.sort(); cur=[(v,*nxt[i]) for v,i in sc[:int(os.environ.get('W','12'))]]
        if cur and cur[0][0]<best[0]: best=cur[0]
        if best[0]==0: break
    return a,s,best
if __name__=='__main__':
    L=[int(l[:8],16) for l in open(sys.argv[1])]; b=load(); lv=[x.split(',') for x in sys.argv[3:]]
    P._worker_init(); beam._W.update(P._W); out={}; g=0
    for a in L:
        if a not in b: continue
        a,s,x=one((a,b[a],lv))
        if x[0]<s: g+=1; print('%08x %d -> %d [%s]'%(a,s,x[0],x[1]),flush=True); out[a]=x; pickle.dump(out,open(sys.argv[2],'wb'))
    pickle.dump(out,open(sys.argv[2],'wb')); print(len(L),'better',g,'match',sum(x[0]==0 for x in out.values()))
