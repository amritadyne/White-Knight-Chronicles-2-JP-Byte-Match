#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; int z[2]; }; struct K { u32 k; }; struct R { E* p; };struct S { char p0[2868]; E* e; char p1[2]; u16 n; };
extern "C" u8 fn_004314b0(R*, u32);
extern "C" E* fn_0042dc0c(S* s, K** k) { __typeof__(s->e) x_1 = s->e; E* e = x_1; for (u32 i = 0; i < s->n; i++, e++) { R r = { e }; int x_0 = fn_004314b0(&r, (*k)->k); if (x_0) return e;} return 0;}
