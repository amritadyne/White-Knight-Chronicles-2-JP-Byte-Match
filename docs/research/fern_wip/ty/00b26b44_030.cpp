// flags: -O2
#include "wkc2.h"
extern "C" void fn_00b2ac1c(void*, u32); struct E { u8 a, m_1; u16 m_2; u32 z[5]; u32 m_24; u32 y[3]; }; struct W { u32 z[2]; u32 m_8[192]; E m_776[128]; E* at(u32 i) { return i < 128 ? &m_776[i] : 0; } E* at2(u32 i) { if (i > 127) return 0; return m_776 + i; } E* fi(u32 h) { E* e = at(h >> 16); if (e->m_2 != (h & 0xffff)) __asm__ volatile("tw 31,1,1"); return e; } }; struct T { W* m_0; };
void f_00b26b44(T* t, u32 h) { W* w = t->m_0; u32 k = h & 0xffff; E* e = w->at(h >> 16); if (e->m_2 != k) __asm__ volatile("tw 31,1,1"); if (e->m_1) return; fn_00b2ac1c(w->m_8, e->m_24); e->m_1 = 1; }
