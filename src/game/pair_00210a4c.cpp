#include "wkc2.h"
struct E { u8 a; int k; char q[136]; }; struct S { E e[32]; };
extern "C" int fn_00210a4c(S* s, int x) { E* e = s->e; for (int i = 0; i < 32; i++) { E* p = e; e++; if (p->k == x) return p->a; } return 0; }
