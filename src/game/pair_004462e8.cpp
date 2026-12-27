#include "wkc2.h"
struct E { int a, b; u16 k; char p[38]; }; struct S { int z[2]; u32 n; E* e; };
extern "C" E* fn_004462e8(S* s, u16 k, u16 n) { if (!s->n || n >= s->n) return 0; u16 j = 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == k) { if (j == n) return e; j++; } return 0; }
