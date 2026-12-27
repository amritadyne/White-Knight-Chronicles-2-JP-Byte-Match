#include "wkc2.h"
#include "wkc2.h"
struct E { char z[24]; u16 n, at; }; struct TT { E* e; }; struct L { u16 h; u16 y; int w[2]; TT* t; E* first() { if (!h) return 0; return &t->e[h - 1]; } E* next(E* p) { if (!p->n) return 0; return &t->e[p->n - 1]; } }; struct S { char z[4160]; L l; };
extern "C" { static void __attribute__((noinline)) stub_001678cc(S* p0, int p1, E* p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" { static void __attribute__((noinline)) stub_001649f4(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_00168118(S* s) { for (E* e = s->l.first(); e;) { E* n = e->n ? &s->l.t->e[e->n - 1] : 0; stub_001678cc(s, 0, e, 0); e = n; } stub_001649f4(s); }
