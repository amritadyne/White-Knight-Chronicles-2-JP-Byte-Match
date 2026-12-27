#include "wkc2.h"
struct Mx { int z[10]; }; extern "C" { void fn_00adecdc(Mx*); void fn_00adec30(Mx*); void fn_00adfe40(Mx*); void fn_00adfd88(Mx*); void fn_00adfc28(Mx*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0"); struct Pp { char z[244]; volatile int m_244; char y[288]; Mx m_536; char m_576[2400]; };
void f(Pp* p, u8 b) { fn_00adfe40(&p->m_536); memset(p->m_576, 0, 2400); wr(&p->m_244, b); fn_00adfd88(&p->m_536); }
// as ._Z1fP2Pph 00ac06e4
