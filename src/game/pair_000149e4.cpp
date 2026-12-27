#include "wkc2.h"
#include "wkc2.h"
struct H { u32 f; char z[584]; u8 on; char z1[3]; }; struct I { H* h; u8 a; char z[3]; }; struct P { I it[9]; u8 k; char z[7]; char z1[804]; }; struct E { u32 id; P p; }; struct S { char z[8]; u32 m8; char z1[2]; u8 n; char z2; u8 m; char z3[15]; E* e; };
extern "C" void* fn_000149e4(S* s, u32 m, u32 id) { if (!s->n) return 0; if (!(id & s->m8)) return 0; if (!s->m) return 0; E* e = s->e; u32 n = s->n; u32 m1 = s->m - 1; for (u32 i = 0; i < n; i++, e++) { if (e->id == id) { P* p = &e->p; I* it = &p->it[p->k]; u8 a = it->a; if (a != 255 && a <= m1) { if (m & it->h[a].f) return (char*)e + 84; } } } return 0; }
