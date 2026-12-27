#include "wkc2.h"
typedef long long s64; struct Pp; struct Ev { Ev* m_0; int z; s64 m_8; s64 m_16; int y[2]; int m_32; int (*m_36)(int, s64*, int); int m_40; }; struct Pp { int m_0; char z[556]; s64 m_560; char y[96]; Ev* m_664; };
static s64 __attribute__((noinline)) stub_00ab15f8(Pp*, s64) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Ev* f(Pp* p, int a) { for (Ev* e = p->m_664; e; e = e->m_0) { if (e->m_32 && e->m_40 >= e->m_32) continue; s64 t = stub_00ab15f8(p, e->m_16); if (t < p->m_560 || p->m_560 + a < t) continue; if (!e->m_36 || e->m_36(p->m_0, &e->m_8, e->m_40)) return e; } return 0; }
// as ._Z1fP2Ppi 00ab166c
