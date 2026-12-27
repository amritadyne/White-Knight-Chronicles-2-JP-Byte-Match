#include "wkc2.h"
#define TRAP __asm__ volatile ("tw 31,1,1")
struct Ob { char z[768]; u32 m_768; char y[8]; u16 m_780; u8 m_782; u8 m_783; }; struct Pl { u32 m_0, m_4, m_8; Ob* m_12; u16 m_16; };
u32 f(Pl* p) { u32 i = 0; while (i < p->m_0 && p->m_12[i].m_782) i++; if (i >= p->m_0) TRAP; Ob* o = (Ob*)((char*)p->m_12 + i * 784); o->m_780 = 0; o->m_782 = 1; o->m_768 = 0; o->m_780 = p->m_16; p->m_16++; if (p->m_16 == 0) p->m_16 = 1; return i; }
// as ._Z1fP2Pl 00b2a000
