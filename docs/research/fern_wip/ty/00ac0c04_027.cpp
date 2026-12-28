// flags: -O2
#include "wkc2.h"
struct Mx { int z[10]; }; extern "C" { void fn_00adecdc(Mx*); void fn_00adec30(Mx*); void fn_00adfe40(Mx*); void fn_00adfd88(Mx*); void fn_00adfc28(Mx*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
struct E3 { int z[3]; int m_12; int y; int m_20, m_24, m_28; }; struct Pp { char z[328]; Mx m_328; Mx m_368x; }; struct P2 { char z[328]; Mx m_328; char m_368[16]; E3 m_384[3]; };
void f(P2* p, int id) { if (id) { fn_00adfe40(&p->m_328); for (int i = 0; i < 3; i++) if (p->m_384[i].m_12 == id) { p->m_384[i].m_24 = 0; p->m_384[i].m_20 = 1; fn_00adfc28((Mx*)p->m_368); break; } fn_00adfd88(&p->m_328); } }
// as ._Z1fP2P2i 00ac0c04
