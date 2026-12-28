import sys; C7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from fz import *; import fv
a='00c0bee0'; s0=open(C7[0]).read(); i=s0.index('struct resource_ref {'); j=s0.index('};',i)+2; T=bat.target(a); V={}
for at in ('u32','void*','float','int'):
  for tp in ('u8 b; u8 c; u32 d:1','u8 b; u8 c; u16 d:1','u8 b; u8 c; bool d:1','u8 b; u8 c; bool d','bool b; bool c; bool d:1','u8 b; u8 c; u32 d:1; u32 e:15','u8 b; u8 c; u16 d:1; u16 e:15','u8 b; u8 c; u8 d:1; u8 e:7','u32 b:8; u32 c:8; u32 d:1','u8 b; u8 c; u64 d:1','s8 b; s8 c; u32 d:1'):
    for vt in ('vector float','v4_'):
      m=[at+' a']+tp.split('; ')+[vt+' q']
      n=[x.split()[-1].split(':')[0] for x in m]
      if at=='float': pass
      for ini in 'oscp':
        s=fv.vs_(m); P='struct v4_ { vector float q; v4_() {} v4_(const v4_& o) { q = o.q; } v4_& operator=(const v4_& o) { q = o.q; return *this; } };\n'
        if ini=='o': s=re.sub(r' resource_ref\(\) \{\}.*?(?= resource_ref& operator)','',s)
        if ini=='c': s=re.sub(r' resource_ref& operator=.*?return \*this; \}','',s)
        if ini=='p': s='struct resource_ref { '+' '.join(x+';' for x in m)+' };'
        V[at,tp,vt,ini]=P+s
for nm,x in (('bs','struct bt_ { u32 a; u8 b, c; u32 d:1; bt_& operator=(const bt_& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct resource_ref { bt_ x; vector float q; };'),('bsp','struct bt_ { u32 a; u8 b, c; u32 d:1; }; struct resource_ref { bt_ x; vector float q; };'),('v4','struct bt_ { u32 a; u8 b, c; u32 d:1; bt_& operator=(const bt_& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct v4_ { vector float q; }; struct resource_ref { bt_ x; v4_ q; };')): V[nm]=x
def g(z):
    n,(k,v)=z; r=compf('00bd4e7c',n,s0[:i]+v+s0[j:],['-O2']); return (9999,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k)
with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(V.items())))
R.sort(key=lambda r:r[0]); print(a,len(T),len(R),R[:9])
