#include "wkc2.h"
struct E { int k; char p[52]; }; struct S { char p[12]; E* e; int z; u32 n; };
extern "C" E* fn_004a7774(S* s, int x) { if (!s->e) return 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
