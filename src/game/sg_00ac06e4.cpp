#include "wkc2.h"
struct Mx_00ac06e4 { int z[10]; }; extern "C" { void fn_00adecdc(Mx_00ac06e4*); void fn_00adec30(Mx_00ac06e4*); void fn_00adfe40(Mx_00ac06e4*); void fn_00adfd88(Mx_00ac06e4*); void fn_00adfc28(Mx_00ac06e4*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0"); struct Pp_00ac06e4 { char z[244]; volatile int m_244; char y[288]; Mx_00ac06e4 m_536; char m_576[2400]; };
void f_00ac06e4(Pp_00ac06e4* p, u8 b) { fn_00adfe40(&p->m_536); memset(p->m_576, 0, 2400); wr(&p->m_244, b); fn_00adfd88(&p->m_536); }
// as ._Z10f_00ac06e4P11Pp_00ac06e4h 00ac06e4
