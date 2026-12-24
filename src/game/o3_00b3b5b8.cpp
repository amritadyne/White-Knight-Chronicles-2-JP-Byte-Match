extern "C" void stub_any();
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b3b5b8 { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b3b5b8 { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b3b5b8 { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b3b5b8 { N_00b3b5b8* nx; }; struct M_00b3b5b8 { u8 a, b; };
struct Sp_00b3b5b8 { u32* p; u32 i, n; Sem_00b3b5b8 s; Mx_00b3b5b8 m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 r = p[i++]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp_00b3b5b8 { u32 v, c; N_00b3b5b8* hd; Sem_00b3b5b8 s; Mx_00b3b5b8 m; N_00b3b5b8* get2(u32* o) { N_00b3b5b8* n = get(); *o = v; return n; } N_00b3b5b8* get() { s.wait(); if (!hd) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N_00b3b5b8* r = hd; hd = r->nx; m.unlock(); return r; } void put(N_00b3b5b8* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
extern "C" int fn_00b3970c(void*, void*, int); extern "C" int fn_00b3254c(void*, void*, u32, int);
struct T_00b3b5b8 { int x[10]; Sp_00b3b5b8 sp;  };
struct U_00b3b5b8 { int x[48]; Lp_00b3b5b8 a; Lp_00b3b5b8 b; };
N_00b3b5b8* f_00b3b5b8(U_00b3b5b8* t, u32* o, bool k) { N_00b3b5b8* n = t->a.get2(o); u32 s = *o - 128; if (k && s > 24576) s = 24576; fn_00b3254c(n, (char*)n + 128, s, 0); return n; }
// as ._Z10f_00b3b5b8P10U_00b3b5b8Pjb 00b3b5b8
