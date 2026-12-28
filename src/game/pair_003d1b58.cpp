#include "wkc2.h"
struct E { u32 z[2]; void* k; char p[54]; u16 h; char q[12]; }; struct U { char p[15384]; int n; u32 z; E e[1]; }; struct S { u32 z; U* u; }; extern "C" static E* __attribute__((noinline)) stub_003d192c(S* p0, void* p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" u32 fn_003d1b58(S* s, void* k, u16 h) { E* e = stub_003d192c(s, k); if (!e) return 0; u32 n = 0; E* x = &s->u->e[s->u->n]; for (; e < x; e++) { if (e->k != k) break; if (!h || e->h == h) n++; } return n; }
}
