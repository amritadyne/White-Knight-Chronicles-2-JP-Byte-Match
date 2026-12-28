#include "wkc2.h"
struct C { float r, g, b, a; C(float x, float y, float z, float w) { r = x; g = y; b = z; a = w; } C() {} }; struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void z(int, C); }; struct S { u32 z[2]; V* v; }; extern "C" static void __attribute__((noinline)) stub_004da2ec(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_004da310(S* s) { s->v->z(0, C(0, 0, 0, 1.0f)); stub_004da2ec(s); }
}
