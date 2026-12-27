#include "wkc2.h"
struct E { int k; char p[24]; }; struct K { char p[22328]; E e[128]; E* g(int i) { return &e[i]; } }; struct S { K* k; E* g(int i) { return &k->e[i]; } };
extern "C" E* fn_00577884(S* s, int x) { K* k = s->k; int i = 0; while (i < 128) { E* e = k->g(i++); if (e->k == x) return e; } return 0; }
