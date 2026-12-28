#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, u32); struct P { char p[4]; int t; char q[10]; u8 f; char r[57]; u32 a; u32 b; char s[24]; u32 n; P() { n = 0; } }; struct W { P* p; P d; W() { p = &d; fn_00bc2f30(p, 0, 112); } }; struct Q { char p[24]; void* h; }; struct S { Q* q; char p[788]; void* r; }; extern "C" { u32 fn_005701ec(void*, u32); void fn_005795ec(void*, W*); }
extern "C" {
extern "C" void fn_0055f450(S* s, u32 k) { u32 h = fn_005701ec(s->q->h, k); W w; P* p = w.p; p->t = 2; p->f = 1; p->a = k; p->b = h; fn_005795ec(s->r, &w); }
}
