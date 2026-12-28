#include "wkc2.h"
struct K { u32 v; }; struct E { u32 k; u32 z[2]; }; struct S { char p[24]; E* e; u32 y; int hi; }; extern "C" void fn_00078d48(K*);
extern "C" {
extern "C" E* fn_0008b1c4(S* s, u32 k0) { K k; k.v = k0; fn_00078d48(&k); E* t = s->e; if (!t) return 0; int lo = 0, hi = s->hi; while (lo <= hi) { int m = (lo + hi) >> 1; E* e = &t[m]; if (e->k > k.v) hi = m - 1; else if (e->k < k.v) lo = m + 1; else return e; } return 0; }
}
