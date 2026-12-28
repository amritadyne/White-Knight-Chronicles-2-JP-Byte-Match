#include "wkc2.h"
struct S { char p[59612]; u32 b; char q[36]; int cur; }; struct W { char p[404]; u32 h; }; extern "C" static u16 __attribute__((noinline)) stub_007148a0(S* p0, int p1) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_0004ddf0(W*, u32, u32, float, float, float, float);
extern "C" {
extern "C" void fn_007148e0(S* s, W* w, int k) { u32 h = w->h; for (int i = 0; i < 4; i++) { float f = 1.0f; if (stub_007148a0(s, s->cur) != i && !k) f = 0.6f; fn_0004ddf0(w, h, s->b + i, f, f, f, 1.0f); } }
}
