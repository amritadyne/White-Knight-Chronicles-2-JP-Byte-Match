#include "wkc2.h"
typedef long long s64; struct Sn_00aa3778 { char z[12]; u32 m_12; char z0[2]; s16 m_18; int m_20; char z1[36]; char m_60[228]; u8 m_288, m_289; char z2[14]; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; u8 m_564[4]; } __attribute__((aligned(16))); extern "C" { Sn_00aa3778* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int); int fn_00a88508(void*); void fn_00a92520(); void fn_00a91634(); }
static inline int le(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }
static inline u32 lu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wv_00aa3778 { char z[8]; s8 m_8, m_9; char y[6]; u32 m_16, m_20; }; extern "C" { Wv_00aa3778* fn_00a95398(int, int, int); int fn_00aa5014(int, int, int, int); u32 fn_00a8438c(int); s64 fn_00a84348(int); float fn_00a84314(int); float fn_00a842e0(int); float fn_00a842ac(int); }
void f_00aa3778(Sn_00aa3778* s, int* a, int* b) { *a = 16; int p, q; int c = 0, d = 0; Wv_00aa3778* w; if (s->m_18 >= 0 && (w = fn_00a95398(s->m_18, s->m_20, 0)) != 0) { p = w->m_8; q = w->m_9; c = lu(w->m_16); d = lu(w->m_20); } else { p = s->m_20 >> 16; q = (u16)s->m_20; } *b = fn_00aa5014(p, q, c, d); }
// as ._Z10f_00aa3778P11Sn_00aa3778PiS1_ 00aa3778
