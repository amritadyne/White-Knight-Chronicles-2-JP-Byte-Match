#include "wkc2.h"
extern "C" { int fn_00bcc1d0(const char*, ...); int fn_0105afe8(void*, void*); int fn_0105b1e8(void*, void*, void*); }
struct MA_00b32aec { u32 p, r; char nm[8]; }; struct CA_00b32aec { char nm[8]; }; struct SA_00b32aec { u32 p, s; u64 k; int fl; u32 pad; char nm[8]; };
struct Mx_00b32aec { u64 x[3]; }; struct Cv_00b32aec { u32 x[2]; };
static inline int sc4(u64 a1, u64 a2, u64 a3, u64 a4, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 p3 __asm__("5") = a3; register u64 p4 __asm__("6") = a4; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(p3), "+r"(p4), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Q_00b32aec { u32 z[6]; int n; int rd; Mx_00b32aec m1, m2; Cv_00b32aec c1, c2; int cnt; u32 sem; };
void f_00b32aec(Q_00b32aec* q, int n) { q->rd = 0; q->n = n - 1; q->cnt = 0;MA_00b32aec m; m.p = 2; m.r = 32; m.nm[0] = 0; int r = fn_0105afe8(&q->m1, &m); if (r) fn_00bcc1d0("sys_lwmutex_create failed: %d\n", r); fn_0105afe8(&q->m2, &m); CA_00b32aec c1; c1.nm[0] = 0; CA_00b32aec c2; c2.nm[0] = 0; fn_0105b1e8(&q->c1, &q->m2, &c1); fn_0105b1e8(&q->c2, &q->m2, &c2); SA_00b32aec s; s.p = 2; s.s = 512; s.k = 0; s.fl = 0; s.nm[0] = 0; sc4((u32)&q->sem, (u32)&s, 0, (int)(n - 1), 90); }
// as ._Z10f_00b32aecP10Q_00b32aeci 00b32aec
