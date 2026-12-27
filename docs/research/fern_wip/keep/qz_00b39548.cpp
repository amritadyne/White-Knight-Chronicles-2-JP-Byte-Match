#include "wkc2.h"
extern "C" int fn_0105b268(void*);
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b39548 { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b39548 { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b39548 { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void bc() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b268(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b39548 { N_00b39548* nx; }; struct M_00b39548 { u8 a, b; char x[102]; u32 c; int y; };
struct Sp_00b39548 { u32* p; u32 i, n; Sem_00b39548 s; Mx_00b39548 m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 k = i++; u32 r = p[k]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp_00b39548 { u32 v, c; N_00b39548* hd; Sem_00b39548 s; Mx_00b39548 m; N_00b39548* get() { s.wait(); if (hd == 0) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N_00b39548* r = hd; hd = hd->nx; m.unlock(); return r; } void put(N_00b39548* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
struct N2_00b39548 { int v; N2_00b39548* nx; void* p; };
struct Q_00b39548 { N2_00b39548* hd; N2_00b39548* tl; N2_00b39548* fr; int z; Mx_00b39548 m; Mx_00b39548 m2; Cv_00b39548 c; volatile int cnt; N2_00b39548* al() { N2_00b39548* n = fr; if (!n) { __asm__ volatile ("tw 31,1,1"); } fr = n->nx; return n; } void ap(N2_00b39548* n) { if (tl) { tl->nx = n; tl = n; } else { hd = n; tl = n; } } void fre(N2_00b39548* n) { n->nx = fr; fr = n; } void ini() { hd = 0; tl = 0; } void* tg(int* v) { m2.lock(); while (cnt == 0) c.wt(); cnt--; m2.unlock(); void* p = 0; m.lock(); N2_00b39548* n = hd; if (n) { hd = n->nx; *v = n->v; p = n->p; fre(n); if (!hd) ini(); } m.unlock(); return p; } void put(void* p, int v) { m.lock(); N2_00b39548* n = al(); n->v = v; n->p = p; n->nx = 0; ap(n); m.unlock(); m2.lock(); cnt++; c.bc(); m2.unlock(); } };
void* f(Q_00b39548* q, int* v) { return q->tg(v); }
// as ._Z1fP10Q_00b39548Pi 00b39548
