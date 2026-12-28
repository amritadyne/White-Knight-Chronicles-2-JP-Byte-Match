import sys; sys.argv=['x','1']
from ini3 import *
a='00bee29c'; T=bat.target(a); k0=ast.literal_eval(open(S+'/b5_00bee29c.txt').readline())
q='struct q4 { u8 r, g, b, a; };'; Q=[]
PK='__attribute__((packed))'

for u in ('struct u4 { u32 v; } %s;'%PK,'typedef u32 u4 __attribute__((aligned(1)));'):
    for c in itertools.product(('u4','u32'),repeat=3): Q.append(u+' struct resource_ref { %s a; %s b; %s c; };'%c)
VTI[a]=Q
J=[(v,pv,ov,gg,lp) for v in range(len(Q)) for pv in (0,1) for ov in (0,1) for gg in (0,)  for lp in (0,)]
def g(z):
    n,(v,pv,ov,gg,lp)=z; k=list(k0); k[-1]=v
    for x,y in (('pv',pv),('ov',ov),('gg',gg),('lp',lp)): k[KN.index(x)]=y
    s=mkI(a)(k); r=compf('fn_'+a,n,s,['-O2'])
    if isinstance(r,str): return 9999,0,v,pv,ov,gg,lp
    d=bat.sc(T,r[1]); return d,len(r[1]),v,pv,ov,gg,lp
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(J)))
b={}
for r in R: b.setdefault(r[2],r)
for r in list(b.values())[:14]: print(r,Q[r[2]][:200])
v=list(b.values())[0]; k=list(k0); k[-1]=v[2]
for x,y in zip(('pv','ov','gg','lp'),v[3:]): k[KN.index(x)]=y
open(S+'/pkc.cpp','w').write(mkI(a)(k))
