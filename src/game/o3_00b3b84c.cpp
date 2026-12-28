extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
extern "C" { int fn_0105b1c8(void*); int fn_0105af48(void*); }
static inline int sc1(u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = 91; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Mx_00b3b84c { u64 x[3]; bool b; void fini() { if (b) fn_0105b1c8(this); b = 0; }  };
struct Cv_00b3b84c { bool b; int c[2]; void fini() { if (b) { fn_0105af48(c); b = 0; } }  ~Cv_00b3b84c() {} };
struct Sem_00b3b84c { u32 h; bool b; void fini() { if (b) sc1(h); b = 0; } };
struct Jb_00b3b84c { u8 m, n; u64 y[2]; Mx_00b3b84c a, b; Cv_00b3b84c cv; int w[2]; void fini() { cv.fini(); b.fini(); a.fini(); } ~Jb_00b3b84c() { fini(); } };
struct Sp_00b3b84c { u32* p; u32 i, n; Sem_00b3b84c s; Mx_00b3b84c m; void fini() { p = 0; i = 0; s.fini(); m.fini(); } };
struct T_00b3b84c { Jb_00b3b84c* d; u32 k, n; u32 pad; Sp_00b3b84c sp; };
void f_00b3b84c(T_00b3b84c* t) { t->sp.fini(); if (t->d) for (u32 i = 0; i < t->n; i++) { t->d[i].fini(); t->d[i].~Jb_00b3b84c(); } t->d = 0; t->k = 0; }
// as ._Z10f_00b3b84cP10T_00b3b84c 00b3b84c
