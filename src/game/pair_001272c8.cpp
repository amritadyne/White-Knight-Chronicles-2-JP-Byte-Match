#include "wkc2.h"
struct E { char p[44]; u32 a, b; char q[12]; }; struct S { E e[20]; }; extern "C" static E* __attribute__((noinline)) stub_00127278(S* p0, u32 p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" E* fn_001272c8(S* s, u32 a, u32 b) {  E* r = stub_00127278(s, b); if (r) return r; for (int i = 0; i < 20; i++) { E* e = &s->e[i]; if (!e->b) { e->b = b; e->a = a; return e; } } return 0;  }
}
