#include "wkc2.h"
struct E { char p[12]; u32 a : 8, b : 1, c : 23; char q[272]; }; struct Q { char p[32]; E e[40]; }; struct S { int z; Q* q; };
extern "C" void fn_00571210(S* s, u32 i, u32 v) { if (i > 39) return; s->q->e[i].b = v; }
