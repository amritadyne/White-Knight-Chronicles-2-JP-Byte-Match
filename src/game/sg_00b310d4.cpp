#include "wkc2.h"
extern "C" { int fn_00bcc1d0(const char*, ...); int fn_00bcdd50(u32, u32); int fn_00bcdc80(const char*); void fn_0105b1a8(u64); }
struct Ev_00b310d4 { u64 s, d1, d2, d3; };
static inline int rcv(u32 q, Ev_00b310d4* e, u64 to) { register u64 p1 __asm__("3") = q; register u64 p2 __asm__("4") = (u32)e; register u64 p3 __asm__("5") = to; register u64 n __asm__("11") = 130; register u64 p4 __asm__("6"); register u64 p5 __asm__("7"); __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(p3), "=r"(p4), "=r"(p5), "+r"(n) : : "r0", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); e->s = p2; e->d1 = p3; e->d2 = p4; e->d3 = p5; return p1; }
static inline int sc2(u32 a1, u32 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = (u32)a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct A_00b310d4 { u32 s; u32 q; };
void f_00b310d4(u64 a_) { A_00b310d4* a = (A_00b310d4*)(u32)a_; for (;;) { Ev_00b310d4 e; rcv(a->q, &e, 0); if (e.s == 0xfee1deadULL) { fn_00bcdc80("Finalizing the spu printf handler"); fn_0105b1a8(0); } u32 t = e.d1; int r = fn_00bcdd50(t, (u32)e.d3); r = sc2(t, r, 190); if (r) { fn_00bcc1d0("sys_spu_thread_write_spu_mb failed (%d)\n", r); fn_0105b1a8(-1); } } }
// as ._Z10f_00b310d4y 00b310d4
