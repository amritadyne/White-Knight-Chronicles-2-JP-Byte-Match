#include "wkc2.h"
struct W { char p[404]; void* o; }; struct S { char p[36]; void* m; char q[240]; u32 id; char r[12]; int st; }; extern "C" { extern float g_0076b2c8_0[]; void fn_0004dfc8(W*, void*, u32, int, int); void fn_006aec14(void*, W*, void*, u32); void fn_006ad640(void*, W*, void*, int); void fn_00050414(W*, void*, int, int, float, int); bool fn_006aeafc(void*, W*, void*, int); } extern "C" static void __attribute__((noinline)) stub_0076ae60(S* p0, W* p1, int p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }

extern "C" {
extern "C" int fn_0076b2c8(S* s, int, W* w) { if (!w) return 2; void* o = w->o; int st = s->st; if (st == 1) { fn_006ad640(s->m, w, o, 1607); fn_00050414(w, o, 1607, 0, g_0076b2c8_0[3], 4); s->st = 3; return 2; } else if (st == 3) { if (!fn_006aeafc(s->m, w, o, 1607)) s->st = 4; } else if (st == 4) { stub_0076ae60(s, w, 0, 0); fn_0004dfc8(w, o, s->id, 1, 1); fn_006aec14(s->m, w, o, s->id); s->st = 1; return 3; } return 2; }
}
