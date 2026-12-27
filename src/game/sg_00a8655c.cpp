#include "wkc2.h"
typedef unsigned int u32;
struct Nd_00a8655c { Nd_00a8655c* m_0; Nd_00a8655c* m_4; int m_8; int m_12; };
template<class T_00a8655c> static inline T_00a8655c* nxt(Nd_00a8655c* s) { Nd_00a8655c* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a8655c*)n; }
struct Vn_00a8655c : Nd_00a8655c { char z[38]; signed char m_54; char y; short m_56[8]; }; struct Sn2_00a8655c { char z[18]; short m_18; }; struct Pt_00a8655c { char z[16]; Sn2_00a8655c* m_16; int y; Nd_00a8655c m_24; }; struct Mg_00a8655c { int a, m_4, m_8; }; extern "C" { int fn_00a94c78(int); u32 fn_00a950f4(int, int); void fn_00a94c20(int); void fn_00a8e368(int, int, int, int); }
void f_00a8655c(Pt_00a8655c* p, Mg_00a8655c* q) { int h = p->m_16->m_18; int a = q->m_4; int b = q->m_8; if (!fn_00a94c78(h)) return; u32 v = fn_00a950f4(p->m_16->m_18, b); for (Vn_00a8655c* s = nxt<Vn_00a8655c>(&p->m_24); s; s = nxt<Vn_00a8655c>(s)) { if (s->m_8 == a) { for (int i = 0; i < s->m_54; i++) if (s->m_56[i] >= 0) fn_00a8e368(s->m_56[i], 7, v >> 16, v & 0xffff); } } fn_00a94c20(h); }
// as ._Z10f_00a8655cP11Pt_00a8655cP11Mg_00a8655c 00a8655c
