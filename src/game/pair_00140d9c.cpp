#include "wkc2.h"
struct E { int a, b, c, d; }; struct S { E z; E e[6]; bool has(int a, int b) { E* p = e; E* n = e + 6; for (; n > p; p++) if (p->b == b && p->a == a) return true; return false; } };
extern "C" int fn_00140d9c(S* s, int a, int b) { E* e = s->e; E* n = s->e + 6; if (e < n) { do { if (e->b == b && e->a == a) return 1; e++; } while (n > e); } return 0; }
