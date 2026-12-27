#include "wkc2.h"
typedef long long s64; struct Sn { char z[12]; u32 m_12; char z0[2]; s16 m_18; int m_20; char z1[36]; char m_60[228]; u8 m_288, m_289; char z2[14]; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; u8 m_564[4]; } __attribute__((aligned(16))); extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int); int fn_00a88508(void*); void fn_00a92520(); void fn_00a91634(); }
static inline int le(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }
static inline u32 lu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wv { char z[8]; s8 m_8, m_9; char y[6]; u32 m_16, m_20; }; extern "C" { Wv* fn_00a95398(int, int, int); int fn_00aa5014(int, int, int, int); int fn_00a8438c(int); s64 fn_00a84348(int); float fn_00a84314(int); float fn_00a842e0(int); float fn_00a842ac(int); }
void f(Sn* s) { int h = s->m_304; if (h < 0) return; fn_00a92520(); int f = s->m_12; int r = fn_00a8438c(h); f = (f & ~352) | (r & 352); if (r & 64) f |= 2; else f &= ~2; if (r & 4) f &= ~66; if (!(r & 2)) { f &= ~2; f |= 16; } s->m_12 = f; s64 t = fn_00a84348(h); if (t >= 0) s->m_544 = t; s->m_552 = fn_00a84314(h); s->m_556 = fn_00a842e0(h); s->m_560 = fn_00a842ac(h); fn_00a91634(); }
// as ._Z1fP2Sn 00aa389c
