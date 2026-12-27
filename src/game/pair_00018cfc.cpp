#include "wkc2.h"
struct E { int k; char p[14]; u8 on; char q[93]; }; struct S { char p[5360]; E e[3]; };
extern "C" int fn_00018cfc(S* s, int k) { for (int i = 0; i < 3; i++) if (s->e[i].on && s->e[i].k == k) return 1; return 0; }
