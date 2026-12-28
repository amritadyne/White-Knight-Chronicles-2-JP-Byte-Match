#include "wkc2.h"
struct M { u32 z[2]; int st; }; struct G { char p[124]; M* m; }; struct G1 { void* w; }; struct R { u32 z; u32 v; }; struct S { char p[272]; u32 w; char q[4064]; int k; char r[32]; u8 on; char t[3]; int st; }; extern "C" { extern G* g_008dee2c_0; extern G1* g_008dee2c_1; void fn_00bcb3b0(void*); bool fn_00bcb3c0(M*, float, float, float, float, float, float); R* fn_00bc8a10(void*, int); void fn_00bc80e0(void*, u32, int); }
extern "C" {
extern "C" void fn_008dee2c(S* s) { M* m = g_008dee2c_0->m; int k = s->st; if (k == 0) return; if (k == 1) { if (fn_00bcb3c0(m, 1.5f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f)) s->st = 2; } else if (k == 2) { if (m->st == 3) { s->st = 3; fn_00bc80e0(&s->w, fn_00bc8a10(&s->w, s->k)->v, 4); } } else if (k == 3) { if (s->on) { s->st = 0; fn_00bcb3b0(g_008dee2c_1->w); } } }
}
