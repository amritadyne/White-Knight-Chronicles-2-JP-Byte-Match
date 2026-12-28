import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00f2d330'; s=open(S+'/f2_%s.cpp'%a).read(); i=s.index('extern "C" hkBool fn_'); H=s[:i]; J=[]
h2=H.replace('const hkpCdBody* parent; };','const hkpCdBody* parent; const struct hkpCollidable* root() const { const hkpCdBody* r = this; while (r->parent) { r = r->parent; } return reinterpret_cast<const hkpCollidable*>(r); } };')
P='extern "C" hkBool fn_%s(const hkpGroupCollisionFilter* t, const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& c, u32 key) { %%s }\n'%a
B=['u32 i = c.getCollisionFilterInfo(key); return t->isCollisionEnabled(a.root()->filterInfo, i);','u32 i = c.getCollisionFilterInfo(key); const hkpCollidable* r = a.root(); return t->isCollisionEnabled(r->filterInfo, i);','u32 i = c.getCollisionFilterInfo(key); const hkpCollidable& r = *a.root(); return t->isCollisionEnabled(r.filterInfo, i);','return t->isCollisionEnabled(a.root()->filterInfo, c.getCollisionFilterInfo(key));','u32 i = c.getCollisionFilterInfo(key); const hkpCdBody* r = &a; for (; r->parent; r = r->parent) ; return t->isCollisionEnabled(((const hkpCollidable*)r)->filterInfo, i);','u32 i = c.getCollisionFilterInfo(key); const hkpCdBody* r = &a; do { if (!r->parent) break; r = r->parent; } while (1); return t->isCollisionEnabled(((const hkpCollidable*)r)->filterInfo, i);','u32 i = c.getCollisionFilterInfo(key); const hkpCdBody* r = &a; const hkpCdBody* p = r->parent; while (p) { r = p; p = p->parent; } return t->isCollisionEnabled(((const hkpCollidable*)r)->filterInfo, i);']
for b in B:
  for st in (0,1,2):
    g=h2
    if st==1: g=g.replace('u32 f = 0;','u32 f; f = 0;')
    if st==2: g=g.replace('bool() const { return v != 0; } };','bool() const { return v != 0; } };\n// root',1).replace('u32 filterInfo; }; struct hkpWorldRay','u32 filterInfo; u32 fi() const { return filterInfo; } }; struct hkpWorldRay')
    for n in (0,1,2,3,5,9,832,957):
      J.append((('typedef int '+','.join('pd%d'%q for q in range(n))+';\n' if n else '')+g+P%b)) ; J[-1]=(J[-1],(b[:60],st,n))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
