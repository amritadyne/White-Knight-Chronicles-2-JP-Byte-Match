#include "wkc2.h"
struct E { int k; char p[32]; }; struct G { char p[30992]; E e[11]; char q[5]; u8 n; }; extern G* g_00238658_0;
extern "C" E* fn_00238658(int x) { G* g = g_00238658_0; E* e = g->e; for (u32 i = 0; i < g->n; i++, e++) if (e->k == x) return e; return 0; }
