#include "wkc2.h"
struct E { char p[36]; u16 k; char q[26]; }; struct S { char p[28]; E* e; u32 max; int z; u32 n; };
extern "C" E* fn_000be218(S* s, u16 k) { if (!s->e) return 0; if (!s->max || s->n >= s->max) return 0; E* e = s->e; for (u32 i = 0; i < s->max; i++, e++) if (e->k == k) return e; return 0; }
