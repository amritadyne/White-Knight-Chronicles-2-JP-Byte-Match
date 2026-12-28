#include "wkc2.h"
struct S { char p[4384]; void* a; char q[28]; u32 st; }; struct G { char p[120]; void* h; }; struct GG { char p[120]; void* a; u32 z; void* b; }; extern "C" { extern G* g_008def40_0; extern GG* g_008def40_1; extern u32 g_008def40_2; u8 fn_00bcb3d0(void*); void fn_00bc80c0(void*, u32); void fn_009285ac(void*); void fn_008e6a58(void*); void fn_00bcb3e0(void*); }
extern "C" {
extern "C" int fn_008def40(S* s) { void* h = g_008def40_0->h; if (!h) return 0; GG* g = g_008def40_1; void* b = g->b; if (!b) return 0; void* a = g->a; if (s->st == 0) return 0; if (s->st == 1) { if (fn_00bcb3d0(b)) { fn_00bc80c0(a, g_008def40_2); s->st = 0; fn_009285ac(h); fn_008e6a58(s->a); fn_00bcb3e0(b); } } return 1; }
}
