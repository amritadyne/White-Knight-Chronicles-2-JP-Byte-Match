#include "wkc2.h"
struct H { u16 z; short h; }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual H* w(); char p[196]; short k; u16 y; void* a; void* b; char q[64]; int v; char r[30]; u16 x; u16 yy; }; extern "C" { int fn_00bc8c70(void*, int, int); void fn_00bc8cc0(void*, void*, u32, int, u16*, u16*); }
extern "C" {
extern "C" void fn_008499a8(S* s) { H* h = s->w(); int d; switch (s->k) { case 0: s->v = 705; d = -40; break; case 1: d = -28; s->v = h->h + fn_00bc8c70(s->b, 680, 190); break; default: return; } fn_00bc8cc0(s->b, s->a, (u32)(s->v), 0, &s->x, &s->yy); s->x += d; }
}
