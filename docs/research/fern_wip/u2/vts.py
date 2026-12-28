# vts.py ADDR FILE FN: value struct layouts tried on one draft
import sys; A7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from fz import *; import fv
a=A7[0]; s0=open(A7[1]).read(); i=s0.index('struct resource_ref {'); 
j0=s0.rfind('struct pr_',0,i); i0=j0 if j0>=0 and i-j0<60 else i
j=s0.index('};',i)+2; T=bat.target(a); V={}
S6=['u32','float','u8','void*','u16']
def pl(m): return 'struct resource_ref { '+' '.join(x+';' for x in m)+' };'
if a=='00c08d30':
    for pos in range(6):
        for t in ('u8','bool','u16','float','void*'):
            m=['u32 m%d'%q for q in range(6)]; m[pos]='%s m%d'%(t,pos); V['p%d%s'%(pos,t)]=pl(m); V['c%d%s'%(pos,t)]=fv.vs_(m)
    for x in ('u8 a[24]','u32 a[5]; u8 b[4]','float v[4]; u32 a; u8 b','u8 b[4]; u32 a[5]','float a[6]','u64 a[3]','u32 a[6]','u64 a[2]; u32 b; u8 c','u64 a[2]; u32 b,c','u32 x[4]; u64 c','char* s; u32 a[4]; u8 b'): V[x]='struct resource_ref { %s; };'%x
    for x,y in (('u32 a, b, c, d','q4 v; u32 e, f'),('u32 a, b, c, d','q4 v; u32 e; u8 f'),('u8 a[16]','q4 v; u32 e, f'),('u32 a, b, c, d','q4 v; u32 e; u16 f'),('u32 a, b','q4 v, w, x'),('u32 a, b; u8 c','q4 v, w'),('float a,b,c,d','q4 v; u32 e, f')): V[x+'|'+y]='struct q4 { %s; }; struct resource_ref { %s; };'%(x,y)
def g(z):
    n,(k,v)=z; r=compf(A7[2] if len(A7)>2 else '00bd4e7c',n,s0[:i0]+v+s0[j:],['-O2']); return (9999,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k)
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(V.items())),key=str)
R.sort(key=lambda r:r[0]); print(a,len(T),len(R),R[:9])
