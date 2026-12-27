#include "wkc2.h"
struct E { int z, k; u32 v; char p[40]; }; struct S { int a; E* e; int b; u32 n; };
extern "C" u32 fn_0043af0c(S* s, int x) { u32 r = 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) r = e->v; return r; }
