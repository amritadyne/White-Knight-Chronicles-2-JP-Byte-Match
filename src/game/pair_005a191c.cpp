#include "wkc2.h"
extern "C" struct T { u8 k; int v; char p[14]; u16 h[5]; }; struct T2 { int z; int v; }; struct S { T* t; }; extern "C" void fn_005a191c(S* s, T2* t) { T* p = s->t; if (p->k) return; p->v = t->v; for (int i = 0; i < 5; i++) p->h[i] = 0; }
