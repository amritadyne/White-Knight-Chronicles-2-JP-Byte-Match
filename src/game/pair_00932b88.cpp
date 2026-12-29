#include "wkc2.h"
#include <altivec.h>
typedef vector float vf4; struct V3 { float x, y, z; }; union V4 { vf4 v; struct { float x, y, z, w; }; void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } }; struct M4 { vf4 a, b, c, d; }; struct S; struct T3 { u16 i[3]; };
extern "C" V3* fn_009394b4(S*, int);
extern "C" T3* fn_00939410(S*, int);

static inline vf4 xf(const M4* m, vf4 v) { vf4 z = (vf4)(vector unsigned int){0,0,0,0}; vf4 p = vec_madd(m->a, vec_splat(v, 0), z); vf4 q = vec_madd(m->b, vec_splat(v, 1), z); p = vec_madd(m->c, vec_splat(v, 2), p); q = vec_madd(m->d, vec_splat(v, 3), q); return vec_add(p, q); }
static inline vf4 mk1(const V3* p) { V4 v; float* f = &v.x; f[0] = p->x; f[1] = p->y; f[2] = p->z; f[3] = 1.0f; return v.v; }
static inline void ini(V4* v, float x, float y, float z, float w) { v->x = x; v->y = y; v->z = z; v->w = w; }
static inline vf4 mk2(const V3* p) { V4 v; ini(&v, p->x, p->y, p->z, 1.0f); return v.v; }
struct VC4 { vf4 v; VC4() {} void set(float x, float y, float z, float w) { float* f = (float*)&v; f[0] = x; f[1] = y; f[2] = z; f[3] = w; } VC4(float x, float y, float z, float w) { float* f = (float*)&v; f[0] = x; f[1] = y; f[2] = z; f[3] = w; } VC4(const VC4& o) : v(o.v) {} };
static inline vf4 mk3(const V3* p) { VC4 v(p->x, p->y, p->z, 1.0f); return v.v; }
struct F4 { float x, y, z, w; F4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} } __attribute__((aligned(16)));
static inline vf4 mk4(const V3* p) { F4 f(p->x, p->y, p->z, 1.0f); return vec_ld(0, &f.x); }
static inline vf4 mk5(const V3* p) { float f[4] __attribute__((aligned(16))); f[0] = p->x; f[1] = p->y; f[2] = p->z; f[3] = 1.0f; return vec_ld(0, f); }
static inline vf4 xf2(const M4* m, const VC4& v) { return xf(m, v.v); }
extern "C" void fn_00932b88(S* s, const M4* m, int i, u8 t, vf4* out) { V3* p = fn_009394b4(s, i); T3* f = fn_00939410(s, i) + t; V3* a = &p[f->i[0]]; V3* b = &p[f->i[1]]; V3* c = &p[f->i[2]]; out[0] = xf(m, VC4(a->x, a->y, a->z, 1.0f).v); out[1] = xf(m, VC4(b->x, b->y, b->z, 1.0f).v); out[2] = xf(m, VC4(c->x, c->y, c->z, 1.0f).v); }
