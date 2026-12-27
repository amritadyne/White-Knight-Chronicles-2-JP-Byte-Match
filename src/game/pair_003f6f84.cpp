#include "wkc2.h"
struct E { u32 b31 : 1, b30 : 1, z : 14, b15 : 1, y : 15; char p[116]; }; struct Q { char p[208]; E e[16]; }; struct S { int a, b; Q* q; };
extern "C" void fn_003f6f84(S* s, int i) { if (i < 0 || !s->q || i > 15) return; E* e = &s->q->e[i]; if (!(int)e->b31) return; e->b30 = 1; e->b15 = 1; }
