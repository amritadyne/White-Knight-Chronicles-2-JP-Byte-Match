#include "wkc2.h"
struct Sh_00fe1d00 { u32 z[4]; u8 y; u8 m_17; }; struct E_00fe1d00 { Sh_00fe1d00** m_0; int m_4; u32 z[17]; char zz[4]; }; struct Ea_00fe1d00 { u32 z[14]; Sh_00fe1d00** d; int n; int c; u32 y[3]; }; struct T_00fe1d00 { u8 a, b; u8 m_2; u8 c; u32 z[6]; Ea_00fe1d00* m_28; int m_32; };
void f_00fe1d00(T_00fe1d00* t) { int r = 1; for (int i = 0; i < t->m_32; i++) { const Ea_00fe1d00& e = t->m_28[i]; for (int j = 0; j < e.n; j++) { if (e.d[j]->m_17) { r = 2; t->m_2 = r; return; } } } t->m_2 = r; }
// as ._Z10f_00fe1d00P10T_00fe1d00 00fe1d00
