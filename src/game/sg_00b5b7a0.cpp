#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
static inline V4 vsplat(float x) { return (V4){x, x, x, x}; }
struct C4_00b5b7a0 { u8 a, b, c, d; }; struct M16_00b5b7a0 { C4_00b5b7a0 v[4]; }; struct Lk_00b5b7a0 { u16 a, b; };
struct Ee_00b5b7a0 { char z[12]; u16 m_12; u32 m_16; };
struct Tt_00b5b7a0 { char z[16]; u32 m_16; char y[32]; u32 m_52; u16 m_56, m_58; char x[56]; u32 m_116; u16 m_120, m_122; };
static inline char* el(const Tt_00b5b7a0* t, int i, int n, int b) { i *= n; i += b; char* c = (char*)t + i; c += t->m_16; return (char*)c; }
void f_00b5b7a0(const Tt_00b5b7a0* t, u32 i, V4* o) { const Ee_00b5b7a0* e = (const Ee_00b5b7a0*)el(((Tt_00b5b7a0*)t), i, ((Tt_00b5b7a0*)t)->m_58, ((Tt_00b5b7a0*)t)->m_52); const Lk_00b5b7a0* l = (const Lk_00b5b7a0*)((char*)((Tt_00b5b7a0*)t) + e->m_16 + ((Tt_00b5b7a0*)t)->m_16); for (u32 k = 0; k < e->m_12; k++, l++) if (l->a == 0) { *(M16_00b5b7a0*)o = *(const M16_00b5b7a0*)el(((Tt_00b5b7a0*)t), l->b, ((Tt_00b5b7a0*)t)->m_122, ((Tt_00b5b7a0*)t)->m_116); return; } *o = vsplat(1.0f); }
// as ._Z10f_00b5b7a0PK11Tt_00b5b7a0jPU8__vectorf 00b5b7a0
