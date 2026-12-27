#include "wkc2.h"
extern "C" struct E { int k, v; }; struct S { E e[40]; }; extern "C" E* fn_00361910(S* s, int k) { if (k == 0) return 0; E* e = s->e; for (int i = 0; i < 40; i++, e++) { if (e->k == k) return e; } return 0; }
