#include "wkc2.h"
struct W3 { u32 a, b, c; }; extern "C" { int fn_00035700(u32); void fn_00035734(u32, u32*, u32*); void fn_00035ad4(u32); W3 fn_0002b48c(int); int fn_00066714(void*, W3, char*, u32, u32); } struct TT { char p[24]; u32 h; bool z, b1, b2, b3; char q[2]; char nm[64]; void close() { if (h != -1) { fn_00035ad4(h); h = -1; } } }; struct S { char p[16136]; TT t; }; struct GG { char p[112]; void* o; }; struct K { u32 z[15]; int k; }; extern "C" { extern GG* g_006cfa68_0; extern K g_006cfa68_1; } 
extern "C" {
extern "C" void fn_006cfa68(S* s) { TT* t = &s->t; if (({ bool c_ = t->h != -1; c_; })) { if (({ bool c_ = fn_00035700(t->h) == 6; c_; })) { void* o = g_006cfa68_0->o; if (o) { u32 x, n; x = 0; n = 0; fn_00035734((int)(t->h), &n, &x); u32 m = n; fn_00066714(o, fn_0002b48c(g_006cfa68_1.k), s->t.nm, m, x); t->close(); } } else if (fn_00035700(t->h) < 0) t->close(); } u8 k_ = 0; s->t.b1 = k_; s->t.b2 = k_; s->t.b3 = 1; }
}
