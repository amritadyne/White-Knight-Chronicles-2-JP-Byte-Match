#include "wkc2.h"
struct S { u32 a[21]; char p[4070]; u8 n; };
extern "C" {
extern "C" u32 fn_0049d4b4(S* s) { int n = s->n - 1; if (n < 0) return 0; u32 t[7] = {s->a[0], s->a[8], s->a[16], s->a[4], s->a[12], s->a[20]}; u32* q = t; return q[n]; }
}
