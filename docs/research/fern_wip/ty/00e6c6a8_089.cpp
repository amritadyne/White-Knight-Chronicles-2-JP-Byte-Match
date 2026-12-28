// flags: -O3 -fno-strict-aliasing -fno-exceptions
// hkpCachingShapePhantom::setPositionAndLinearCast. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_vmath.h"
extern const float hkConst[];
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; }
  void setSub4(const hkVector4& a, const hkVector4& b) { v = vec_sub(a.v, b.v); } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } void setMin4(const hkVector4& a, const hkVector4& b) { v = vec_min(a.v, b.v); } void setMax4(const hkVector4& a, const hkVector4& b) { v = vec_max(a.v, b.v); }
  void add4(const hkVector4& a) { v = vec_add(v, a.v); } float length3() const { vf4 d = hk_dot3(v, v); union { vf4 v; float f[4]; } r; r.v = vec_madd(hk_rsqrt(d), d, VF4(0.0f)); return r.f[0]; } };
struct hkTransform { hkVector4 c[4]; hkTransform() {} struct R { hkVector4 c[3]; }; hkTransform& operator=(const hkTransform& o) { (R&)*this = (const R&)o; c[3] = o.c[3]; return *this; } }; static inline hkVector4& tr3(hkTransform& t) { return t.c[3]; } struct hkAabb { hkVector4 lo, hi; };
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct hkpShape { virtual ~hkpShape(); virtual void a() const; virtual void b() const; virtual void c() const; virtual void e() const; virtual void f() const; virtual void g() const; virtual void getAabb(const hkTransform&, float, hkAabb&) const; int z[2]; int type; };
struct hkpCollidable { const hkpShape* shape; int z[27]; };
struct hkpCollisionInput; struct Coll;
typedef void (*Cast)(const hkpCollidable&, const hkpCollidable&, const hkpCollisionInput&, Coll&, Coll*);
struct Entry { void* create; void* pen; void* closest; Cast cast; void* q; };
struct hkpCollisionDispatcher { char z[416]; u8 types[32][32]; u8 pred[32][32]; Entry entries[256]; Cast getCast(int a, int b) const { return entries[types[a][b]].cast; } };
struct P0 { u64 a[2]; }; struct P1 { u64 a[2]; }; struct P2 { union { u64 a2[2]; struct { float tolerance; }; }; }; struct P3 { u64 a[2]; }; struct P4 { u64 a[2]; }; struct P5 { u64 a[2]; }; struct hkpInputBase : P0, P1, P2, P3, P4, P5 { float& tol() { return this->tolerance; } float tol() const { return this->tolerance; } hkpInputBase& operator=(const hkpInputBase& o) { static_cast<P0&>(*this) = static_cast<const P0&>(o); static_cast<P1&>(*this) = static_cast<const P1&>(o); static_cast<P2&>(*this) = static_cast<const P2&>(o); static_cast<P3&>(*this) = static_cast<const P3&>(o); static_cast<P4&>(*this) = static_cast<const P4&>(o); static_cast<P5&>(*this) = static_cast<const P5&>(o); return *this; } }; struct hkpAabb32Info { hkVector4 lo, hi, scale; };
struct hkpCollisionInput : hkpInputBase { hkpAabb32Info info; };
struct hkpProcessInput : hkpCollisionInput { int w[26]; int config; };
struct hkpLinearCastCollisionInput : hkpCollisionInput { hkVector4 path; float maxPen; float len; int config; hkpLinearCastCollisionInput() : maxPen(hkConst[6]) {} void setPathAndTolerance(const hkVector4& p, float t) { path = p; len = path.length3(); tol() = t; } };
struct hkpWorld { char z[116]; hkpProcessInput* in; int q; hkpCollisionDispatcher* disp; };
struct hkpLinearCastInput { hkVector4 to; float maxPen; float start; };
struct Agent { virtual ~Agent(); virtual void a(); virtual void b(); virtual void c(); virtual void e(); virtual void linearCast(const hkpCollidable&, const hkpCollidable&, const hkpCollisionInput&, Coll&, Coll*); }; struct Det { Agent* agent; hkpCollidable* c; }; struct Phantom { void* vt; int s; hkpWorld* world; int u; hkpCollidable collidable; int z[8]; hkTransform tr; char zz[112]; hkArray<Det> det; void st(const hkTransform& o) { tr = o; } };
extern "C" void fn_00e02198(Phantom*, const hkAabb&);
extern "C" void fn_00e6c6a8(Phantom* t, const hkTransform& T0, const hkpLinearCastInput& input, Coll& cast, Coll* start) {
  const hkVector4& position = T0.c[3]; t->tr = T0; hkTransform& tr = t->tr;
  hkAabb aabb;
  hkVector4 path;
  { float half = t->world->in->tol() * 0.5f; (&t->collidable)->shape->getAabb(tr, half + input.start, aabb);
    path.setSub4(input.to, position);
    hkVector4 zero; zero.setZero4(); hkVector4 mn; mn.setMin4(path, zero); hkVector4 mx; mx.setMax4(path, zero);
    aabb.lo.add4(mn); aabb.hi.add4(mx); }
  fn_00e02198(t, aabb);
  hkpLinearCastCollisionInput lin;
  const hkpProcessInput& in = *t->world->in; static_cast<hkpCollisionInput&>(lin) = in; lin.config = in.config; lin.setPathAndTolerance(path, input.start); lin.maxPen = input.maxPen;
  hkArray<Det>& det = t->det; for (int i = det.n - 1; i >= 0; i--) { Det& d = det[i]; d.agent->linearCast(t->collidable, *d.c, lin, cast, start); }
}
