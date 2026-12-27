#include "wkc2.h"
struct E { u8 k; char p[83]; }; struct G { E e[30]; char p[224]; }; struct S { char p[228]; G g[5]; };
extern "C" E* fn_003f9f6c(S* s, s16 i, u8 k) { if ((u16)i > 4) return 0; E* e = s->g[i].e; for (u16 j = 0; j < 30; j++, e++) if (e->k == k) return e; return 0; }
