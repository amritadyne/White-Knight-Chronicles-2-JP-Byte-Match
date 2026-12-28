// flags: -O2
#include "wkc2.h"
struct Cx; struct E2 { Cx* c; u32 v; }; struct A6 { Cx* c; int k; int n; u32 r; u32 u; }; struct Cx { char z[1072]; int m_1072; char y[16]; int m_1092; char x[96]; void (*m_1192)(A6*); u32 m_1196; char w[72]; void (*m_1272[4])(E2*); u32 m_1288[4]; u32 m_1304; };
extern "C" { u32 fn_00a2e6f8(u32); void* memset(void*, int, u32); }
void f(u32 x, Cx* c) { u32 h__ = (u32)c; if (!((Cx*)h__) || ((Cx*)h__)->m_1092 != 2) return; E2 e; e.c = ((Cx*)h__); for (u32 i = 0; i < ((Cx*)h__)->m_1304; i++) { e.v = ((Cx*)h__)->m_1288[i]; ((Cx*)h__)->m_1272[i](&e); } if (((Cx*)h__)->m_1192) { A6 a; memset(&a, 0, 20); a.c = ((Cx*)h__); a.k = 4; a.n = 1; ((Cx*)h__)->m_1072 = 4; a.r = fn_00a2e6f8(x); a.u = ((Cx*)h__)->m_1196; ((Cx*)h__)->m_1192(&a); } }
// as ._Z1fjP2Cx 00a30948
