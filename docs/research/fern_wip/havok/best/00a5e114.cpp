#include "wkc2.h"
struct Rt { int a; void* b; }; struct Dh { int z[2]; int* m_8; }; struct De { int a; u16 b, c; }; struct Dt { Dh* m_0; int y; De m_8[1]; };
Rt f(const Dt* d, s64 i, void* x) { Rt r; r.b = x; const De* e = (const De*)((const char*)d + i * 8); r.a = d->m_0->m_8[e[1].b]; return r; }
// as ._Z1fPK2DtxPv 00a5e114
