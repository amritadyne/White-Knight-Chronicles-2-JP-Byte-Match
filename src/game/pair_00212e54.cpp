#include "wkc2.h"
struct E { int z; int k; char p[376]; }; struct S { char p[280]; s16 n; char q[118]; E e[8]; E* find(int x) { for (int i = 0; i < n; i++) if (e[i].k == x) return &e[i]; return 0; } };
extern "C" E* fn_00212e54(S* s, int x) { E* e = s->e; for (int i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
