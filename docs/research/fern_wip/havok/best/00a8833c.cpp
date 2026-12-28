#include "wkc2.h"
struct Rg { int k, a, b; }; struct Vv { char z[17]; s8 m_17; char z1[72]; s16 m_90, z2, m_94; int m_96; char z3[152]; Rg m_252[8]; s16 m_348, z4, m_352; };
static inline int mx(int a, int b) { return a > b ? a : b; } static inline int mn(int a, int b) { return a < b ? a : b; }
int f(Vv* v, int k, int a, int b) { int o; if (k != 3) { if (v->m_17 <= 2) { o = 256; a += 256; } else { o = 637; a += 637; } b += o; } if (b < 0) b = 0; if (a < 0) a = 0; if (v->m_96 > 0) { int l = v->m_96 / v->m_90 * v->m_94; if (a > l) a = l; if (b > l) b = l; } if (a < b) { Rg* r = &v->m_252[v->m_348++]; r->k = k; r->a = a; r->b = b; v->m_352++; return 1; } return 0; }
// as ._Z1fP2Vviii 00a8833c
