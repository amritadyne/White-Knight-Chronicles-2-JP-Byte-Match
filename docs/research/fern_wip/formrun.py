# formrun.py FORM LIST OUT.pkl: one form over a list; exact ones to the pickle, best scores printed
import sys,pickle,multiprocessing as mp; sys.path.insert(0,'tools')
from beam import *
import beam
def init(): P._worker_init(); beam._W.update(P._W)
def one(A):
    form=sys.argv[1]; best=None
    try: _,vs=beam._lifted(A)
    except Exception as e: return A,None
    for v in vs[:2]:
        for f in form.split('+'):
            try: r=beam._apply(getattr(F,f,None) or getattr(P,f),v[1],v[2],v[3],A)
            except Exception as e: print('%08x'%A,repr(e)[:80]); continue
            if not r: continue
            T={f'{A:08x}_{i}':file_text([],x[2],[(A,x[0],x[1])]) for i,x in enumerate(r)}
            res=compile_texts(T,{k:P.flags_at(A) for k in T})
            for i,x in enumerate(r):
                k=f'{A:08x}_{i}'
                if isinstance(res[k],str): 
                    if best is None: best=(9999,re.findall('error: .*',res[k])[:1],None)
                    continue
                s=beam._score((k,res[k],A))[1]
                sc=0 if s[1] else max(1,s[0])
                if best is None or sc<best[0]: best=(sc,s,(x[0],x[1],x[2]))
                if sc==0: return A,best
    return A,best
if __name__=='__main__':
    L=[int(x.split()[0],16) for x in open(sys.argv[2])]; out={}
    with mp.Pool(4,init) as p:
        for A,b in p.imap(one,L):
            if b and b[0]==0: out[A]=b[2]
            if b and b[0]: print('%08x'%A,b[0],str(b[1])[:60])
            if b is None: print('%08x'%A,'-')
    pickle.dump(out,open(sys.argv[3],'wb')); print(len(out),'match of',len(L))
