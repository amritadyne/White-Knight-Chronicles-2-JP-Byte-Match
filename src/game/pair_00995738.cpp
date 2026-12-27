#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct SV { int t, v; }; struct T { char z[51856]; int k; }; struct G { char z[20]; T* a; }; union Q { struct { float x, y, z, w; }; vf4 v; Q() {} Q(float a, float b, float c) { x = a; y = b; z = c; } }; extern "C" { extern G* g_014fae3c; u32 fn_00bcd280(SV*); float fn_00bcd2b0(SV*); void fn_00983170(T*, void*, vf4); }
extern "C" { static void* __attribute__((noinline)) stub_009945ac(void* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_00995738(SV* v) { u32 k = fn_00bcd280(v++); float x = fn_00bcd2b0(v++); float y = fn_00bcd2b0(v++); float z = fn_00bcd2b0(v); vf4 q; float* p = (float*)&q; p[0] = x; p[1] = y; p[2] = z; T* t = g_014fae3c->a; void* r = stub_009945ac(&t->k, k); if (r) fn_00983170(t, r, q); return 1; }
