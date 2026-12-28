#include "wkc2.h"
struct E { u32 k, a, b; u16 c; u8 d, e; u32 z; }; struct S { char p[20548]; E e[30]; };
extern "C" {
extern "C" E* fn_0011d220(S* s, u32 k, u8 t, u8 c, u16 x, u32 y, u32 z) { if (!k || !c) return 0; for (int i = 0; i < 30; i++) { E* e = &s->e[i]; if (s->e[i].k == 0) { if (t == 1) { s->e[i].c = x; s->e[i].b = y; } else if (t == 2) s->e[i].a = z; s->e[i].d = c; s->e[i].e = t; s->e[i].k = k; return &s->e[i]; } } return 0; }
}
