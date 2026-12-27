#include "wkc2.h"
typedef unsigned int u32;
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Vn : Nd { char z[38]; signed char m_54; char y; short m_56[8]; }; struct Sn2 { char z[18]; short m_18; }; struct Pt { char z[16]; Sn2* m_16; int y; Nd m_24; }; struct Mg { int a, m_4, m_8; }; extern "C" { int fn_00a94c78(int); u32 fn_00a950f4(int, int); void fn_00a94c20(int); void fn_00a8e368(int, int, int, int); }
void f(Pt* p, Mg* q) { int h = p->m_16->m_18; int a = q->m_4; int b = q->m_8; if (!fn_00a94c78(h)) return; u32 v = fn_00a950f4(p->m_16->m_18, b); for (Vn* s = nxt<Vn>(&p->m_24); s; s = nxt<Vn>(s)) { if (s->m_8 == a) { for (int i = 0; i < s->m_54; i++) if (s->m_56[i] >= 0) fn_00a8e368(s->m_56[i], 7, v >> 16, v & 0xffff); } } fn_00a94c20(h); }
// as ._Z1fP2PtP2Mg 00a8655c
