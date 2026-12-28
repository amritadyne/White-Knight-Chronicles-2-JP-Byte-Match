#include "wkc2.h"
struct T1 { u32 k; u16 t; }; struct O { char p[32]; int v; }; struct R { char p[100]; void* m; }; struct S1b { char p[128]; void* m; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" { extern R* g_0033fc08_0; extern Gb* g_0033fc08_1; T1* fn_0031059c(void*); O* fn_004a0218(void*, u32, int); O* fn_004a02e0(void*, u32, int); void fn_0003fab4(void*, int); }
extern "C" {
extern "C" int fn_0033fc08(void* s) { void* m = g_0033fc08_0->m; if (!m) return 0; T1* t = fn_0031059c(m); if (!t) return 0; int v = 0; if (t->t == 7 || t->t == 4 || t->t == 9) { u32 k = t->k; void* q = g_0033fc08_1->o->s->m; O* o = fn_004a0218(q, k, 0); if (!o) o = fn_004a02e0(q, k, 1); if (o) v = o->v; } fn_0003fab4(s, v); return 1; }
}
