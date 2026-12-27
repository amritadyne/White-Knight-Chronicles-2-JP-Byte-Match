#include "wkc2.h"
struct E { u32 id; char p[10]; u16 n; char q[2]; u16 m; char r[4]; }; struct D { char p[6160]; int n; char q[4]; E e[1]; }; struct S { int a; D* d; };
extern "C" { static E* __attribute__((noinline)) stub_003d2130(S* a0, u32 a1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" u32 fn_003d23d0(S* s, u32 id, u16 k) { u32 c = 0; if (s->d) { E* e = stub_003d2130(s, id); if (e) { E* z = &s->d->e[s->d->n]; while (e < z && e->id == id) { if (k == 0 || e->m == k) c += e->n; e++; } } } return c; }
