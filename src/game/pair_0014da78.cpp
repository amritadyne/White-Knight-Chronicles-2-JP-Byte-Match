#include "wkc2.h"
extern "C" struct E { char p[28]; int k; }; struct S { E e[8]; }; extern "C" E* fn_0014da78(S* s) { E* e = s->e; for (int i = 0; i < 8; i++, e++) { if (e->k == 0) return e; } return 0; }
