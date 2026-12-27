#include "wkc2.h"
struct E { int z; int k; u16 v; char q[74]; }; struct S { u16 n; char p[30]; E e[1]; E* at(int i) { return &e[i]; } };
extern "C" int fn_002bdeb0(int k, S* s) { for (u16 i = 0; i < s->n; i++) if (s->e[i].k == k) return s->e[i].v; return 0xffff; }
