import sys; C7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from fz import *; import fv
a='00c0bee0'; s0=open(C7[0]).read(); i=s0.index('struct resource_ref {'); j=s0.index('};',i)+2; T=bat.target(a); V={}
for bt in ('u8','bool'):
  for dt in ('u8','bool','u16','u32','u64','int'):
    for o in ((0,1,2,3,4),(3,0,1,2,4),(0,1,2,4,3),(1,2,0,3,4),(4,0,1,2,3)):
      m=['u32 a',bt+' b',bt+' c',dt+' d:1','vector float q']
      s=fv.vs_(m,o); t=re.sub(r' resource_ref\(\) \{\}.*?(?= resource_ref& operator)','',s); u=re.sub(r' resource_ref& operator=.*?return \*this; \}','',s)
      V[bt,dt,o,'o']=t; V[bt,dt,o,'s']=s; V[bt,dt,o,'c']=u
      w=t.replace('d = o.d;','d = (o.d != 0);'); V[bt,dt,o,'n']=w
for nm,x in (('bs','struct bt_ { u32 a; u8 b, c; u32 d:1; bt_& operator=(const bt_& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct resource_ref { bt_ x; vector float q; };'),('bsp','struct bt_ { u32 a; u8 b, c; u32 d:1; }; struct resource_ref { bt_ x; vector float q; };'),('v4','struct bt_ { u32 a; u8 b, c; u32 d:1; bt_& operator=(const bt_& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct v4_ { vector float q; }; struct resource_ref { bt_ x; v4_ q; };')): V[nm]=x
def g(z):
    n,(k,v)=z; r=compf('00bd4e7c',n,s0[:i]+v+s0[j:],['-O2']); return (9999,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k)
with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(V.items())))
R.sort(key=lambda r:r[0]); print(a,len(T),len(R),R[:9])
