#include "wkc2.h"
struct E { int z; u32 k; int y[4]; }; struct S { char p[1580]; u32 n; E e[32]; u32 t[32]; };
extern "C" u32 fn_0049da04(S* s) { E* e = s->e; u32* p = s->t; for (u32 j = 0; j < 32; j++, p++) { u32 i; for (i = 0; i < s->n; i++, e++) if (e->k == *p) break; if (i >= s->n) return *p; } return 0; }
