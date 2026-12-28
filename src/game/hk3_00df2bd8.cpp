#include "wkc2.h"
struct Ag_00df2bd8 { u32 z[2]; void* m_8; }; struct Ce_00df2bd8 { Ag_00df2bd8* a; int k; }; struct Ar_00df2bd8 { Ce_00df2bd8* d; int n; int c; }; struct Ob_00df2bd8 { u32 z[24]; Ar_00df2bd8 m_96; }; struct Oc_00df2bd8 { u32 z[4]; int m_16; };
void* f_00df2bd8(Ob_00df2bd8* a, Oc_00df2bd8* b) { u32 q = (int)&b->m_16; const Ar_00df2bd8& v = a->m_96; for (int i = 0; i < v.n; i++) { const Ce_00df2bd8& c = v.d[i]; if (c.k == (int)&b->m_16) return c.a->m_8; } return 0; }
// as ._Z10f_00df2bd8P11Ob_00df2bd8P11Oc_00df2bd8 00df2bd8
