#include "wkc2.h"
struct Rg { u16 a, b; }; struct Ts { char z[12]; Rg r_; char y[106]; u16 m_122; char x[8]; int m_132; Rg* e() { return (Rg*)((char*)this + 12); } }; struct Gx { char z[30]; u16 m_30; }; extern "C" { extern Gx* g_0141c66a_; }
static inline u8 fl(int m) { switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0; }
void f(Ts* p, int s, int d) { u8 a = fl(d); u8 b = fl(s); u32 i = p->m_122; if (i > 15) { int q = p->m_132++; Rg* w = (Rg*)((char*)p + (int)(q * 4 + 16)); *(u16*)((char*)w + 12) = 15; *(u16*)((char*)w + 14) = g_0141c66a_->m_30; p->m_122 = q; i = (u16)q; } *(u16*)((char*)p + *(u16*)((char*)p + (int)(i * 4 + 16) + 14)) = a | b << 8; }
// as ._Z1fP2Tsii 00b0055c
