#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_005b59cc(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
#define RT E*
struct E { char p[16]; u8 b; char q[31]; int n; int on() { return b; } };
struct L { E e[128]; int h, z, n; RT first() { if (h < 0 || !n) return 0; return (RT)&e[h]; } RT next(E* p) { if (p->n < 0) return 0; return (RT)&e[p->n]; } };
struct B { char p[2056]; int k; }; struct S { L l; B b; };
extern "C" void fn_005b5c5c(S* s) { B* b = &s->b; __builtin_memset(b, -1, 2060); b->k = 0; for (E* e = (E*)s->l.first(); e; e = (E*)s->l.next(e)) { if (e->on() && e->b <= 28) stub_005b59cc(s, e); } }
