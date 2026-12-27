#include "wkc2.h"
struct O { int z[12]; int* p; u16 a, b; }; struct E { int z[3]; u16 y, n; O* o; }; struct H { int z[3]; int i; E* e; }; extern H* g_0043389c_0;
extern "C" int fn_0043389c() { H* h = g_0043389c_0; E* e = &h->e[h->i]; O* o = e->o; if (o && o->p && !o->b && o->a && *o->p) o->b = 1; e->n++; return 1; }
