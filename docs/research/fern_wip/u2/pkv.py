import sys; sys.argv=['x','1']
from ini3 import *
a='00bedea8'; T=bat.target(a); k0=ast.literal_eval(open(S+'/b5_00bedea8.txt').readline())
q='struct q4 { u8 r, g, b, a; };'; Q=[]
PK='__attribute__((packed))'
Q+=VTI[a]
Q+=['struct p4 { u32 v; } %s; struct resource_ref { p4 a, b; };'%PK,'struct p4 { u32 v; } %s; struct resource_ref { p4 a, b; resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; return *this; } };'%PK,'struct resource_ref { u32 a, b; resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; return *this; } } %s;'%PK,
'struct resource_ref { u32 a %s; u32 b %s; };'%(PK,PK),'struct resource_ref { u8 a[4]; u8 b[4]; };','struct resource_ref { u32 v[2]; } %s;'%PK,'struct resource_ref { u64 v; } %s;'%PK,'struct resource_ref { float a, b; } %s;'%PK,'struct p4 { u32 v; } %s; struct resource_ref { p4 v[2]; };'%PK,'struct resource_ref { u8 v[8]; resource_ref& operator=(const resource_ref& o) { __builtin_memcpy(v, o.v, 8); return *this; } };','struct resource_ref { u32 a, b; resource_ref& operator=(const resource_ref& o) { __builtin_memcpy(this, &o, 8); return *this; } } %s;'%PK,
'struct resource_ref { u32 a; u8 b, c, d, e; } %s;'%PK,'struct resource_ref { u8 a, b, c, d, e, f, g, h; };','struct resource_ref { u32 a : 32; u32 b : 32; } %s;'%PK,'struct resource_ref { u16 a, b, c, d; } %s;'%PK]
VTI[a]=Q
J=[(v,pv,ov,gg,lp) for v in range(len(Q)) for pv in (0,1) for ov in (0,1) for gg in range(6) for lp in (0,20)]
def g(z):
    n,(v,pv,ov,gg,lp)=z; k=list(k0); k[-1]=v
    for x,y in (('pv',pv),('ov',ov),('gg',gg),('lp',lp)): k[KN.index(x)]=y
    s=mkI(a)(k); r=compf('fn_'+a,n,s,['-O2'])
    if isinstance(r,str): return 9999,0,v,pv,ov,gg,lp
    d=bat.sc(T,r[1]); return d,len(r[1]),v,pv,ov,gg,lp
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(J)))
b={}
for r in R: b.setdefault(r[2],r)
for r in list(b.values())[:7]: print(r,Q[r[2]][:200])
v=list(b.values())[0]; k=list(k0); k[-1]=v[2]
for x,y in zip(('pv','ov','gg','lp'),v[3:]): k[KN.index(x)]=y
open(S+'/pkb.cpp','w').write(mkI(a)(k))
