import sys; sys.argv=['x','1']
from ini3 import *
a='00bedea8'; T=bat.target(a); k0=ast.literal_eval(open(S+'/b5_00bedea8.txt').readline())
q='struct q4 { u8 r, g, b, a; };'; Q=[]
PK='__attribute__((packed))'

UN=['union u4 { u32 v; u8 c[4]; } %s;'%PK,'union u4 { u32 v; u8 c[4]; };','struct u4 { union { u32 v; u8 c[4]; }; } %s;'%PK,'struct c4 { u8 r, g, b, a; }; union u4 { u32 v; c4 c; } %s;'%PK,'struct u4 { u32 v; u4() {} u4(u32 x) { v = x; } } %s;'%PK,'struct u4 { float v; } %s;'%PK,'struct u4 { u32 v; u4& operator=(const u4& o) { v = o.v; return *this; } } %s;'%PK,'struct u4 { u8 c[4]; };','struct u4 { u8 r, g, b, a; };','struct u4 { u32 r : 8; u32 g : 8; u32 b : 8; u32 a : 8; } %s;'%PK,'typedef u32 u4 __attribute__((aligned(1)));','struct u4 { u8 c[4]; operator u32&() { return *(u32*)c; } u4& operator=(const u4& o) { *(u32*)c = *(const u32*)o.c; return *this; } };','struct u4 { u8 c[4]; u4& operator=(const u4& o) { __builtin_memcpy(c, o.c, 4); return *this; } };']
for u in UN:
    for e in ('u4 a, b;','u4 a, b; resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; return *this; }','u4 v[2];','u4 a; u32 b;','u32 a; u4 b;','u4 a, b; resource_ref& operator=(const resource_ref& o) { __builtin_memcpy(this, &o, 8); return *this; }'):
        for z in ('',' '+PK): Q.append(u+' struct resource_ref { '+e+' }'+z+';')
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
open(S+'/pkb.cpp','w').write(mkI(a)(k))
