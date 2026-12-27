#include "wkc2.h"
struct Yn; struct Rt { Yn* a; int b; }; struct Yn { int z; Yn* m_4; int m_8; int y[2]; Yn* m_20; }; extern "C" { extern const Rt g_011bcff4_; }
static inline Rt mk(Yn* n) { Rt r; if (n) { r.a = n; r.b = n->m_8; return r; } return g_011bcff4_; }
static inline Rt mk2(Yn* n) { if (!n) return g_011bcff4_; Rt r; r.a = n; r.b = n->m_8; return r; }
static inline Rt mk3(Yn* n) { Rt r = { n, n->m_8 }; return r; }
Rt f(void* a, char* b) { if (!a) goto z; if (!b) return g_011bcff4_; { Yn* n = (Yn*)(b - 12); if (!n) goto z; if (!n->m_8) return g_011bcff4_; Rt r; r.a = n; r.b = n->m_8; return r; } z: return g_011bcff4_; }
// as ._Z1fPvPc 00a619ec
