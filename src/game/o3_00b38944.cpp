extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" int fn_0105b268(void*);
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx_00b38944 { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem_00b38944 { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv_00b38944 { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void bc() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b268(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N_00b38944 { N_00b38944* nx; }; struct M_00b38944 { u8 a, b; char x[102]; u32 c; void* y; };
struct Sp_00b38944 { u32* p; u32 i, n; Sem_00b38944 s; Mx_00b38944 m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 k = i++; m.unlock(); return (p[k]); } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp_00b38944 { u32 v, c; N_00b38944* hd; void pp(void* b) { N_00b38944* q = (N_00b38944*)b; q->nx = hd; hd = q; } Sem_00b38944 s; Mx_00b38944 m; N_00b38944* get() { s.wait(); if (hd == 0) { __asm__ volatile ("tw 31,1,1"); } m.lock(); hd = hd->nx; m.unlock(); return (hd); } void put(N_00b38944* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
extern "C" int fn_0105b1e8(void*, void*, void*);
#define SCA sc90
struct SA_00b38944 { u32 a, b; u64 k; int f, g; char n[8]; }; struct MA_00b38944 { u32 a, b; char n[8]; };
static inline int sc90(u64 a, u64 b, u64 c, u64 d) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 p3 __asm__("5") = c; register u64 p4 __asm__("6") = d; register u64 n __asm__("11") = 90; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(p3), "+r"(p4), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline void si(Sem_00b38944* s, int n) { SA_00b38944 a; a.a = 2; a.b = 512;  a.k = 0; a.f = 0; a.n[0] = 0; sc90((u64)(u32)&s->h, (u64)(u32)&a, n, n); s->b = true; }
static inline void mi(Mx_00b38944* m) { MA_00b38944 a; a.a = 2; a.b = 32; a.n[0] = 0; fn_0105afe8(m, &a); m->b = true; }
static inline void lo(Lp_00b38944* p, char* b, u32 n) { for (u32 i = 0; i < p->c; i++) { N_00b38944* q = (N_00b38944*)b; q->nx = p->hd; p->hd = q; b += p->v; } }
static inline void ini(Lp_00b38944* p, char* b, u32 n, u32 k) { p->c = k; p->v = n; p->hd = 0; lo(p, b, n); si(&p->s, p->c); mi(&p->m); }
void f_00b38944(Lp_00b38944* p, char* b, u32 sz, u32 n) { ini(p, b, n, sz / n); }
// as ._Z10f_00b38944P11Lp_00b38944Pcjj 00b38944
