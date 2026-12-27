#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct M44 { V4 a, b, c, d; M44& operator=(const M44& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };
struct Bn { char z[32]; M44 m; }; struct En { Bn* p; u32 i; }; struct Tb { char z[20]; M44* m_20; }; struct Tt { u32 z[2]; Tb* m_8; u32 y; u32 m_16; u32 m_20; En* m_24; };
void f(Tt* t) { for (En* e = t->m_24, *n = t->m_24 + t->m_20; e != n; e++) e->p->m = t->m_8->m_20[e->i]; }
// as ._Z1fP2Tt 00b661f8
