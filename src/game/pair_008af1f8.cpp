#include "wkc2.h"
inline bool Bx(int v) { return v; } struct F { u64 a:39; u64 b:1; u64 c:24; }; struct W { char p[404]; u32 id; }; struct S { char p[280]; W w; char q[3712]; F f; u32 v; float g; }; struct E { char p[1444]; u32 x; }; struct G { char p[44]; E* e; }; extern "C" { extern G* g_008af1f8_0; bool fn_00bca9b0(void*); void fn_00bc8110(W*, u32, int, int, bool); } inline void sw(W* w, bool b) { fn_00bc8110(w, w->id, 204, 1, b); } extern "C" static void __attribute__((noinline)) stub_008ad66c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_008af1f8(S* s, float f) { if (Bx(s->f.b)) { bool b = !(g_008af1f8_0->e && fn_00bca9b0(&g_008af1f8_0->e->x)); sw(&s->w, b); s->g = f; stub_008ad66c(s); } }
}
