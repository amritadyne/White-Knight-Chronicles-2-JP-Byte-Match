#include "wkc2.h"
struct E { u32 c; u32 y; u32 a; u32 b; char p[64]; }; struct TB { char p[15384]; int n; u32 y; E e[1]; }; struct S { u32 z; TB* t; }; extern "C" static E* __attribute__((noinline)) stub_003d1624(S* p0, u32 p1, u32 p2) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" S* fn_003d1784(S* s, u32 a, u32 b, u32 c) { if (!s->t) return (S*)(0); E* e = stub_003d1624(s, a, b); if (!e) return (S*)(0); TB* t = s->t; E* z = t->e + t->n; for (; e < z; e++) { if (e->a != a) return (S*)(0); if (e->b != b) return (S*)(0); if (e->c == c) return (S*)(e); } return (S*)(0); }
}
