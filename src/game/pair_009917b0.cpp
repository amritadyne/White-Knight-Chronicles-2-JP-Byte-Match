#include "wkc2.h"
struct E { int z[3]; u32 f; char p[48]; }; struct S { int z; E* e; s16 n; };
extern "C" E* fn_009917b0(S* s) { E* e = s->e; if (!e) return 0; s16 n = s->n; for (s16 i = 0; i < n; i++, e++) if (!(e->f & 1)) return e; return 0; }
