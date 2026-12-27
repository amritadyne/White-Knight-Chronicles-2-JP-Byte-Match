#include "wkc2.h"
struct E { int k; char p[20]; }; struct S { char p[2376]; E* e; u16 m, n; };
extern "C" E* fn_00426f5c(S* s, u8 x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == (u8)x) return e; return 0; }
