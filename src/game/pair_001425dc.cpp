#include "wkc2.h"
struct E { int a, k, b[6]; u8 f; }; struct S { char p[16]; E e[32]; };
extern "C" void fn_001425dc(S* s, int x) { for (int i = 0; i < 32; i++) { E* e = &s->e[i]; if (e->k == x) e->f = 1; } }
