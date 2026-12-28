import sys; C7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from fz import *; import fv
a='00c0bee0'; s0=open(C7[0]).read(); i=s0.index('struct resource_ref {'); j=s0.index('};',i)+2; T=bat.target(a); V={}
for bt in ('u8','bool'):
 for dt in ('u8','bool','u16','u32'):
  for pd in ('bool','u32','u8','int'):
   for q in ('vector float','const vector float&'):
    for body in ('a = a_; b = b_; c = c_; d = d_; q = q_;','d = d_; a = a_; b = b_; c = c_; q = q_;','a = a_; d = d_; b = b_; c = c_; q = q_;','b = b_; c = c_; d = d_; a = a_; q = q_;'):
     for ini in 'on':
      H='struct resource_ref { u32 a; %s b; %s c; %s d:1; vector float q; void set(u32 a_, %s b_, %s c_, %s d_, %s q_) { %s } resource_ref& operator=(const resource_ref& o) { set(o.a, o.b, o.c, o.d, o.q); return *this; }'%(bt,bt,dt,bt,bt,pd,q,body)
      V[bt,dt,pd,q[:3],body[:8],ini]=H+(' resource_ref() {} resource_ref(const resource_ref& o) { set(o.a, o.b, o.c, o.d, o.q); }' if ini=='n' else '')+' };'
K=list(V); import random; random.Random(1).shuffle(K); V={k:V[k] for k in K[:400]}
for nm,x in (('bs','struct bt_ { u32 a; u8 b, c; u32 d:1; bt_& operator=(const bt_& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct resource_ref { bt_ x; vector float q; };'),('bsp','struct bt_ { u32 a; u8 b, c; u32 d:1; }; struct resource_ref { bt_ x; vector float q; };'),('v4','struct bt_ { u32 a; u8 b, c; u32 d:1; bt_& operator=(const bt_& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct v4_ { vector float q; }; struct resource_ref { bt_ x; v4_ q; };')): V[nm]=x
def g(z):
    n,(k,v)=z; r=compf('00bd4e7c',n,s0[:i]+v+s0[j:],['-O2']); return (9999,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k)
with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(V.items())))
R.sort(key=lambda r:r[0]); print(a,len(T),len(R),R[:9])
