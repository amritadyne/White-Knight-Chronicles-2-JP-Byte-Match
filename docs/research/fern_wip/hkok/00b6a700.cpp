extern "C" void stub_any();
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc2(u64 a1, u64 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct L { u64 t; bool b; }; struct T { int x; L* l; };
int f(T* t) { L* l = t->l; if (l->b) { u64 v; sc2(l->t, (u32)&v, 44); l->b = false; } return 0; }
// as ._Z1fP1T 00b6a700
