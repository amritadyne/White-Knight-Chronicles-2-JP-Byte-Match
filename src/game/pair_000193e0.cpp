#include "wkc2.h"
#include "wkc2_vmath.h"
struct E { int z; int k; char z0[26]; u8 on; char z1[13]; vf4 v; char z2[48]; }; struct S { char z[5344]; E a[3]; char z1[64]; E b[128]; int c; };
extern "C" int fn_000193e0(S* s, int k) { for (int i = 0; i < 128; i++) if (s->b[i].on && s->b[i].k == k) return 1; for (int i = 0; i < 3; i++) if (s->a[i].on && s->a[i].k == k) return 1; return 0; }
