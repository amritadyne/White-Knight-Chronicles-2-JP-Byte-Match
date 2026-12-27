#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0057d9d8(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
#define RT E*
struct E { char z[4]; u32 b; char q[112]; int n; int on() { return b; } }; struct L { E e[256]; int h, z, n; RT first() { if (h < 0 || !n) return 0; return (RT)&e[h]; } RT next(E* p) { if (p->n < 0) return 0; return (RT)&e[p->n]; } }; struct B { char p[4104]; int k; }; struct S { char p[236]; L l; B b; };
extern "C" void fn_0057dc68(S* s) { B* b = &s->b; __builtin_memset(b, -1, 4108); b->k = 0; for (E* e = (E*)s->l.first(); e; e = (E*)s->l.next(e)) { if (e->on() && e->b <= 31) stub_0057d9d8(s, e); } }
