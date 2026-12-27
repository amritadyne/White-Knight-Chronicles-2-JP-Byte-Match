#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
struct Vc : Nd { int m_12; struct Pt* m_16; char z[34]; s8 m_54; char z55; s16 m_56[27]; }; struct Pt { char z[24]; Nd m_24; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
static inline void ko(Vc* v) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } }
void f(int h, int v_, int k) { Vc* v = (Vc*)v_; for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { if (k || v->m_56[i] != h) fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } for (Vc* w = nxt<Vc>(&v->m_16->m_24); w; w = nxt<Vc>(w)) if (w != v && w->m_8 == v->m_8) ko(w); }
// as ._Z1fiii 00a85fa8
