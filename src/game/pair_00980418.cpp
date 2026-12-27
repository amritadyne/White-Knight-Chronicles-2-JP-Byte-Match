#include "wkc2.h"
extern "C" struct E { int a, k; char q[28]; }; struct S { char p[524]; E e[256]; }; extern "C" E* fn_00980418(S* s, int x) { E* e = s->e; for (s16 i = 0; i < 256; i++, e++) { if (e->k && e->k == x) return e; } return 0; }
