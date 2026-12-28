// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Ag { u32 z[2]; void* m_8; }; struct Ce { Ag* a; int k; }; struct Ar { Ce* d; int n; int c; }; struct Ob { u32 z[24]; Ar m_96; }; struct Oc { u32 z[4]; int m_16; };
void* f_00df2bd8(Ob* a, Oc* b) { u32 q = (int)&b->m_16; const Ar& v = a->m_96; for (int i = 0; i < v.n; i++) { const Ce& c = v.d[i]; if (c.k == q) return c.a->m_8; } return 0; }
