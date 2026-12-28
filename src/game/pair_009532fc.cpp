#include "wkc2.h"
struct E { void* a; u32 b; float t; }; struct S { char p[1400]; E e[16]; u16 n; }; 
extern "C" {
extern "C" void fn_009532fc(S* s, void* a, u32 b, float t) { if (!a) return; u16 n = s->n; if (n > 7) return; E* e = &s->e[n]; e->a = a; if (!(t > 0.0f)) t = 0.2f; e->b = b; s->n = n + 1; e->t = t; }
}
