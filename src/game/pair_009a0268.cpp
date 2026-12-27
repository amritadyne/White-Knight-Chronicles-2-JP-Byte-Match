#include "wkc2.h"
#include "wkc2_vmath.h"
struct Vl { int t; int v; }; extern "C" float fn_00bcd260(const Vl*);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void go(vf4); }; extern "C" { extern O* g_0152ddd8; }
struct V4 { vf4 v; V4() {} V4(float a, float b, float c, float d) { float* p = (float*)this; p[0] = a; p[1] = b; p[2] = c; p[3] = d; } };
extern "C" int fn_009a0268(const Vl* a) { int r = 0; if (g_0152ddd8) { float x = fn_00bcd260(a++); float y = fn_00bcd260(a++); float z = fn_00bcd260(a++); float w = fn_00bcd260(a++); O* o = g_0152ddd8; o->go(V4(x, y, z, w).v); r = 1; } return r; }
