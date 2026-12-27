#include "wkc2.h"
#include "wkc2.h"
static inline const float& mx(const float& a, const float& b) { return a < b ? b : a; }
struct S { u16 a, b; float x, y, z; };
extern "C" { static void __attribute__((noinline)) stub_0018a560(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_0018a658(S* s, int a, int b, float x, float y, float z) { stub_0018a560(s); if (a == -1 || b == -1 || x <= 0.0f || y <= 0.0f || z <= 0.0f) return; { s->a = a; s->b = b; s->x = mx(x, 0.0f); s->y = mx(y, 0.0f); s->z = mx(z, 0.0f); } }
