#include "wkc2.h"
struct E { int v; u32 k; }; struct H { u32 z; int v; H(); }; struct S { char p[32]; E* e; u32 n; }; struct R { int v; int w; }; extern "C" void fn_0007d5a4(R*);
extern "C" {
extern "C" struct T2 { E* e; u32 n; }; static inline int nul() { R r; fn_0007d5a4(&r); return r.v; } int fn_0007e764(S* s, u32 k) { if (!k) return nul(); T2* t = (T2*)&s->e; E* e = t->e; if (!e || !t->n) return nul(); for (u32 i = 0; i < t->n; i++, e++) if (e->k == k) return e->v; return nul(); }
}
