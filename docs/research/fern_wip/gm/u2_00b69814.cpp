#include "wkc2.h"
extern "C" int fn_00bc97a0(const char*, const char*);
template <class T> struct Vc { u32 c, n; T* d; T* begin() { return d; } T* end() { return d + n; } u32 size() { return n; } T* end2() { return begin() + size(); } };
struct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual Nn* fd(const char* s); u32 z[2]; const char* m_12; }; struct Tt : Nn { char y[208]; Vc<Nn*> m_224; };
static inline bool eq(const char* a, const char* b) { if (a) return b && fn_00bc97a0(a, b) == 0; return !b; }
static inline Nn* me(Nn* t, const char* s) { if (eq(t->m_12, s)) return t; return 0; }
static inline Nn* mb(Nn* t, const char* s) { return eq(t->m_12, s) ? t : 0; }
static inline bool mc(Nn* t, const char* s) { return eq(t->m_12, s); }
Nn* f(Tt* t, const char* s) { Nn* r = t; if (mc(t, s)) return r; r = 0; Vc<Nn*>& v = t->m_224; Nn** e = v.begin(); Nn** n = v.end(); while (e != n) { r = (*e++)->fd(s); if (r) break; } return r; }
// as ._Z1fP2TtPKc 00b69814
