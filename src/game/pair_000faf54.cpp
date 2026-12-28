#include "wkc2.h"
struct E { u32 a, b, c, d; bool f; char z[3]; }; struct F { u32 a[5]; }; struct S { char p[856464]; E e[15]; };
extern "C" {
extern "C" int fn_000faf54(S* s, const E* p) { if (!p) return 0; int i; for (i = 0; i < 15; i++) { if (!s->e[i].f) { *(F*)&s->e[i] = *(const F*)p; return 1; } } return 0; }
}
