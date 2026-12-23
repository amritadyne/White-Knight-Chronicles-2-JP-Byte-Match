# rank.py LIST OUT: best first score of each function's lifts; "addr size score name"
import sys; sys.path.insert(0,'tools'); from beam import *
import beam,multiprocessing
def part(L):
    P._worker_init(); beam._W.update(P._W)
    T={};I={}
    for a in L:
        for i,v in enumerate(beam._lifted(a)[1][:2]):
            T[f'{a:08x}_{i}']=file_text([],v[3],[(a,v[1],v[2])])
    res=compile_texts(T,{k:P.flags_at(int(k[:8],16)) for k in T}) if T else {}
    b={}
    for k,r in res.items():
        if not isinstance(r,str):
            s=beam._score((k,r,int(k[:8],16)))[1]
            if s: b[int(k[:8],16)]=min(b.get(int(k[:8],16),1<<30),s[0])
    return [(a,b.get(a,-1)) for a in L]
if __name__=='__main__':
    F_=load_functions(); L=[int(l[:8],16) for l in open(sys.argv[1])]; L=[a for a in L if F_[a]<=int(sys.argv[3])]
    ch=[L[i:i+100] for i in range(0,len(L),100)]
    with multiprocessing.get_context('fork').Pool(int(sys.argv[4])) as p, open(sys.argv[2],'w') as f:
        for r in p.imap_unordered(part,ch):
            for a,s in r: f.write(f'{a:08x} {F_[a]} {s}\n')
            f.flush()
