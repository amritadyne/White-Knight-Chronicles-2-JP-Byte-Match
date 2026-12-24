extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_0105b268(void*);
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b3d670 { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b3d670 { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b3d670 { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void bc() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b268(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b3d670 { N_00b3d670* nx; }; struct M_00b3d670 { u8 a, b; char x[102]; u32 c; int y; };
struct Sp_00b3d670 { u32* p; u32 i, n; Sem_00b3d670 s; Mx_00b3d670 m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 k = i++; u32 r = p[k]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp_00b3d670 { u32 v, c; N_00b3d670* hd; Sem_00b3d670 s; Mx_00b3d670 m; N_00b3d670* get() { s.wait(); if (hd == 0) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N_00b3d670* r = hd; hd = hd->nx; m.unlock(); return r; } void put(N_00b3d670* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
extern "C" { static __attribute__((noinline)) void stub_fn_00b3970c(void* a, void* b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
struct Q_00b3d670 { int x; }; struct T_00b3d670 { bool b0, b1; M_00b3d670* cur; int x8; void* x12; int x[6]; Sp_00b3d670 sp; Q_00b3d670 q; };
void f_00b3d670(T_00b3d670* t) { if (t->b1 || t->cur) { __asm__ volatile ("tw 31,1,1"); } M_00b3d670* m = (M_00b3d670*)t->sp.get(); m->a = 0; m->b = 0; stub_fn_00b3970c(&t->q, m, 112); t->b1 = true; t->cur = m; t->x12 = 0; m->c = t->x8++; }
// as ._Z10f_00b3d670P10T_00b3d670 00b3d670
