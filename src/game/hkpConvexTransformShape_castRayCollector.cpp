// hkpConvexTransformShape::castRayWithCollector. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_hktimer.h"
#include <altivec.h>
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
extern const char S1[], S2[];
#define ZERO (vector float){0.0f, 0.0f, 0.0f, 0.0f}
#define ROW1 (vector unsigned char){0, 1, 2, 3, 4, 5, 6, 7, 20, 21, 22, 23, 24, 25, 26, 27}
#define ROW2 (vector unsigned char){0, 1, 2, 3, 4, 5, 6, 7, 24, 25, 26, 27, 28, 29, 30, 31}
struct hkBool { char v; hkBool() {} hkBool(const hkBool& o) : v(o.v) {} operator bool() const { return v != 0; } };
struct hkRotation; struct hkTransform;
struct hkVector4 { vector float v; float& operator()(int i) { return ((float*)&v)[i]; }
  inline void setRotatedInverseDir(const hkRotation& r, const hkVector4& d); inline void setTransformedInversePos(const hkTransform& t, const hkVector4& p); inline void setTransformedPos(const hkTransform& t, const hkVector4& p); };
struct hkRotation { hkVector4 c0, c1, c2; const hkVector4& col(int i) const { return (&c0)[i]; } };
struct hkTransform { hkRotation r; hkVector4 t; hkTransform() {} };
inline void hkVector4::setRotatedInverseDir(const hkRotation& r, const hkVector4& d) { vector float c0 = r.col(0).v, c1 = r.col(1).v, c2 = r.col(2).v;
  vector float x = vec_splat(d.v, 0), y = vec_splat(d.v, 1), z = vec_splat(d.v, 2);
  vector float h = vec_mergeh(c0, c2), l = vec_mergel(c0, c2);
  vector float r0 = vec_mergeh(h, c1), r1 = vec_perm(h, c1, ROW1), r2 = vec_perm(l, c1, ROW2);
  x = vec_madd(x, r0, ZERO); y = vec_madd(y, r1, x); v = vec_madd(z, r2, y); }
inline void hkVector4::setTransformedInversePos(const hkTransform& t, const hkVector4& p) { hkVector4 d; d.v = vec_sub(p.v, t.t.v); setRotatedInverseDir(t.r, d); }
inline void hkVector4::setTransformedPos(const hkTransform& t, const hkVector4& p) {
  vector float x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2);
  x = vec_madd(x, t.r.c0.v, t.t.v); y = vec_madd(y, t.r.c1.v, x); v = vec_madd(z, t.r.c2.v, y); }
struct hkpShape; struct hkMotionState { hkTransform transform; };
struct hkpCdBody { const hkpShape* shape; u32 key; const void* motion; const hkpCdBody* parent;
  hkpCdBody(const hkpCdBody* p, const void* m) { parent = p; motion = m; }
  void setShape(const hkpShape* s, u32 k) { shape = s; key = k; } };
struct hkpShapeRayCastInput { hkVector4 from, to; u32 filterInfo; const void* collection; };
struct hkpShapeRayCastOutput { hkVector4 normal; float hitFraction; int extra; int pad[2]; u32 shapeKeys[8]; int level;
  void changeLevel(int d) { level += d; } void setKey(u32 k) { shapeKeys[level] = k; } };
struct hkpRayHitCollector;
struct hkpShape { virtual ~hkpShape(); virtual void stats(void*, const void*) const; virtual void getAabb() const; virtual float getMaximumProjection(const hkVector4& d) const;
  virtual void s5() const; virtual void s6() const; virtual void s7() const; virtual void s8() const;
  virtual hkBool castRay(const hkpShapeRayCastInput& in, hkpShapeRayCastOutput& out) const;
  virtual void castRayWithCollector(const hkpShapeRayCastInput& in, const hkpCdBody& body, hkpRayHitCollector& c) const; u32 a, b, type; };
extern "C" void fn_00c89860(hkTransform*, const hkTransform*, const hkTransform*);
extern "C" void fn_00c8dff4(hkVector4*, const hkRotation*, const hkVector4*);
struct hkpConvexTransformShape : hkpShape { float radius; void* cvt; const hkpShape* child; hkTransform transform __attribute__((aligned(16))); };
struct hkpTransformShape : hkpShape { void* cvt; const hkpShape* child; int z[2]; hkVector4 q; hkTransform transform; };
extern "C" void fn_00d8c94c(const hkpConvexTransformShape* s, const hkpShapeRayCastInput& in, const hkpCdBody& body, hkpRayHitCollector& c) {
  HK_TIMER(*hkMonitorStream__m_instance, S1, 12);
  {
    hkpShapeRayCastInput n = in;
    n.from.setTransformedInversePos(s->transform, in.from);
    n.to.setTransformedInversePos(s->transform, in.to);
    hkTransform t; fn_00c89860(&t, &((const hkMotionState*)body.motion)->transform, &s->transform);
    hkpCdBody nb(&body, &t);
    nb.setShape(s->child, 0);
    s->child->castRayWithCollector(n, nb, c);
  }
  HK_TIMER(*hkMonitorStream__m_instance, S2, 12);
}
