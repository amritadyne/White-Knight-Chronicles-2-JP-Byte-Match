#include "wkc2.h"
struct E { u32 z; int k; char p[40]; union { int i; float f; } a; float b; }; struct S { char p[48]; E* e; u16 x; u16 n; u32 y; };
extern "C" {
extern "C" void fn_001bc168(S* s) { if (!s->e) return; E* e = s->e; for (int i = 0; i < s->n; i++, e++) { if ((u32)(e->k - 6) <= 6) e->a.i = -1; else e->b = e->a.f; } s->y = 0; }
}
