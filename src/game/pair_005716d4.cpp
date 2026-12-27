#include "wkc2.h"
struct P3 { int x, y, z; }; struct R { P3 v; int w; }; struct E { R f[29]; }; struct K { char p[29948]; E e[4]; }; struct S { K* k; };
extern "C" void fn_005716d4(S* s, int i, int j, P3* o) { *o = s->k->e[i].f[j].v; }
