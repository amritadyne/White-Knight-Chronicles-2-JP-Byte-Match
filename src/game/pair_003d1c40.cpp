#include "wkc2.h"
#include "wkc2.h"
struct E { int z[2]; u32 id; char p[52]; u16 m; char r[14]; }; struct D { char p[15384]; int n; char q[4]; E e[1]; }; struct S { int a; D* d; };
extern "C" { static E* __attribute__((noinline)) stub_003d192c(S* p0, u32 p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" u32 fn_003d1c40(S* s, u32 id, u16 k) { u32 c = 0; E* e = stub_003d192c(s, id); if (e) { E* z = &s->d->e[s->d->n]; while (e < z) { if (e->id != id) break; if (e->m == k) c++; e++; } } return c; }
