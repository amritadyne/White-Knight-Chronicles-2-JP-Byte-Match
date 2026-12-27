#include "wkc2.h"
typedef unsigned long long u64;
struct Ma { u32 a, b, c, d; u64 k; int f; u32 p; char n[8]; }; struct Ca { u32 a; int f; u64 k; char n[8]; }; struct Cv { int m_0; u32 m_4, m_8; int m_12; };
static inline int mc(u32* o, Ma* a) { register u32* r3 __asm__("3") = o; register Ma* r4 __asm__("4") = a; register u32 r11 __asm__("11") = 100; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11), "+r"(r4) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline int cc(u32* o, u32 m, Ca* a) { register u32* r3 __asm__("3") = o; register u32 r4 __asm__("4") = m; register Ca* r5 __asm__("5") = a; register u32 r11 __asm__("11") = 105; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11), "+r"(r4), "+r"(r5) : : "r0", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline void mi(Ma& a) { a.a = 2; a.b = 32; a.c = 512; a.d = 8192; a.k = 0; a.f = 0; a.n[0] = 0; } static inline void ci(Ca& a) { a.a = 512; a.k = 0; a.f = 0; a.n[0] = 0; }
static void __attribute__((noinline)) stub_00aac898(Cv*) { __asm__ volatile ("" : : : "memory"); }
int f(Cv* p) { Ca c; Ma m; p->m_0 = 0; p->m_4 = 0; p->m_8 = 0; p->m_12 = 0; mi(m); ci(c); if (mc(&p->m_4, &m) == 0 && cc(&p->m_8, p->m_4, &c) == 0) { p->m_0 = 1; return 1; } stub_00aac898(p); return 0; }
// as ._Z1fP2Cv 00aac920
