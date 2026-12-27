#include "wkc2.h"
struct E { int a, b, p[10], k, q[3]; bool on() { return b || a; } }; struct S { E e[20]; E* at(int i) { if (i < 0 || i >= 20) return 0; return &e[i]; } };
extern "C" E* fn_00127278(S* s, int x) { for (int i = 0; i < 20; i++) { E* e = &s->e[i]; if (e->on() && e->k == x) return e; } return 0; }
