#include "wkc2.h"
struct R { u32 z[5]; int n; u16 a, b; }; struct I { u32 a, b; u16 c, d; }; struct S { u32 z[3]; void* t; }; extern "C" R* fn_00994050(void*, u32, u32);
extern "C" {
extern "C" u32 fn_00995a58(S* s, I* a) { bool ok = false; if (a && s->t) { R* r = fn_00994050(s->t, a->b, a->a); ok = true; if (r) { if (r->n == 0) { r->a = a->c; r->b = a->d; } r->n++; } ok = true; } return ok; }
}
