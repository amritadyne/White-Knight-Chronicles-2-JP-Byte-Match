#include "wkc2.h"
struct E { char p[32]; u32 f; }; struct G { char p[30992]; E e[11]; char q[5]; u8 n; }; extern "C" G* g_0023d728_0;
extern "C" {
extern "C" int fn_0023d728() { G* g = g_0023d728_0; int n = g->n; E* e = g->e; for (int i = 0; i != n; i++, e++) e->f |= 0x20000000; return 1; }
}
