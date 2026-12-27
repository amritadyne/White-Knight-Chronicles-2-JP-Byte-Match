#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
static inline V4 vsplat(float x) { return (V4){x, x, x, x}; }
struct C4 { u8 a, b, c, d; }; struct M16 { C4 v[4]; }; struct Lk { u16 a, b; };
struct Ee { char z[12]; u16 m_12; u32 m_16; };
struct Tt { char z[16]; u32 m_16; char y[32]; u32 m_52; u16 m_56, m_58; char x[56]; u32 m_116; u16 m_120, m_122; };
static inline char* el(const Tt* t, int i, int n, int b) { i *= n; i += b; char* c = (char*)t + i; c += t->m_16; return (char*)c; }
void f(const Tt* t, u32 i, V4* o) { const Ee* e = (const Ee*)el(((Tt*)t), i, ((Tt*)t)->m_58, ((Tt*)t)->m_52); const Lk* l = (const Lk*)((char*)((Tt*)t) + e->m_16 + ((Tt*)t)->m_16); for (u32 k = 0; k < e->m_12; k++, l++) if (l->a == 0) { *(M16*)o = *(const M16*)el(((Tt*)t), l->b, ((Tt*)t)->m_122, ((Tt*)t)->m_116); return; } *o = vsplat(1.0f); }
// as ._Z1fPK2TtjPU8__vectorf 00b5b7a0
