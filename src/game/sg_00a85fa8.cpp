#include "wkc2.h"
struct Nd_00a85fa8 { Nd_00a85fa8* m_0; Nd_00a85fa8* m_4; int m_8; };
struct Vc_00a85fa8 : Nd_00a85fa8 { int m_12; struct Pt_00a85fa8* m_16; char z[34]; s8 m_54; char z55; s16 m_56[27]; }; struct Pt_00a85fa8 { char z[24]; Nd_00a85fa8 m_24; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
template<class T_00a85fa8> static inline T_00a85fa8* nxt(Nd_00a85fa8* s) { Nd_00a85fa8* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a85fa8*)n; }
static inline void ko(Vc_00a85fa8* v) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } }
void f_00a85fa8(int h, int v_, int k) { Vc_00a85fa8* v = (Vc_00a85fa8*)v_; for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { if (k || v->m_56[i] != h) fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } for (Vc_00a85fa8* w = nxt<Vc_00a85fa8>(&v->m_16->m_24); w; w = nxt<Vc_00a85fa8>(w)) if (w != v && w->m_8 == v->m_8) ko(w); }
// as ._Z10f_00a85fa8iii 00a85fa8
