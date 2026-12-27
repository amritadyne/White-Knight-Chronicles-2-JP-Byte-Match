#include "wkc2.h"
struct E7 { char z[768]; int m_768; char y[8]; u16 m_780; u8 m_782; u8 x; }; struct Po { u32 m_0; int a, b; E7* m_12; }; struct Hd { Po* m_0; };
static inline u32 ix(Po* p, u32 k) { u32 i = k >> 16; if (i >= p->m_0) { __asm__ volatile ("tw 31,1,1"); } if (p->m_12[i].m_780 != (u16)k) { __asm__ volatile ("tw 31,1,1"); return p->m_0; } return i; }
static inline E7* gx(Po* p, u32 k) { u32 i = k >> 16; if (i >= p->m_0) { __asm__ volatile ("tw 31,1,1"); } if (p->m_12[i].m_780 != (u16)k) { __asm__ volatile ("tw 31,1,1"); i = p->m_0; } return &p->m_12[i]; }
void f(Hd* h, u32* k) { E7* e = gx(h->m_0, *k); e->m_782 = 0; e->m_780 = 0; e->m_768 = 0; *k = 0; }
// as ._Z1fP2HdPj 00b2aba4
