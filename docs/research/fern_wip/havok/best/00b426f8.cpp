#include "wkc2.h"
#include <altivec.h>
#define V4 __vector float
struct M4 { V4 v[4]; }; struct A5 { int z; M4* m_4; }; struct Sh { char z[1936]; u8 m_2656, y[19]; u8 m_2676; }; struct R1 { char z[720]; struct { char z[2656]; u8 m_2656; char y[19]; u8 m_2676; } m_720; }; struct R2 { char z[3536]; M4 m_3536; M4 m_3600; };
struct Sx { char z[2656]; u8 m_2656; char y[19]; u8 m_2676; }; static inline Sx* sx(void* p) { return (Sx*)((char*)p + 720); }
static inline void da(Sx* s) { s->m_2676 = 1; } static inline void db(Sx* s) { s->m_2656 = 1; } static inline void dd(Sx* s) { s->m_2676 = 1; s->m_2656 = 1; }
void f(R2* p, void* q, A5* s) { Sx* x = sx(p); M4* t = &p->m_3600; const M4* m = s->m_4; V4 a = m->v[0], b = m->v[1], c = m->v[2], d = m->v[3]; da(x); t->v[0] = a; t->v[1] = b; t->v[2] = c; t->v[3] = d; db(x); }
// as ._Z1fP2R2PvP2A5 00b426f8
