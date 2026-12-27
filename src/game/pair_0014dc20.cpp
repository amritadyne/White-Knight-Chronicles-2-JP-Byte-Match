#include "wkc2.h"
struct X;
extern "C" { static X* __attribute__((noinline)) stub_0014dba0(void* a0, u32 a1) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
struct X { bool z[16]; volatile int st; int v; }; struct S { char z[3848]; int m; };
inline int lk(u32 m) { register unsigned long long r4 __asm__("4") = 0; register unsigned long long r3 __asm__("3") = m; register unsigned long long r11 __asm__("11") = 102; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3;}
static inline int ul(u32 m) { register unsigned long long r3 __asm__("3") = m; register unsigned long long r11 __asm__("11") = 104; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
extern "C" int fn_0014dc20(S* s, int id, int* o, int any) { *o = -1; if (id == 0) return 0; if (!s->m) return 0; u32 m = s->m; int r; lk(m); X* x = stub_0014dba0(s, id); if (!x || (x->st != 4 && (!any || (2 != x->st && x->st != 3)))) r = 0; else { *o = x->v; r = 1; } ul(m); return r; }
