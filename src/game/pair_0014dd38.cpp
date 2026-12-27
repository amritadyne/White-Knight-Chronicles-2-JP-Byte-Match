#include "wkc2.h"
#include "wkc2.h"
static inline void lk(u32 m) { register u64 a asm("3") = m; register u64 b asm("4") = 0; register u64 n asm("11") = 102; asm volatile("sc" : "+r"(a), "+r"(b), "+r"(n) : : "0","5","6","7","8","9","10","12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); }
static inline void ulk(u32 m) { register u64 a asm("3") = m; register u64 n asm("11") = 104; asm volatile("sc" : "+r"(a), "+r"(n) : : "0","4","5","6","7","8","9","10","12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); }
struct P { char z[16]; u32 st; }; struct E { P* p; char z[28]; }; struct S { char z[28]; E e[8]; char z1[3564]; u32 m; };
extern "C" u32 fn_0014dd38(S* s) { u32 n = 0; u32 m = s->m; if (m) { lk(m); for (int i = 0; i < 8; i++) if ((s->e + i)->p && (s->e[i].p->st == 1 || s->e[i].p->st == 2)) n++; ulk(m); } return n; }
