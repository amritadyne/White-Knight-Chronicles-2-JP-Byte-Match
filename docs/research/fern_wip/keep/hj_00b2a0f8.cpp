#include "wkc2.h"
#define TRAP __asm__ volatile ("tw 31,1,1")
struct Ob { char z[768]; u32 m_768; char y[8]; u16 m_780; u8 m_782; u8 m_783; }; struct Pl { u32 m_0, m_4, m_8; Ob* m_12; u16 m_16; };
static inline Ob* at(Pl* p, u32 i) { if (i >= p->m_0) TRAP; return &p->m_12[i]; }
static inline u32 ix(Pl* p, u32 h) { u32 i = h >> 16; if (at(p, i)->m_780 != (h & 0xffff)) { TRAP; return p->m_0; } return i; }
void f(Pl* p, u32* hp) { u32 h = *hp; u32 i = h >> 16; if (i >= p->m_0) TRAP; if (p->m_12[i].m_780 != (h & 0xffff)) { TRAP; i = p->m_0; } if (i >= p->m_0) { TRAP; i = p->m_0; } Ob* o = &p->m_12[i]; o->m_782 = 0; o->m_780 = 0; o->m_768 = 0; *hp = 0; }
// as ._Z1fP2PlPj 00b2a0f8
