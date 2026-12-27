#include "wkc2.h"
typedef long long s64; struct Ls { Ls *n, *p; }; struct Cb { char z[4]; void (*m_4)(void*); char z1[16]; void (*m_24)(void*); void (*m_28)(void*, int*, int*); };
struct Sn { Ls l; int m_8; u32 m_12; char z0[2]; s16 m_18; int m_20; char z9[10]; s16 m_34; char z1[24]; char m_60[228]; u8 m_288, m_289; char z2[3]; u8 m_293; char z22[2]; Cb* m_296; int m_300; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; };
extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00a92520(); void fn_00a91634(); u32 fn_00a9844c(int); float fn_00a98418(int); float fn_00a983e4(int); float fn_00a983b0(int); void fn_00a7a920(int); int fn_00a7af6c(u32, int, u32); void fn_00a79f8c(int, int, int); void fn_00a94c20(int); }
void f(Sn* s, float t) { int h = s->m_304; if (h < 0) return; fn_00a92520(); u32 f = s->m_12; u32 r = fn_00a9844c(h); f = (f & ~322) | 32 | (r & 322); if (r & 4) f &= ~66; if (!(r & 2)) { f &= ~2; f |= 16; } s->m_12 = f; if (!(r & 4)) s->m_544 += (int)(t * 48000.0f); s->m_552 = fn_00a98418(h); s->m_556 = fn_00a983e4(h); s->m_560 = fn_00a983b0(h); fn_00a91634(); }
// as ._Z1fP2Snf 00aa46b8
