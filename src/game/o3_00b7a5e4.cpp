extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ct_00b7a5e4 { u32 a, b; }; struct Gq_00b7a5e4 { char z[664]; Ct_00b7a5e4* c; char z2[2224-668]; u32 g1, g2; }; Gq_00b7a5e4 g __asm__("lbl_01551208");
extern "C" { u32* fn_0105ad88(u32); Ct_00b7a5e4* fn_01058d68(); int fn_0105aba8(u32, u32*); int fn_00bcc1d0(const char*, ...); int fn_00bcdc80(const char*); static __attribute__((noinline)) void stub_fn_00b795c8() { stub_any(); } }
struct T_00b7a5e4 { u32 z[12]; u32 w; bool b; };
static inline void slp(u32 us) { register u64 n __asm__("11") = 141; register u64 a __asm__("3") = us; __asm__ volatile("sc" : "+r"(a), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "cr0", "cr1", "cr5", "cr6", "cr7", "ctr", "xer", "memory"); }
static inline bool gt(T_00b7a5e4* t, u32* p) { return t->w > *p; }
void f_00b7a5e4(T_00b7a5e4* t) { if (!t->b) return; u32 i = 0; while (gt(t, fn_0105ad88(72))) { g.c = fn_01058d68(); slp(50); i++; if (i >= 20000) { fn_0105aba8(g.c->b, &g.g1); fn_0105aba8(g.c->a, &g.g2); if (i == 20000) { fn_00bcc1d0("get=%u(%u) ", g.g1, g.c->b); fn_00bcc1d0("put=%u(%u)\n", g.g2, g.c->a); fn_00bcdc80("call cellGcmDumpGraphicsError"); stub_fn_00b795c8(); } } } t->b = false; }
// as ._Z10f_00b7a5e4P10T_00b7a5e4 00b7a5e4
