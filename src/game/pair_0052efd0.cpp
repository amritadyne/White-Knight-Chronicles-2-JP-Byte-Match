#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" const vf4 g_011dbe40;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct V { vf4 v; V() {} V(vf4 x) : v(x) {} }; struct D_0052efd0 { int a; float b; V c, d; float e; float f; D_0052efd0(); };
D_0052efd0::D_0052efd0() {
a = 0;
f = 0;
c.v = g_011dbe40;
d = (vf4){0.0f, 0.0f, 0.0f, 0.0f};
b = 0;
e = 0.785398185f;
}
