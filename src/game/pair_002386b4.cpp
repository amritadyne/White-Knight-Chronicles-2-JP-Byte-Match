#include "wkc2.h"
struct E { int z; int k; char p[28]; }; struct G { char p[30992]; E e[11]; char q[5]; u8 n; }; extern G* g_002386b4_0;
extern "C" E* fn_002386b4(int x) { G* g = g_002386b4_0; E* e = g->e; for (u32 i = 0; i < g->n; i++, e++) if (e->k == x) return e; return 0; }
