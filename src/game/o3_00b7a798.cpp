extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc3(u64 a0, u64 a1, u64 a2, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }

static inline int sp2(u32 a0, u32 a1, int k) { register u32 p0 __asm__("3") = a0; register u32 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)p0; }
static inline int sp3(u32 a0, u32 a1, u32 a2, int k) { register u32 p0 __asm__("3") = a0; register u32 p1 __asm__("4") = a1; register u32 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)p0; }
struct Ma_00b7a798 { u32 p, r, s, a; u64 k; int f; u32 pad; char n[8]; };
struct Ca_00b7a798 { u32 s; int f; u64 k; char n[8]; };
extern "C" { void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); void fn_00b89760(void*); void fn_00b89cb4(void*); }
struct Cs_00b7a798 { u32 cv, mx; inline void in() { u32* q = &cv; Ma_00b7a798 ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; ma.k = 0; ma.f = 0; ma.n[0] = 0; sp2((u32)(q + 1), (u32)&ma, 100); Ca_00b7a798 ca; ca.s = 512; ca.k = 0; ca.f = 0; ca.n[0] = 0; sp3((u32)q, mx, (u32)&ca, 105);  } };
struct Gg_00b7a798 { u32 z0; Cs_00b7a798 c; u32 z1[17]; u32 p80[73]; u32 p372[73]; u32 z2[392]; u8 a, b; };
Gg_00b7a798 g __asm__("lbl_01551208");
extern u64 g1 __asm__("lbl_01557108"), g2 __asm__("lbl_01557118"); extern u32 v1 __asm__("lbl_01557110"), v2 __asm__("lbl_0155711c");
void f_00b7a798(int a0, int a1) { if (a0 == 1) { if (a1 != 65535) return; fn_00bc8050(&g.a); fn_00bc8060(&g.b); fn_00b89760(g.p80); fn_00b89760(g.p372); g.c.in(); if (++g1 == 1) v1 = 0; if (++g2 == 1) v2 = 0;  } else if (a0 == 0) { if (a1 != 65535) return; sc1(g.c.mx, 101); sc1(g.c.cv, 106); fn_00b89cb4(g.p372); fn_00b89cb4(g.p80); fn_00bc8070(&g.b); fn_00bc8080(&g.a);  } }
// as ._Z10f_00b7a798ii 00b7a798
