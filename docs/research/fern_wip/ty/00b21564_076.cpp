// flags: -O3
#include "wkc2.h"
extern "C" int fn_00bc97a0(const char*, const char*);
struct It { u32 a; const char* m_4; u32 b[3]; }; struct Ar { u32 m_0; int m_4; It* m_8; }; struct Da { char z[16]; Ar m; }; struct H2 { int p; H2() : p(0) {} H2(int x) : p(x) {} H2(const H2& o) : p(o.p) {} };
static inline bool eq(const char* a, const char* b) { if (b == 0) return a == 0; if (a == 0) return false; return fn_00bc97a0(a, b) == 0; }
static inline int fi(const Ar& m, const char* s) { for (int i = 0; i != m.m_4; i++) if (eq(m.m_8[i].m_4, s)) return i; return 0; }
static inline int fj(const Ar& m, const char* s) { int n = m.m_4; It* t = m.m_8; for (int i = 0; i != n; i++, t++) if (eq(t->m_4, s)) return i; return 0; }
static inline int fk(const Ar& m, const char* s) { int n = m.m_4; It* t = m.m_8; for (int i = 0; i != n; i++) if (eq(t[i].m_4, s)) return i; return 0; }
H2 f(Da* p, const char* s) { unsigned long long h__ = (u32)p; const Ar& m = ((Da*)(u32)h__)->m; for (int i = 0; i != m.m_4; i++) if (eq(m.m_8[i].m_4, s)) return H2(i); return H2(0); }
// as ._Z1fP2DaPKc 00b21564
