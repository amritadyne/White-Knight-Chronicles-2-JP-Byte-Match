#include "wkc2.h"
#include "wkc2.h"
struct V4 { union { struct { float x, y, z, w; }; vector float v; }; V4() {} V4(const V4& o) { v = o.v; } V4& operator=(const V4& o) { v = o.v; return *this; } };
struct S { int z[2]; int k; int z1; V4 a, b; };
static inline void st(float* p, float x, float y, float z) { p[0] = x; p[1] = y; p[2] = z; }
extern "C" void fn_000c3480(S* s, float a, float b, float c, float d, float e) { V4 u; V4 v; st((float*)(int)&v, a, b, e); s->a = v; st((float*)(u32)&u, c, d, e); s->b = u; s->k = 0;}
