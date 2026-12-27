#include "wkc2.h"
extern "C" int fn_00bc97a0(const char*, const char*);
template <class T_00b69814> struct Vc_00b69814 { u32 c, n; T_00b69814* d; T_00b69814* begin() { return d; } T_00b69814* end() { return d + n; } u32 size() { return n; } T_00b69814* end2() { return begin() + size(); } };
struct Nn_00b69814 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual Nn_00b69814* fd(const char* s); u32 z[2]; const char* m_12; }; struct Tt_00b69814 : Nn_00b69814 { char y[208]; Vc_00b69814<Nn_00b69814*> m_224; };
static inline bool eq(const char* a, const char* b) { if (a) return b && fn_00bc97a0(a, b) == 0; return !b; }
static inline Nn_00b69814* me(Nn_00b69814* t, const char* s) { if (eq(t->m_12, s)) return t; return 0; }
static inline Nn_00b69814* mb(Nn_00b69814* t, const char* s) { return eq(t->m_12, s) ? t : 0; }
static inline bool mc(Nn_00b69814* t, const char* s) { return eq(t->m_12, s); }
Nn_00b69814* f_00b69814(Tt_00b69814* t, const char* s) { Nn_00b69814* r = t; if (mc(t, s)) return r; r = 0; Vc_00b69814<Nn_00b69814*>& v = t->m_224; Nn_00b69814** e = v.begin(); Nn_00b69814** n = v.end(); while (e != n) { r = (*e++)->fd(s); if (r) break; } return r; }
// as ._Z10f_00b69814P11Tt_00b69814PKc 00b69814
