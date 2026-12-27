#include "wkc2.h"
struct E { int a, k, b[3]; u8 f; void set(int x) { if (k == x) f = 1; } }; struct S { char p[1168]; E e[32]; };
extern "C" void fn_00142590(S* s, int x) { for (int i = 0; i < 32; i++) { E* e = &s->e[i]; if (e->k == x) e->f = 1; } }
