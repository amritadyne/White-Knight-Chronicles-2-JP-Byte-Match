extern "C" void stub_any();
// the function starts at 4 mod 16 in the original file

#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N { N* nx; }; struct M { u8 a, b; };
struct Sp { u32* p; u32 i, n; Sem s; Mx m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 r = p[i++]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp { u32 sz() const { return v; } N* gn(u32* o) { N* r = get(); *o = v; return r; } u32 v, c; N* hd; Sem s; Mx m; N* get() { s.wait(); if (!hd) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N* r = hd; hd = r->nx; m.unlock(); return r; } void put(N* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
#define TR __asm__ volatile ("tw 31,1,1");
static inline void CK(bool b) { if (!b) TR }
struct Cm { u32 a, end, cur; };
struct Bk { Bk* nx; char z[60]; u32 m_64; void* m_68; u8 m_72; char y[55]; char d[4]; };
extern "C" { void fn_00b3254c(Bk*, void*, u32, int); int fn_00bcdf50(Cm*, u32); u32* fn_00bcdf60(); int fn_01058cc8(const void*, u32*); void fn_00ae3564(Cm*, u32); void fn_00ae33f8(Cm*); }
extern Cm* g_015502b0_;
struct Pl { bool m_0, m_1, m_2; void* m_4; u32 m_8; Bk* m_12; u32 m_16; char z[172]; Lp m_192; };
Bk* f(Pl* p, u32 k) { CK(!p->m_2 && p->m_12 == 0); Lp* q = &p->m_192; Bk* r = (Bk*)q->get(); u32 n = q->v; u32 sz = n - 128; if (k && sz > 24576) sz = 24576; fn_00b3254c(r, r->d, sz, 0); r->m_72 = k; Cm* g = g_015502b0_; if (g->end - g->cur <= 31) fn_00bcdf50(g, 48); void* l = fn_00bcdf60(); r->m_68 = l; u32 o; fn_01058cc8(l, &o); fn_00ae3564(g_015502b0_, o); fn_01058cc8(fn_00bcdf60(), &r->m_64); fn_00ae33f8(g_015502b0_); p->m_12 = r; p->m_16 = n; p->m_2 = 1; return r; }
// as ._Z1fP2Plj 00b3d44c
