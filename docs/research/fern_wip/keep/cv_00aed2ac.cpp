#include "wkc2.h"
struct El { char z[36]; }; struct Ar { El* p; int n; }; struct Rs { char z[100]; int m_100; Ar m_104; }; struct Bt { int m_0; }; extern "C" { extern void* g_01550c04_; void fn_00b2e380(void*, u32); void* fn_00b2e4dc(int, int); }
static int __attribute__((noinline)) stub_00af4fd4(void*, int, El*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline void al(Ar* a, int n) { if (a->n != n) { if (a->p) { fn_00b2e380(a->p, a->n * 36); } a->n = 0; a->p = 0; a->p = (El*)fn_00b2e4dc(n * 36, 16); a->n = n; } }
static inline u64 g(Rs* p, void** v, int k) { p->m_100 = 0; al(&p->m_104, 0x10000); for (int i = 0; i != k; i++, v++) { const int* e = ((const int**)*v)[1]; for (; *e; e++) p->m_100 = stub_00af4fd4(g_01550c04_, *e, &p->m_104.p[p->m_100]) + p->m_100; } }
u32 f(Rs* p, void** v, int k) { return g(p, v, k); }
// as ._Z1fP2RsPPvi 00aed2ac
