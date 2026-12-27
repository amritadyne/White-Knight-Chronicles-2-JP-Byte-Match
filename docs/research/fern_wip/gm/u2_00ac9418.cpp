#include "wkc2.h"
struct Mx { int z[10]; }; extern "C" { void fn_00adecdc(Mx*); void fn_00adec30(Mx*); void fn_00adfe40(Mx*); void fn_00adfd88(Mx*); void fn_00adfc28(Mx*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
struct Nq { char z[56]; Nq* m_56; }; struct Gl { volatile int m_0; int z[9]; Nq* m_40; }; Gl g_0153d208_; extern "C" void fn_00c5eb48(Nq*);
static void __attribute__((noinline)) stub_00ac8030() { __asm__ volatile ("" : : : "memory"); }
void f(Nq* p) { fn_00c5eb48(p); stub_00ac8030(); if (p->m_56) return; Mx* m = (Mx*)rd(&g_0153d208_.m_0); fn_00adfe40(m); Nq** q = &g_0153d208_.m_40; while (*q) { if (*q == p) { fn_00adfd88(m); return; } q = &(*q)->m_56; } *q = p; fn_00adfd88(m); }
// as ._Z1fP2Nq 00ac9418
