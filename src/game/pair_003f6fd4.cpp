#include "wkc2.h"
struct E { u32 b : 1; char p[116]; }; struct Q { char p[208]; E e[16]; }; struct S { int a, b; Q* q; };
extern "C" int fn_003f6fd4(S* s) { Q* q = s->q; if (!q) return 0; u16 n = 0; E* e = q->e; for (int i = 0; i < 16; i++, e++) if (e->b) n++; return n; }
