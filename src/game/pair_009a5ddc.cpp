#include "wkc2.h"
extern "C" struct E { char p[44]; int k; char q[24]; }; struct S { E e[256]; }; extern "C" E* fn_009a5ddc(S* s) { E* e = s->e; for (int i = 0; i < 256; i++, e++) { if (e->k == 0) return e; } return 0; }
