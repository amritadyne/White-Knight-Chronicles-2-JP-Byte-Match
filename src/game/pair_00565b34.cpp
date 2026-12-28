#include "wkc2.h"
extern "C" u16 fn_00559934(void*); struct R { u32 a, b; }; struct M { u32 z; u16 id; u8 b; char p[13]; u32 x, y, w; char e[12]; };extern "C" static void __attribute__((noinline)) stub_00562b3c(R* p0, void* p1, M* p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
struct S { u32 z; u8 b; };
extern "C" {
extern "C" void fn_00565b34(S* s, void* a, u32 y, int w) { R r; M m; m.id = 10; m.b = s->b; m.x = (u16)fn_00559934(a); m.y = y; m.w = (u8)w; stub_00562b3c(&r, s, &m, 1); }
}
