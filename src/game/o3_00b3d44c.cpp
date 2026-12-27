extern "C" void stub_any();
// the function starts at 4 mod 16 in the original file

#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b3d44c { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b3d44c { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b3d44c { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b3d44c { N_00b3d44c* nx; }; struct M_00b3d44c { u8 a, b; };
struct Sp_00b3d44c { u32* p; u32 i, n; Sem_00b3d44c s; Mx_00b3d44c m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 r = p[i++]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp_00b3d44c { u32 sz() const { return v; } N_00b3d44c* gn(u32* o) { N_00b3d44c* r = get(); *o = v; return r; } u32 v, c; N_00b3d44c* hd; Sem_00b3d44c s; Mx_00b3d44c m; N_00b3d44c* get() { s.wait(); if (!hd) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N_00b3d44c* r = hd; hd = r->nx; m.unlock(); return r; } void put(N_00b3d44c* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
#define TR __asm__ volatile ("tw 31,1,1");
static inline void CK(bool b) { if (!b) TR }
struct Cm_00b3d44c { u32 a, end, cur; };
struct Bk_00b3d44c { Bk_00b3d44c* nx; char z[60]; u32 m_64; void* m_68; u8 m_72; char y[55]; char d[4]; };
extern "C" { void fn_00b3254c(Bk_00b3d44c*, void*, u32, int); int fn_00bcdf50(Cm_00b3d44c*, u32); u32* fn_00bcdf60(); int fn_01058cc8(const void*, u32*); void fn_00ae3564(Cm_00b3d44c*, u32); void fn_00ae33f8(Cm_00b3d44c*); }
extern Cm_00b3d44c* g_015502b0_;
struct Pl_00b3d44c { bool m_0, m_1, m_2; void* m_4; u32 m_8; Bk_00b3d44c* m_12; u32 m_16; char z[172]; Lp_00b3d44c m_192; };
Bk_00b3d44c* f_00b3d44c(Pl_00b3d44c* p, u32 k) { CK(!p->m_2 && p->m_12 == 0); Lp_00b3d44c* q = &p->m_192; Bk_00b3d44c* r = (Bk_00b3d44c*)q->get(); u32 n = q->v; u32 sz = n - 128; if (k && sz > 24576) sz = 24576; fn_00b3254c(r, r->d, sz, 0); r->m_72 = k; Cm_00b3d44c* g = g_015502b0_; if (g->end - g->cur <= 31) fn_00bcdf50(g, 48); void* l = fn_00bcdf60(); r->m_68 = l; u32 o; fn_01058cc8(l, &o); fn_00ae3564(g_015502b0_, o); fn_01058cc8(fn_00bcdf60(), &r->m_64); fn_00ae33f8(g_015502b0_); p->m_12 = r; p->m_16 = n; p->m_2 = 1; return r; }
// as ._Z10f_00b3d44cP11Pl_00b3d44cj 00b3d44c
