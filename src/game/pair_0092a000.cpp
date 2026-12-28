#include "wkc2.h"
struct H { char p[4324]; int st; char q[1724]; int m; }; struct S { char p[36]; H* h; char q[96]; int k; }; struct W { char p[404]; void* a; }; extern "C" { extern float g_0092a000_0; void fn_00bc8640(W*, void*, u32, float, float, int); }
extern "C" {
extern "C" int fn_0092a000(S* s, int a, W* w) { s->h->m = 2; if (!w) return 2; void* h = w->a; switch (s->h->st) { case 1: case 4: fn_00bc8640(w, h, (u32)(s->k), 1.0f, g_0092a000_0 * 2.0f, 1); break; } return 3; }
}
