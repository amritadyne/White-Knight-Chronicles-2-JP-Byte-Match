#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[4]; Mm* m; char p1[60]; int k; int z9; u32 id; };
extern "C" void fn_0004fbe4(Mm*, void*, u32, float, float, int);
extern "C" int fn_007e3244(S* s, int k) { Mm* m = s->m; if (!m) return -1; void* h = m->h; if (s->k == 4 || (s->k & 0x3e0)) return 0; if (s->id == 0) return 0; fn_0004fbe4(m, h, s->id, k ? 1.0f : 0.0f, 0.3f, 1); return 0; }
