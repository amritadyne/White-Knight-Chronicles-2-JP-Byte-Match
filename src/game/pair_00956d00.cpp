#include "wkc2.h"
struct E { E() {} union { u64 q; int k; }; u64 a, b; }; struct S { char p[2536]; E e[32]; };
extern "C" void fn_00956d00(S* s, const E* v) { if (!v) return; __typeof__(v->k) x_2 = v->k; u32 x_1 = x_2; __typeof__(x_1) x_0 = v->k; if (x_0 == 0) return; for (E* e = s->e; e < s->e + 32; ++e) if (!e->k) { *e = *v; return; }}
