#include "wkc2.h"
struct E { char p[20]; u16 k; u16 z; }; struct S { int z; E* e; int y; u32 n; };
extern "C" E* fn_0045dca0(S* s, u16 x) { if (!s->e) return 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
