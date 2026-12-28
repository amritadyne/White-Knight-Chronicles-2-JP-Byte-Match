#include "wkc2.h"
struct Fq; struct Ed; extern "C" { void fn_00b33864(Fq*, bool); void fn_00b34424(Ed*, bool); }
static void __attribute__((noinline)) stub_00b34424(Ed*, bool) { __asm__ volatile ("" : : : "memory"); }
struct Fq { char z[104]; }; struct Ed { char z[1448]; Fq m_1448; u32 m_1552; volatile u32 m_1556; void a() { if (m_1556) return; stub_00b34424(this, 0); m_1556 = m_1552; } void b() { a(); fn_00b33864(&m_1448, 1); m_1556 = 0; } };
void f(Ed* p) { p->b(); }
// as ._Z1fP2Ed 00b34598
