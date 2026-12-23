// Squared distance of an object from a point; 0 without either.
#include "wkc2.h"

#include "wkc2_vmath.h"
struct vecq;
struct FV { vf4 m; inline FV(vf4 v) : m(v) {} inline FV(const FV& o) { m = o.m; } inline float f() const { return vec_extract(m, 0); } inline operator float() const { return f(); } };
static inline float xf(vf4 v) { float f = __builtin_vec_ext_v4sf(v, 0); return f; }
static inline vf4 d3(vf4 a, vf4 b) { vf4 r; r = vec_madd(a, b, VF4(0.0f)); vf4 s = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r); vf4 t = vec_madd(vec_sld(a, a, 8), vec_sld(b, b, 8), s); return t; }
struct F3 { float x, y, z; };
struct A { char p[12]; F3 p3; };
struct V { vf4 m; inline V() {} inline V(float a, float b, float c) { set(a, b, c); } inline void set(float a, float b, float c) { float* p = (float*)this; p[0] = a; p[1] = b; p[2] = c; } inline V(const F3& o) { set(o.x, o.y, o.z); } inline vf4 v() const { return m; } };
static inline float d2(const vf4& a, const vf4& b) { vf4 d = vec_sub(a, b); return vec_extract(dot3(d, d), 0); }
static inline float l2(vf4 d) { float f = xf(d3(d, d)); return f; }
static inline float P(A* a, vf4* b) { if (!a || !b) return 0.0f; V t(a->p3.x, a->p3.y, a->p3.z); return l2(vec_sub(*(vf4*)&t, *b)); }
extern "C" float fn_00551738(A* a, vf4* b) {
    float r; if (!a || !b) r = 0.0f; else { V t(a->p3.x, a->p3.y, a->p3.z); r = l2(vec_sub(*(vf4*)&t, *b)); } return r;
}
