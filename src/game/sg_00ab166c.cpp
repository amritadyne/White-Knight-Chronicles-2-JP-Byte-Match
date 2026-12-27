#include "wkc2.h"
typedef long long s64; struct Pp_00ab166c; struct Ev_00ab166c { Ev_00ab166c* m_0; int z; s64 m_8; s64 m_16; int y[2]; int m_32; int (*m_36)(int, s64*, int); int m_40; }; struct Pp_00ab166c { int m_0; char z[556]; s64 m_560; char y[96]; Ev_00ab166c* m_664; };
extern "C" { static s64 __attribute__((noinline)) stub_00ab15f8(Pp_00ab166c*, s64) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
Ev_00ab166c* f_00ab166c(Pp_00ab166c* p, s64 a) { for (Ev_00ab166c* e = p->m_664; e; e = e->m_0) { if (e->m_32 && e->m_40 >= e->m_32) continue; s64 t = stub_00ab15f8(p, e->m_16); if (t < p->m_560 || p->m_560 + a < t) continue; if (!e->m_36 || e->m_36(p->m_0, &e->m_8, e->m_40)) return e; } return 0; }
// as ._Z10f_00ab166cP11Pp_00ab166cx 00ab166c
