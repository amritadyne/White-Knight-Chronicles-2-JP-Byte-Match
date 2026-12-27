#include "wkc2.h"
struct P3 { int x, y, z; }; struct R { int w; P3 v; }; struct E { R f[12]; char p[12]; }; struct K { char p[3176]; E e[4]; }; struct S { K* k; };
extern "C" void fn_005718d0(S* s, int i, int j, P3* o) { s->k->e[i].f[j].v = *o; }
