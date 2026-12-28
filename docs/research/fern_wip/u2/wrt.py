import sys; HR9=sys.argv[1:]; sys.argv=['x','1']
from swd import *; from wrl import *
s0=open(HR9[1]).read(); T=bat.target(HR9[0]); fn=HR9[2] if len(HR9)>2 else '00bd4e7c'
J=[(n,d) for n in AXW for d in AXW[n]]; import itertools
def g(j):
    s=layer(s0,*j); 
    if s is None: return j,'none'
    r=compf(fn,J.index(j),s,['-O2']); 
    if r!='x' and bat.sc(T,r[1])==0: open(S+'/fam_%s_000.cpp'%HR9[0],'w').write(s)
    return j,(ERR[-1][-160:] if r=='x' else (bat.sc(T,r[1]),len(r[1])))
with ThreadPoolExecutor(4) as ex:
    R=[z for z in ex.map(g,J) if isinstance(z[1],tuple)]; b=min(z[1][0] for z in R); print(HR9[0],[z for z in R if z[1][0]==b][:6], len(R))
