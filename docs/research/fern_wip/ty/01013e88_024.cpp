// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct El { u8 a, b; u16 id; }; struct A { El e[8]; u8 y; volatile u8 n; u8 z[30]; El f[2]; int gn() const { return n; } u16 g(int i) const { return e[i].id; } }; struct Rs { u8 a, b, m_2; }; struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(u16 id, void* c); };
static inline void go(A* a, Ob* o, void* c) { for (int i = 0; i < a->n; i++) { u16 id = a->e[i].id; if (id != 0xffff) o->v6(id, c); } }
extern "C" void* fn_01013e88(Rs* r, A* a, Ob* o, void* c) { go(a, o, c); a->n = 0; r->m_2 = 0; return a->f; }
