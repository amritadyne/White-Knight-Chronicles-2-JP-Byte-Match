#include "wkc2.h"
struct Pp { char z[16]; s64 m_16, m_24; int m_32, m_36, m_40; }; struct Fh { char z[560]; s64 m_560; char y[40]; u32 m_608; int m_612; volatile int m_616, m_620, m_624, m_628; }; extern "C" { Pp* fn_00ab166c(Fh*, s64); s64 fn_00ab15f8(Fh*, s64); }
static s64 __attribute__((noinline)) stub_00ab1598(Fh*) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(Fh* p, u32 d) { if (p->m_616 > 0) return; s64 n = stub_00ab1598(p) - p->m_560; Pp* e = fn_00ab166c(p, n); if (e) { s64 lim = fn_00ab15f8(p, e->m_16) - p->m_560; p->m_608 = d + p->m_560; int k = n; if (n > lim) k = lim; p->m_616 = k; p->m_612 = k; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0; p->m_560 = fn_00ab15f8(p, e->m_24); e->m_40++; } else { p->m_608 = d + p->m_560; p->m_616 = n; p->m_612 = n; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0; p->m_560 += n; } }
// as ._Z1fP2Fhj 00ab1768
