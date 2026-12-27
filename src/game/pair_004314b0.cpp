#include "wkc2.h"
struct E { int k; }; struct Q { int z; u16 n; E** p; }; struct S { Q* q; };
extern "C" int fn_004314b0(S* s, int x) { for (u32 i = 0; i < s->q->n; i++) if (s->q->p[i]->k == x) return 1; return 0; }
