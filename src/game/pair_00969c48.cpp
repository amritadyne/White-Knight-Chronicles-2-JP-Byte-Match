#include "wkc2.h"
extern "C" struct P { char p[20]; int k; }; struct E { int a; P* p; int b, c; }; struct S { int z; E e[64]; }; extern "C" P* fn_00969c48(S* s, int k) { if (!k) return 0; E* e = s->e; for (int i = 0; i < 64; i++, e++) { P* p = e->p; if (p && p->k == k) return p; } return 0; }
