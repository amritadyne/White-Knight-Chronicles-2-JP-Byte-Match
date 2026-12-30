#include "wkc2.h"
typedef vector float V4;
#define AL __attribute__((aligned(16)))
extern "C" void fn_00c8dfb4(V4* d, const void* t, const V4* v);
struct Ar { V4* d; int n; int c; };
struct Bb { V4 lo, hi; };
struct X { u32 z[6]; Ar v; u32 y[6]; float r; void xg(const void* t, float tol, Bb& o) __asm__("xg"); };
union Uv { float f[4]; V4 q; };
static inline V4 st(float x, float y, float z) { Uv f; f.f[0] = x; f.f[1] = y; f.f[2] = z; f.f[3] = 0; return f.q; }
static inline V4 sp(float x) { float g[4] AL; g[0] = x; return vec_splat(*(V4*)g, 0); }
static inline void se(V4& e, float x) { float g[4] AL; g[0] = x; e = vec_splat(*(V4*)g, 0); }
struct S1 { V4 q; S1(float x) { float g[4] AL; g[0] = x; q = vec_splat(*(V4*)g, 0); } operator const V4&() const { return q; } };
struct S2 { V4 q; S2(float x) { *(float*)&q = x; q = vec_splat(q, 0); } operator const V4&() const { return q; } };
void X::xg(const void* t, float tol, Bb& o) { V4 p; float a[4] AL; float b[4] AL; float g[4] AL; const Ar& w = v; V4* lo = &o.lo; V4* hi = &o.hi; a[0] = 3.40282e+38f; a[1] = 3.40282e+38f; a[2] = 3.40282e+38f; a[3] = 0; *lo = *(V4*)a; b[0] = -3.40282e+38f; b[1] = -3.40282e+38f; b[2] = -3.40282e+38f; b[3] = 0; *hi = *(V4*)b; for (int i = 0; i < w.n; i++) { fn_00c8dfb4(&p, t, &w.d[i]); *lo = vec_min(*lo, p); *hi = vec_max(*hi, p); }   g[0] = r + tol; const V4 e = vec_splat(*(V4*)g, 0); *lo = vec_sub(*lo, e); *hi = vec_add(*hi, e); }
// as .xg 00dd4f08
