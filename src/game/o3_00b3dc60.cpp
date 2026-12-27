extern "C" void stub_any();
// the function starts at 0 mod 16 in the original file (the stub before it is one instruction)
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b3dc60 { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b3dc60 { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b3dc60 { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b3dc60 { N_00b3dc60* nx; }; struct M_00b3dc60 { u8 a, b; };
struct Sp_00b3dc60 { u32* p; u32 i, n; Sem_00b3dc60 s; Mx_00b3dc60 m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 k = i++; u32 r = p[k]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp_00b3dc60 { u32 v, c; N_00b3dc60* hd; Sem_00b3dc60 s; Mx_00b3dc60 m; N_00b3dc60* get() { s.wait(); if (hd == 0) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N_00b3dc60* r = hd; hd = hd->nx; m.unlock(); return r; } void put(N_00b3dc60* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
extern "C" { static void __attribute__((noinline)) stub_00b3970c(void*, void*, int) { __asm__ volatile ("" : : : "memory"); } }
#define TR __asm__ volatile ("tw 31,1,1");
static inline void CK(bool b) { if (!b) TR }
struct Jb_00b3dc60 { bool a, b; char z[110]; }; struct Gg_00b3dc60 { char c[8]; void add(void* j, int n); void put(Jb_00b3dc60* j) { j->a = 0; j->b = 1; stub_00b3970c(this, j, 112); } }; struct Pj_00b3dc60 { bool m_0, m_1, m_2; void* m_4; u32 m_8; void* m_12; u32 w[6]; Sp_00b3dc60 m_40; Gg_00b3dc60 m_96; char h[244]; u32 m_348; bool q1() { return m_1 || m_4 != 0; } bool q2() { return m_2 || m_12 != 0; } void one() { Jb_00b3dc60* j = (Jb_00b3dc60*)m_40.get(); j->a = 0; j->b = 1; stub_00b3970c(&m_96, j, 112); } void all() { for (u32 i = 0; i < m_348; i++) one(); } void allc() volatile { Pj_00b3dc60* t = (Pj_00b3dc60*)this; for (u32 i = 0; i < t->m_348; i++) t->m_96.put((Jb_00b3dc60*)t->m_40.get()); } };
void f_00b3dc60(Pj_00b3dc60* p) { if (p->m_0) ; else TR if (!p->m_1 && !p->m_4) ; else TR if (!p->m_2 && !p->m_12) ; else TR for (u32 i = 0; i < p->m_348; i++) p->m_96.put((Jb_00b3dc60*)p->m_40.get()); p->m_0 = 0; }
// as ._Z10f_00b3dc60P11Pj_00b3dc60 00b3dc60
