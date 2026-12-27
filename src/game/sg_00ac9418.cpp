#include "wkc2.h"
struct Mx_00ac9418 { int z[10]; }; extern "C" { void fn_00adecdc(Mx_00ac9418*); void fn_00adec30(Mx_00ac9418*); void fn_00adfe40(Mx_00ac9418*); void fn_00adfd88(Mx_00ac9418*); void fn_00adfc28(Mx_00ac9418*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
struct Nq_00ac9418 { char z[56]; Nq_00ac9418* m_56; }; struct Gl_00ac9418 { volatile int m_0; int z[9]; Nq_00ac9418* m_40; }; Gl_00ac9418 g_0153d208_; extern "C" void fn_00c5eb48(Nq_00ac9418*);
extern "C" { static void __attribute__((noinline)) stub_00ac8030() { __asm__ volatile ("" : : : "memory"); } }
void f_00ac9418(Nq_00ac9418* p) { fn_00c5eb48(p); stub_00ac8030(); if (p->m_56) return; Mx_00ac9418* m = (Mx_00ac9418*)rd(&g_0153d208_.m_0); fn_00adfe40(m); Nq_00ac9418** q = &g_0153d208_.m_40; while (*q) { if (*q == p) { fn_00adfd88(m); return; } q = &(*q)->m_56; } *q = p; fn_00adfd88(m); }
// as ._Z10f_00ac9418P11Nq_00ac9418 00ac9418
