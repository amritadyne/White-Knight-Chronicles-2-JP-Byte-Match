# chain.py ADDR FORM FORM...: best score after each form in turn (all variants, top 40 kept); -p prints the best
import sys; sys.path.insert(0,'tools')
from beam import *
P._worker_init(); import beam; beam._W.update(P._W)
A=int(sys.argv[1],16); _,vs=beam._lifted(A); cur=[tuple(v[1:4]) for v in vs]
for form in [f for f in sys.argv[2:] if f!='-p']:
    fn=getattr(F,form,None) or getattr(P,form,None) or getattr(beam.L if hasattr(beam,'L') else F,form); nxt=[]
    for d,c,k in cur: nxt+=beam._apply(fn,d,c,k,A)
    T={str(i):file_text([],x[2],[(A,x[0],x[1])]) for i,x in enumerate(nxt)}
    res=compile_texts(T,{k:P.flags_at(A) for k in T}); sc=[]
    for k in T:
        if not isinstance(res[k],str): sc.append((beam._score((k,res[k],A))[1][0],int(k)))
        else: err=res[k]
    sc.sort(); print(form,len(nxt),sc[:5], err[-200:] if not sc and nxt else ''); cur=[nxt[i] for _,i in sc[:40]]
if '-p' in sys.argv: print('\n'.join(cur[0][0]),cur[0][1])
