#include "wkc2.h"
struct S { int z; int a, b, c, d; char p[228]; volatile int st; };
extern "C" void fn_0014ffc0(void* a, void* b, S* s) { if (s->st == 2) s->a = 2; else if (s->st == 4) { if (s->b == 3) s->b = 2; } else if (s->st == 6) { if (s->c == 3) s->c = 2; } else if (s->st == 8) { if (s->d == 3) s->d = 2; } }
