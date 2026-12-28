#include "wkc2.h"
struct E { u32 z[3]; u16 v; u16 y; }; struct R1 { u16 z, n; E* e; }; struct U { char p[188]; void* m; }; struct S0 { u32 z[2]; U* u; }; struct G { char p[108]; S0* o; }; extern "C" { extern G* g_003ce56c_0; int fn_00441650(void*, u16, int); R1* fn_00442960(void*, u16, int); } struct S { u32 z; E* e; }; extern "C" static R1* __attribute__((noinline)) stub_003ca358(S* p0, u16 p1) { R1* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
 inline U* gu() { S0* o = g_003ce56c_0->o; return o ? o->u : 0; }
extern "C" {
extern "C" u32 fn_003ce56c(S* s, u16 k) { int t; R1* r; R1* q; U* u; void* m; if (s->e && (r = stub_003ca358(s, k)) && (u = gu()) && (m = u->m) && fn_00441650(m, k, 0) && (q = fn_00442960(m, k, 0))) { t = 1200; for (int i = 0; i < r->n; i++) t += q->e[i].v; } else t = 0; return t; }
}
