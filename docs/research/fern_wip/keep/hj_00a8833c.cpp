#include "wkc2.h"
struct Cq { int op, a, b; }; struct Vc { char z[17]; signed char m_17; char y[72]; short m_90; short w; short m_94; int m_96; char x[152]; Cq m_252[8];  short m_348; short v; unsigned short m_352; };
int f(Vc* v, int op, int a, int b) { if (op != 3) { if (v->m_17 <= 2) { a += 256; b += 256; } else { a += 637; b += 637; } } b = b < 0 ? 0 : b; a = a < 0 ? 0 : a; if (v->m_96 > 0) { int n = v->m_96 / v->m_90 * v->m_94; if (a > n) a = n; if (b > n) b = n; } if (a < b) { Cq* c = &v->m_252[v->m_348++]; v->m_352++; c->op = op; c->a = a; c->b = b; return 1; } return 0; }
// as ._Z1fP2Vciii 00a8833c
