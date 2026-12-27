#include "wkc2.h"
struct E { u32 id; u16 v; }; struct S { char z[92]; u16 off; char z1[7]; u8 n; };
extern "C" int fn_0027638c(S* s, u32 k) { u32 kk = k; k = kk; E* b = (E*)((char*)s + s->off); int lo = 0; int hi = s->n - 1; while (lo <= hi) { int m = lo + (hi - lo) / 2; E* e = &b[m]; u32 id = e->id; if (k == id) return e->v; if ((u32)k < e->id) { if (m <= 0) break; hi = m - 1; } else lo = m + 1; } return 0xffff; }
