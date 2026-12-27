#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" const vf4 g_011dc4c0, g_011dc4d0;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct V { vf4 v; V() {} V(vf4 x) : v(x) {} V& operator=(const V& o) { v = o.v; return *this; } }; struct D_00536fd4 { char q[204]; void* n; char z[12]; V a, b, c; int d; float e, f, g, h; D_00536fd4(void*); virtual ~D_00536fd4(); virtual void k(); };
D_00536fd4::D_00536fd4(void* x) : n(x) {  a = g_011dc4c0; c = g_011dc4d0; b = (vf4){0.0f, 0.0f, 0.0f, 0.0f}; d = 0; e = 0.785398185f; f = 1.77777779f; g = 1.0f; h = 140000.0f; }
