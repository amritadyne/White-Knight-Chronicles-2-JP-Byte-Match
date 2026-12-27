#include "wkc2.h"
struct F { int x, y, z, w; }; struct E { F a, b; }; struct S { int z[5]; long n; E e[16]; };
extern "C" int fn_004d5548(S* s, const E* v) { int n = s->n; if (n > 15) return -1; s->e[n] = *v; s->n = n + 1; return 0; }
