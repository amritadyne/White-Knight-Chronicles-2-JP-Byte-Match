#include "wkc2.h"
extern "C" u32 fn_00bc97a0(const char*, const char*);
struct It { char z[12]; const char* m_12; }; struct Ar { u32 m_0; u32 m_4; It** m_8; It** b() { return m_8; } It** e() { return m_8 + m_4; }  }; struct Da { char z[28]; Ar m; };
static inline bool eq(const char* a, const char* b) { if (a == 0 || b == 0) return a == b; return fn_00bc97a0(a, b) == 0; }
It* f(Da* p, const char* s) { Ar& m = p->m; for (It** i = m.b(), **e = m.e(); i != e; ) { It* t = *i++; if (eq(t->m_12, s)) return t; } return 0; }
// as ._Z1fP2DaPKc 00b212f8
