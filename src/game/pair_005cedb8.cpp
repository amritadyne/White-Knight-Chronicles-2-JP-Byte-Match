#include "wkc2.h"
struct E { float v; int a, b; }; struct S { char p[328]; E e[3]; };
extern "C" void fn_005cedb8(S* s, float v, s16 i) { if (i == -1) { E* p = s->e; p->v = v; p++; p->v = v; p++; p->v = v; return; } if ((u16)i > 2) return; s->e[i].v = v; }
