#include "wkc2.h"
struct E { u32 v; u32 k; }; struct S { char p[16]; E* e; u32 n; }; struct R { u32 v; u32 w; }; extern "C" void fn_0007d598(R*);
extern "C" {
extern "C" struct T2 { E* e; u32 n; }; static inline u32 nul() { R r; fn_0007d598(&r); return r.v; } u32 fn_0007e6c4(S* s, u32 k) { if (!k) return nul(); T2* t = (T2*)&s->e; E* e = t->e; if (!e || !t->n) return nul(); for (u32 i = 0; i < t->n; i++, e++) if (e->k == k) return e->v; return nul(); }
}
