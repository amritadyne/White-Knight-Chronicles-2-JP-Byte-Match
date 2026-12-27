#include "wkc2.h"
struct E { int k; char p[380]; }; struct T { E e[8]; int find(int x, int n) { for (int i = 0; i < n; i++) if (e[i].k == x) return i; return -1; } }; struct S { char p[280]; s16 n; char q[118]; T t; };
extern "C" int fn_00212ea8(S* s, int x) { const E* e = s->t.e; for (int i = 0; i < s->n; i++, e++) if (e->k == x) return i; return -1; }
