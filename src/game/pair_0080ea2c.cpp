#include "wkc2.h"
struct E { u32 k0; float f4, f8, f12, f16, f20, f24; u32 k28; }; struct S { char p[6296]; E e[1]; };
extern "C" int fn_0080ea2c(S* s, int i, u32 id, s16 a, s16 b, float t, u32 cb) { t *= 30.0f; E* e = &s->e[i]; if (t <= 1.0f) t = 1.0f; if (a < 0) a = (int)e->f4; if (b < 0) b = (int)e->f8; e->k0 = id; e->f12 = a; e->f16 = b; float db = b - (int)e->f8; float da = a - (int)e->f4; e->f24 = db / t; e->f20 = da / t; e->k28 = cb; return 1; }
