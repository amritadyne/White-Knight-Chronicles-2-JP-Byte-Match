#include "wkc2.h"
struct E { char p[68]; int k; int q[2]; }; struct S { E* e; u16 m, n; E* find(int x) { for (int i = 0; i < n; i++) if (e[i].k == x) return &e[i]; return 0; } };
extern "C" E* fn_0099d3d4(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
