#include "wkc2.h"
#include "wkc2.h"
struct R { int z; long id; }; struct S { char p0[1000]; int m; char p1[13468]; int t[61]; int a, b; };
extern "C" { R* fn_00043548(int*, int); void fn_000436f8(int*, u32); void fn_0004369c(int*, u32, int); }
extern "C" void fn_006b0434(S* s, int k, int v) { int* m = &s->m; R* r = fn_00043548(m, s->t[k]); if (r) { s->b = s->a; s->a = k; fn_000436f8(m, r->id); fn_0004369c(m, r->id, v); } }
