#include "wkc2.h"
struct S { char p[4512]; void* q; u32 z; bool f:1; u64 r:63; char t[6]; u16 a; char w[4]; int st; int v; }; struct K { char p[20]; float x, y; };
extern "C" {
extern "C" void fn_0083da0c(S* s, K* k) { if (!s->f || !s->q || !k) { s->a = 0; return; } bool m = false; if (k->x > 0.5f) { m = true; s->a = ((short)s->a + 4) % 360; } else if (k->x < -0.5f) { m = true; s->a -= 4; if ((short)s->a < 0) s->a += 360; } if (k->y > 0.5f || k->y < -0.5f || m) { if (s->st == 1) s->v = 0; } }
}
