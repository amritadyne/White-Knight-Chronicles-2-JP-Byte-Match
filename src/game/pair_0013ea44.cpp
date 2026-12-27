#include "wkc2.h"
struct W { char p[2012]; volatile u32 f; }; struct K { char p[21216]; W o; }; struct M { char p[856012]; K* k; char q[1248]; int x; W* w() { return k ? &k->o : 0; } }; struct G { char p[128]; M* m; };
extern G* g_014a54b8; struct S { int z[7]; u32 d; }; extern "C" void fn_001411e0(void*, u32); 
extern "C" void fn_0013ea44(S* s) { M* m = g_014a54b8->m; W* w = m->w(); if (w && (w->f & 2)) { if (w->f & 4) fn_001411e0(&m->x, s->d); } }
