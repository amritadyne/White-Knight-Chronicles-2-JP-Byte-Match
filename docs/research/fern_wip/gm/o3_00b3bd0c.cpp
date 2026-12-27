#include "wkc2.h"
extern "C" int fn_0105b268(void*);
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b3bd0c { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b3bd0c { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b3bd0c { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void bc() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b268(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b3bd0c { N_00b3bd0c* nx; }; struct M_00b3bd0c { u8 a, b; char x[102]; u32 c; int y; };
struct Sp_00b3bd0c { u32* p; u32 i, n; Sem_00b3bd0c s; Mx_00b3bd0c m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 k = i++; u32 r = p[k]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; s.post(); m.unlock(); } };
struct Lp_00b3bd0c { u32 v, c; N_00b3bd0c* hd; Sem_00b3bd0c s; Mx_00b3bd0c m; N_00b3bd0c* ge(u32& w) { N_00b3bd0c* r = get(); w = v; return r; } N_00b3bd0c* get() { s.wait(); if (hd == 0) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N_00b3bd0c* r = hd; hd = hd->nx; m.unlock(); return r; } void put(N_00b3bd0c* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
struct N2_00b3bd0c { int v; N2_00b3bd0c* nx; void* p; };
struct Q_00b3bd0c { N2_00b3bd0c* hd; N2_00b3bd0c* tl; N2_00b3bd0c* fr; int z; Mx_00b3bd0c m; Mx_00b3bd0c m2; Cv_00b3bd0c c; int cnt; N2_00b3bd0c* al() { N2_00b3bd0c* n = fr; if (!n) { __asm__ volatile ("tw 31,1,1"); } fr = n->nx; return n; } void ap(N2_00b3bd0c* n) { if (tl) { tl->nx = n; tl = n; } else { hd = n; tl = n; } } void put(void* p, int v) { m.lock(); N2_00b3bd0c* n = al(); n->v = v; n->p = p; n->nx = 0; ap(n); m2.lock(); m.unlock(); cnt++; c.bc(); m2.unlock(); } };
extern "C" void fn_00b3254c(void*, int, int, int); extern "C" { static void __attribute__((noinline)) stub_00b3970c(void*, void*, u32) { __asm__ volatile ("" : : : "memory"); } }
struct Jt { u8 a; bool b, c; u8 d; char* m_4; u32 m_8; u16* m_12; char z[232]; Lp_00b3bd0c m_248; };
void f(Jt* j) { if (!j->b || !j->m_4) __asm__ volatile ("tw 31,1,1"); if (j->c || j->m_12) __asm__ volatile ("tw 31,1,1"); u32 v; N_00b3bd0c* n = j->m_248.ge(v); fn_00b3254c(n, 0, 0, 0); char* q = j->m_4 + 8; ((char*)n)[80] = 1; stub_00b3970c(q, n, v); j->m_4 = 0; j->b = 0; }
// as ._Z1fP2Jt 00b3bd0c
