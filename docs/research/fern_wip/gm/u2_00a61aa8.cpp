#include "wkc2.h"
struct Yn; struct Rt { Yn* a; int b; }; struct Yn { int z; Yn* m_4; int m_8; int y[2]; Yn* m_20; }; extern "C" { extern const Rt g_011bcff4_; }
static inline Rt mk(Yn* n) { Rt r; if (n) { r.a = n; r.b = n->m_8; return r; } return g_011bcff4_; }
static inline Rt mk2(Yn* n) { if (!n) return g_011bcff4_; Rt r; r.a = n; r.b = n->m_8; return r; }
static inline Rt mk3(Yn* n) { Rt r = { n, n->m_8 }; return r; }
Rt f(void* a, Rt p) { if (!a) return g_011bcff4_; if (!p.a) return g_011bcff4_; if (p.a->m_8 != p.b) return g_011bcff4_; Rt r; r.a = p.a->m_4; r.b = r.a ? r.a->m_8 : 0; return r; }
// as ._Z1fPv2Rt 00a61aa8
