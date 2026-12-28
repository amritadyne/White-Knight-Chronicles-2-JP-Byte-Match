import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e6c6a8'; s=open('src/game/hkpCachingShapePhantom_cast.cpp').read(); i=s.index('extern "C" void fn_00e6b100('); H=s[:i]; J=[]
H=H.replace('hkpCollidable collidable; int z[8]; hkTransform tr;','hkpCollidable collidable; int z[8]; hkTransform tr;')
body='''extern "C" void fn_00e6c6a8(Phantom* t, const hkTransform& T0, const hkpLinearCastInput& input, Coll& cast, Coll* start) {
  @A
  hkAabb aabb;
  hkVector4 path;
  { float half = t->world->in->tol() * 0.5f; (&t->collidable)->shape->getAabb(tr, half + input.start, aabb);
    path.setSub4(input.to, T0.c[3]);
    hkVector4 zero; zero.setZero4(); hkVector4 mn; mn.setMin4(path, zero); hkVector4 mx; mx.setMax4(path, zero);
    aabb.lo.add4(mn); aabb.hi.add4(mx); }
  fn_00e02198(t, aabb);
  hkpLinearCastCollisionInput lin;
  const hkpProcessInput& in = *t->world->in; static_cast<hkpCollisionInput&>(lin) = in; lin.config = in.config; lin.setPathAndTolerance(path, input.start); lin.maxPen = input.maxPen;
  hkArray<Det>& det = t->det; @B
}
'''
print(re.search(r'struct hkTransform.*',s)[0][:300]); print(re.search(r'struct hkVector4.*',s)[0][:300])
for A in ('hkTransform& tr = t->tr; tr = T0;','hkTransform& tr = t->tr; tr.c[0] = T0.c[0]; tr.c[1] = T0.c[1]; tr.c[2] = T0.c[2]; tr.c[3] = T0.c[3];','hkTransform& tr = t->tr; for (int i = 0; i < 4; i++) tr.c[i] = T0.c[i];'):
 for B in ('for (int i = det.n - 1; i >= 0; i--) { Det& d = det[i]; d.agent->linearCast(t->collidable, *d.c, lin, cast, start); }','const int n = det.n; for (int i = 0; i < n; i++) { Det& d = det[n - 1 - i]; d.agent->linearCast(t->collidable, *d.c, lin, cast, start); }'):
  J.append((H+body.replace('@A',A).replace('@B',B),(A[-30:],B[:20])))
sy='fn_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
