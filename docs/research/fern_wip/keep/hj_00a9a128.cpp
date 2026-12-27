#include "wkc2.h"
struct Sq; struct Fl { char z[8]; u16 m_8, m_10; int m_12; u32 m_16; u8 m_20[4]; }; struct Vo { char z[20]; Fl* m_20; s16 m_24; char z1[4]; s16 m_30, m_32; char z2[30]; u8* m_64; u32 m_68; u8* m_72; }; struct Ev { int z, m_4, m_8, m_12, m_16; };
extern "C" { void fn_00a98008(Sq*, int); int fn_00a94c78(int); Fl* fn_00a95188(int, int, int); Vo* fn_00a98a38(Sq*, int, int, int, int); void fn_00a94c20(int); }
static inline u16 b2(u16 v) { return (v >> 8) | (v << 8); } static inline u32 b4(u32 v) { return (v << 24) | ((v << 8) & 0xff0000) | (v >> 24) | ((v >> 8) & 0xff00); } static inline u32 b5(u32 v) { return (v << 24) | ((v >> 24) & 0xff) | ((v << 8) & 0xff0000) | ((v >> 8) & 0xff00); }
static inline s16 q2(u16 v) { return (v << 8) | ((v >> 8) & 0xff); }
static inline u32 q4(u32 v) { return ((v >> 24) & 0xff) | ((v >> 8) & 0xff00) | ((v << 8) & 0xff0000) | (v << 24); }
void f(Sq* s, const Ev* e) { int a = e->m_4, b = e->m_8, k = e->m_12, n = e->m_16; fn_00a98008(s, a); if (!fn_00a94c78(b)) return; Fl* f = fn_00a95188(b, k, n); if (f) { Vo* v = fn_00a98a38(s, a, 0, q2(f->m_8), q2(f->m_10)); if (v) { v->m_20 = f; v->m_68 = q4(f->m_16); v->m_24 = b; v->m_30 = k; v->m_32 = n; v->m_72 = v->m_64 = f->m_20; return; } } if (b >= 0) fn_00a94c20(b); }
// as ._Z1fP2SqPK2Ev 00a9a128
