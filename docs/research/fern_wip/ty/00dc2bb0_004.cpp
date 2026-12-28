// flags: -O3 -fno-strict-aliasing -fno-exceptions
// hkpMultiSphereAgent::getClosestPoints. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include <altivec.h>
struct hkVector4 { vector float v; };
struct hkTransform { hkVector4 c0, c1, c2, t; hkTransform() {} hkVector4& col(int i) { return (&c0)[i]; } const hkVector4& col(int i) const { return (&c0)[i]; } hkTransform(const hkTransform& o) { hkVector4* d = &c0; const hkVector4* s = &o.c0; hkVector4 x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } };
struct hkSweptTransform { hkVector4 c0, c1; hkVector4 r0, r1; hkVector4 com; };
struct hkMotionState { hkTransform transform; hkSweptTransform swept; hkVector4 deltaAngle; float objectRadius; float linearDamping; float angularDamping; u8 a, b, c; };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { virtual ~hkReferencedObject() {} virtual void stats(void*, const void*) const; u16 size, count; };
struct hkpShape : hkReferencedObject { u32 user; int type; virtual ~hkpShape() {} };
struct hkpSphereRepShape : hkpShape { virtual ~hkpSphereRepShape() {} };
struct hkpConvexShape : hkpSphereRepShape { virtual ~hkpConvexShape() {} };
struct hkpSphereShape : hkpConvexShape { float radius; u32 pad[3]; hkpSphereShape(float r); virtual ~hkpSphereShape() {} } __attribute__((aligned(16)));
struct hkpMultiSphereShape : hkpShape { float radius; int n; int z[2]; hkVector4 spheres[8]; };
struct hkpCdBody { const hkpShape* shape; u32 key; const hkMotionState* motion; const hkpCdBody* parent;
  hkpCdBody(const hkpCdBody* p, const hkMotionState* m) : motion(m), parent(p) {}
  void setShape(const hkpShape* s, u32 k) { shape = s; key = k; } };
struct hkBool { char v; operator bool() const { return v != 0; } };
struct hkpCdBodyPairCollector { void* vt; hkBool earlyOut; hkBool getEarlyOut() const { return earlyOut; } };
struct hkpCdPointCollector; struct hkpCollisionInput;
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct hkpCollisionAgent { virtual ~hkpCollisionAgent(); virtual void v2(); virtual void v3();
  virtual void getPenetrations(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdBodyPairCollector&);
  virtual void getClosestPoints(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&);
  virtual void w24(); virtual void linearCast(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&); int ref; void* mgr; };
struct KeyAgentPair { u32 key; hkpCollisionAgent* agent; };
struct hkpMultiSphereAgent : hkpCollisionAgent { hkArray<KeyAgentPair> agents; };
static inline void setTransformedPos(hkVector4& o, const hkTransform& m, const hkVector4& t, const hkVector4& p) {
  vector float x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); vector float zero = (vector float){0.0f, 0.0f, 0.0f, 0.0f};
  x = vec_madd(x, m.col(0).v, zero); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o.v = vec_add(t.v, z); }
static inline void rot(vector float& o, const hkTransform& m, const hkVector4& p) { vector float x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); vector float zero = (vector float){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zero); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o = z; }
extern "C" void fn_00dc2bb0(hkpMultiSphereAgent* t, const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, hkpCdPointCollector& o) {
  const hkpMultiSphereShape* s = static_cast<const hkpMultiSphereShape*>(a.shape);
  hkMotionState ms(*a.motion);
  hkpSphereShape sphere(0.0f);
  hkArray<KeyAgentPair>& ar = t->agents; KeyAgentPair* e = &ar[0]; hkpCdBody n(&a, &ms);
  for (int i = ar.n - 1; i >= 0; i--) {
    const hkVector4& p = s->spheres[e->key];
    vector float d; rot(d, ms.transform, p); ms.transform.t.v = vec_add(a.motion->transform.t.v, d); ms.swept.c0.v = vec_add(a.motion->swept.c0.v, d); ms.swept.c1.v = vec_add(a.motion->swept.c1.v, d);
    sphere.radius = ((const float*)&p)[3];
    n.setShape(&sphere, i);
    e->agent->linearCast(n, b, in, o); e++;
  }
}
