#include "wkc2.h"
struct E { u8 k, v; }; struct S { char p[332]; E e[16]; E* g(int i) { return &e[i]; } };
extern "C" E* fn_005958a8(S* s, int x) { for (int i = 0; i < 16; i++) { E* e = s->g(i); if (e->k == x) return e; } return 0; }
