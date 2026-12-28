// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Ce { u32 a; int k; }; struct Ar { Ce* d; int n; int c; }; struct Ob { u32 z[20]; Ar m_80; }; static inline int fi(const Ar& a, int k) { for (int i = 0; i < a.n; i++) { if (a.d[i].k == k) return i; } return -1; } static inline Ce* fp(const Ar& a, Ob* k) { for (int i = 0; i < a.n; i++) { Ce* c = &a.d[i]; if (c->k == (int)k) return c; } return 0; } static inline void sw(Ob*& a, Ob*& b) { Ob* t = a; a = b; b = t; }
void* f_00e80fb4(Ob* a, Ob* b) { Ob* x; Ob* y; if (a->m_80.n <= b->m_80.n) { x = a; y = b; } else { x = b; y = a; } const Ar& v = x->m_80; for (int i = 0; i < v.n; i++) { const Ce& c = v.d[i]; if (c.k == (int)y) return (void*)c.a; } return 0; }
