# vs.py LIST: score all raw lift versions of each function, best first
import sys; sys.path.insert(0,'tools'); from beam import *; import beam
P._worker_init(); beam._W.update(P._W); L=[int(x[:8],16) for x in open(sys.argv[1])]; n=0
for i in range(0,len(L),40):
    T={}; N={}
    for a in L[i:i+40]:
        for j,v in enumerate(beam._lifted(a)[1]): T[f'{a} {j}']=file_text([],v[3],[(a,v[1],v[2])]); N[f'{a} {j}']=v[0]
    r=compile_texts(T,{k:P.flags_at(int(k.split()[0])) for k in T}); B={}
    for k,x in r.items():
        a=int(k.split()[0]); s=(9e8,N[k]) if isinstance(x,str) else (beam._score((k,x,a))[1][0],N[k]); B[a]=min(B.get(a,(9e9,'')),s)
    for a in L[i:i+40]: print('%08x'%a,*B.get(a,('nolift',''))); n+=B.get(a,(1,))[0]==0
print('match',n)
