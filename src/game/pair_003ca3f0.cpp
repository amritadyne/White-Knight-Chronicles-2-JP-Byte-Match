#include "wkc2.h"
struct E { u16 a, b; }; struct Q { char p[9032]; E e[30]; }; struct S { int z; Q* q; };
static inline u32 mx(E* e) { u32 r = 0; if (e) { for (int i = 0; i < 30; i++) if (e[i].a) { if (r < e[i].b) r = e[i].b; } } return r; }
extern "C" int fn_003ca3f0(S* s) { E* e = s->q->e; if (!e) return 0; u32 r = 0; for (int i = 0; i < 30; i++, e++) if (e->a && e->b > r) r = e->b; return r; }
