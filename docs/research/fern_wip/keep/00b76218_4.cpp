extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
#include <altivec.h>
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc3(u64 a0, u64 a1, u64 a2, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }

struct Sp; extern "C" int fn_01059468(Sp*, u32, u8*, int);
struct Ma { u32 p, r, s, a; u64 k; int f; u32 pad; char n[8]; };
struct Ca { u32 s; int f; u64 k; char n[8]; };
struct Ea { u32 p; int t; char n[8]; };
struct R { volatile u8 a, b; volatile short h[31]; u64 st; u32 w72, w76, w80; u32 mx, cv; Sp* s; u32 eq, port; void* f0; void* f1; void* f2; u16 n; u16 z[5]; volatile u64 d[256]; };
extern u8 x0[] __asm__("lbl_x0"), x1[] __asm__("lbl_x1"), x2[] __asm__("lbl_x2");
static inline void li2(volatile R* p) { { vector unsigned int z = {0, 0, 0, 0}; vector unsigned int* v = (vector unsigned int*)p; v[0] = z; v[1] = z; v[2] = z; v[3] = z; v[4] = z; v[5] = z; v[6] = z; v[7] = z; } p->a = 0; p->b = 0; for (int i = 0; i < 31; i++) p->h[i] = -1;  }
static inline void li(R* p, u32 c) { for (u32 i = 0; i < c; i++) { if (i + 1 != c) p->d[i] = 127; else p->d[i] = ((u64)(u32)p->d & ~7ULL) | 3; } li2(p); }
int f(R* t, u32 n, Sp* s) { if (!t) return 0x80410a11; if ((u32)t & 127) return 0x80410a10; u32 mx, eq, cv; u8 port; Ma ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; ma.k = 0; ma.f = 0; ma.n[0] = 0; int r = sc2((u32)&mx, (u32)&ma, 100); if (r) return r; Ca ca; ca.s = 512; ca.k = 0; ca.f = 0; ca.n[0] = 0; r = sc3((u32)&cv, mx, (u32)&ca, 105); if (r) return r; Ea ea; ea.p = 2; ea.t = 1; ea.n[0] = 0; r = sc4((u32)&eq, (u32)&ea, 0, 7, 128); if (r) return r; r = fn_01059468(s, eq, &port, 1); if (r) return r; li(t, n + 1); t->st = 0; t->mx = mx; t->cv = cv; t->n = n; t->s = s; t->w72 = 0; t->eq = eq; t->w76 = 0; t->port = port; t->f0 = x0; t->f1 = x1; t->f2 = x2; t->w80 = 0; return 0; }
// as ._Z1fP1RjP2Sp 00b76218
