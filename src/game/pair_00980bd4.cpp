#include "wkc2.h"
#include "wkc2.h"
struct E { char z[64]; u32 f; int z1; float t; int z2; }; struct S { S() {} char p0[52320]; E e[32]; int n; };

extern "C" int fn_00980bd4(S* s, float dt) { int k = s->n; for (int i = 0; i < 32; i++) { k--; if (k < 0) k = 31; E* e = (k + s->e); if (e->f & 1) { float t = e->t - dt; if (t <= 0.0f) { t = 0.0f; e->f &= ~1; } e->t = t; } } return 1; }
