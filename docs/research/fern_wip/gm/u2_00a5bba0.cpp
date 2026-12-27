#include "wkc2.h"
struct Ev { int m_0; u16 m_4; int m_8, m_12; };
struct Vv { int z[6]; void (*m_24)(Ev*, int, void*); char m_28[24]; int m_52, m_56, m_60; int y[2]; u32 m_72 : 4; u32 m_x : 28; };
static inline u32 q(const Vv* v) { return v->m_72 >> 28; }
static inline void go(Vv* v, u32 k, int a, int b, int c, int d, int g) { Ev e; e.m_0 = k; e.m_4 = d; e.m_8 = c; e.m_12 = g; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0; v->m_24(&e, 0, v->m_28); }
void f(Vv* v, u32 k, int a, int b, int c, int d, int g) { u32 st = v->m_72 ; switch (k) { case 4: case 5: if (st <= 1) return; case 3: case 6: go(v, k, a, b, c, d, g); } }
// as ._Z1fP2Vvjiiiii 00a5bba0
