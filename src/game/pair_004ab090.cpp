#include "wkc2.h"
struct S { int n; u32 z; u32 a8; char p[12]; u32 a24; char q[12]; u32 a40; };
extern "C" {
extern "C" u32 fn_004ab090(S* s) { int n = s->n - 1; if (n < 0) return 0; u32 t[3] = {s->a8, s->a40, s->a24}; u32* q = t; return q[n]; }
}
