#include "wkc2.h"
struct E { u32 z[2]; u32 a, b; char p[40]; u32 c; char q[20]; }; struct L { char p[15384]; int n; u32 z; E e[1]; }; struct S { u32 z; L* l; }; extern "C" static E* __attribute__((noinline)) stub_003d1624(S* p0, u32 p1, u32 p2) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" S* fn_003d1858(S* s, u32 a, u32 b, u32 c) { if (!s->l) return (S*)(0); E* e = stub_003d1624(s, a, b); if (!e) return (S*)(0); L* l = s->l; E* n = &l->e[l->n]; while (e < n) { if (e->a != a || e->b != b) return (S*)(0); if (e->c == c) return (S*)(e); e++; } return (S*)(0); }
}
