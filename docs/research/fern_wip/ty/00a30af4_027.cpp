// flags: -O2
#include "wkc2.h"
struct Sx; struct Ev { Sx* s; u32 a; }; struct E2 { Sx* s; int m_4, m_8, m_12, m_16; }; struct Sx { char z[1072]; void* m_1072; char y[116]; void (*m_1192)(E2*); int m_1196; char x[72]; void (*m_1272[4])(Ev*); u32 m_1288[4]; u32 m_1304; };
void f(Sx* s, u32 t) { Ev e; e.s = s; for (u32 i = 0; i < s->m_1304; i++) { e.a = s->m_1288[i]; s->m_1272[i](&e); } int k; switch (t) { case 0: k = 0; break; case 1: k = 1; break; case 2: k = 10; break; case 3: k = 11; break; case 4: k = 12; break; case 5: k = 13; break; case 6: k = 14; break; case 7: k = 15; break; default: return; } if (s->m_1192) { E2 v; __builtin_memset(&v, 0, 20); s->m_1072 = 4; v.m_8 = k; v.m_12 = 0; v.m_16 = s->m_1196; v.m_4 = 4; v.s = s; s->m_1192(&v); } }
// as ._Z1fP2Sxj 00a30af4
