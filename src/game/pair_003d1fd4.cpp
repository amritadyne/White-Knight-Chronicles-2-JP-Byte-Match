#include "wkc2.h"
struct E { u32 a, b, z; u16 c, y; u16 d; u16 w; u32 v; }; struct T0 { char p[6160]; int n; u32 y; E e[4]; E* end() { return &e[n]; } }; struct S { u32 z; T0* t; }; extern "C" static E* __attribute__((noinline)) stub_003d1e74(S* p0, u32 p1, u32 p2) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" S* fn_003d1fd4(S* s, u32 a, u32 b, int c, u16 d) { if (!s->t) return (S*)(0); E* e = stub_003d1e74(s, a, b); if (!e) return (S*)(0); for (E* q = s->t->end(); e < q && e->a == a && e->b == b; e++) if (e->c == c && e->d == d) return (S*)(e); return (S*)(0); }
}
