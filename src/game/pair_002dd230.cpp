#include "wkc2.h"
struct E { u32 a, b; u32 z[4]; int k; u32 y; E* n; }; struct S { char p[16]; char pool[43056]; E* l; }; struct R { char p[20]; void* m; }; extern "C" { extern R* g_002dd230_0; int fn_00bc5ed0(void*, E*, int); void fn_00c1c6ec(void*, E*); }
extern "C" {
extern "C" void fn_002dd230(S* s, int k) { void* m = g_002dd230_0->m; E* e = s->l; E* p = 0; while (e) { E* n = e->n; if (e->k == k) { if (m) { fn_00bc5ed0(m, e, 0); e->a = 0; e->b = 0; } fn_00c1c6ec(s->pool, e); if (p) p->n = n; else s->l = n; } else p = e; e = n; } }
}
