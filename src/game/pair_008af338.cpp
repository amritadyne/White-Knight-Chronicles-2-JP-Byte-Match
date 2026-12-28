#include "wkc2.h"
struct S { char p[280]; char o[404]; u32 h; char q[3712]; u64 z : 39; u64 b : 1; u64 y : 24; }; struct R { void* m; }; extern "C" { extern R* g_008af338_0; void* fn_00bc8250(void*); bool fn_00bca290(void*); bool fn_00bca9c0(void*); void fn_00bc8110(void*, u32, int, int, int); void fn_00bc87b0(void*, u32, int, int, int); } extern "C" static void __attribute__((noinline)) stub_008ad5a0(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_008af338(S* s) { void* m = fn_00bc8250(g_008af338_0->m); if (!m || !fn_00bca290(m) || fn_00bca9c0(m)) return; struct O { char o[404]; u32 h; }; O* o = (O*)s->o; u32 h = o->h; fn_00bc8110(o, h, 204, 1, 1); fn_00bc87b0(o, h, 204, 557, 32); stub_008ad5a0(s, 0); s->b = 1; }
}
