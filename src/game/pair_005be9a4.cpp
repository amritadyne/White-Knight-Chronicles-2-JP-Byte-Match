#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_005be710(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
#define RT E*
struct E { char p[14]; u8 b; char q[27]; int n; int on() { return b; } };
struct L { E e[64]; int h, z, n; RT first() { if (h < 0 || !n) return 0; return (RT)&e[h]; } RT next(E* p) { if (p->n < 0) return 0; return (RT)&e[p->n]; } };
struct B { char p[1032]; int k; }; struct S { L l; B b; };
extern "C" void fn_005be9a4(S* s) { B* b = &s->b; __builtin_memset(b, -1, 1036); b->k = 0; for (E* e = (E*)s->l.first(); e; e = (E*)s->l.next(e)) { if (e->on() && e->b <= 10) stub_005be710(s, e); } }
