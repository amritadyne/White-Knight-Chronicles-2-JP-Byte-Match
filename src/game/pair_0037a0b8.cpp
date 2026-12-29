#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct VC { vector float v; float& operator[](int i) { return ((float*)this)[i]; } void set(float a, float b, float c) { float* f = (float*)this; f[0] = a; f[1] = b; f[2] = c; } };
#include "wkc2_ppu.h"
template<int N> static inline float vg(vector float v) { return vec_extract(v, N); }
struct Sv; struct OO { char p[208]; vector float v; }; struct G { void* k0; void* k4; };
template<int N> static inline float ve(vector float v) { float f; vec_ste(vec_splat(v, N), 0, &f); return f; }
extern "C" { extern G* g_014fae3c; void fn_0003b008(void*, int); void fn_0003adb8(void*, float); u32 fn_00039e24(void*); void** fn_002e58d4(void*, u32, int); OO* fn_001684d8(void*, void*); void* fn_002e9830(void*); }
static inline float d2(vector float a, vector float b) { float x = ve<0>(a) - ve<0>(b); return x; }
extern "C" void fn_0037a0b8(void* r, int n, void** a) { G* z = g_014fae3c; void* m = z->k4; void* g = z->k0; if (!m || !g || !n) { fn_0003b008(r, 0); return; } void** e = fn_002e58d4(g, fn_00039e24(a[0]), 0); if (e) { OO* o = fn_001684d8(m, *e); if (o) { vector float p = o->v; if (n == 1) o = fn_001684d8(m, fn_002e9830(g)); else if (n == 2) { void** f = fn_002e58d4(g, fn_00039e24(a[1]), 0); if (f) o = fn_001684d8(m, *f); } if (o) { vector float q = o->v; float f = vg<0>(vec_sub(vec_splat(p, 0), vec_splat(q, 0))); float z = vg<0>(vec_sub(vec_splat(p, 2), vec_splat(q, 2))); fn_0003adb8(r, f * f + z * z); } } } fn_0003b008(r, 0); }