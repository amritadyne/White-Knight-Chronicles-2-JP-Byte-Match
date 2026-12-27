#include "wkc2.h"
#include "wkc2.h"
struct E { int a, b; u16 f; u16 z; int c; }; struct S { int z; u32 n; char z1[16]; E* e; };
extern "C" E* fn_0002d1d8(S* s, u32 n) { if (!n) return 0; u32 m = n; if (n >= s->n) return 0; E* e = s->e; if (!e) return 0; if (!s->n) return 0; E* r = 0; s8 st = 0; for (u32 i = 0; i < s->n; i++, e++) { if (!st) { r = e; st = 1; } if (e->f & 1) { m--; if (e->f & 2) { m = n; r = 0; st = 0; continue; } } if (m == 0) break; } return r; }
