#include "wkc2.h"
struct E { int a, k, b, c; }; struct S { E e[256]; };
extern "C" int fn_009a5360(S* s, int x) { E* e = s->e; for (int i = 0; i < 256; i++, e++) { if (e->k && e->k == x) return 0; } return 1; }
