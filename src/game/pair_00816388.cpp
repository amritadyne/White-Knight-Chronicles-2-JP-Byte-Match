#include "wkc2.h"
#include "wkc2.h"
struct V4 { union { struct { float x, y, z, w; }; vector float v; }; V4() {} V4(const V4& o) { v = o.v; } V4(float a, float b, float c) { x = a; y = b; z = c; } V4& operator=(const V4& o) { v = o.v; return *this; } };
struct S { char z[4544]; V4 v[4]; };
static inline V4 mk(float a, float b, float c) { V4 r; float* p = (float*)&r; p[0] = a; p[1] = b; p[2] = c; return r; }
extern "C" void fn_00816388(S* s, float a, float b, float c, float d) { s->v[0] = mk(a, 0.0f, b); s->v[1] = mk(a, 0.0f, d); s->v[2] = mk(c, 0.0f, b); s->v[3] = mk(c, 0.0f, d); }
