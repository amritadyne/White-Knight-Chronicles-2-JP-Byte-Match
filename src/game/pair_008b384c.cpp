#include "wkc2.h"
struct S1 { char p[4400]; u64 x:40; bool f:1; u64 y:23; }; struct S { char p[36]; S1* h; }; struct W { char p[404]; void* a; }; struct AA { char p[264]; void* h; }; struct BB { u32 z[2]; AA* a; }; struct GG { char p[108]; BB* b; }; extern "C" { extern GG* g_008b384c_0; bool fn_008acf04(S1*); void fn_00bc8640(W*, void*, int, float, float, int); void fn_00bc8520(void*, const char*, int); }
extern "C" {
extern "C" int fn_008b384c(S* s, int a, W* w) { if (!w) return 1; void* h = w->a; S1* q = s->h; if (q->f) return 5; if (fn_008acf04(q)) fn_00bc8640(w, h, 8, 1.0f, 0.28f, 1); AA* c = g_008b384c_0->b->a; if (c) fn_00bc8520(c->h, "DisableChat", 0); return 5; }
}
