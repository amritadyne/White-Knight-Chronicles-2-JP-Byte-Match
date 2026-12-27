#include "wkc2.h"
struct Pr { u32 a, b; }; struct E16 { char z[16]; }; struct Cf { char m_0[256]; u8 m_256; char y[15]; void (*m_272)(E16*); }; struct L3 { char b[256]; u32 m_256[2]; void (*m_264)(void*); }; struct Gs { char z[1408]; char m_1408[256]; void (*m_1664)(E16*); E16 m_1668[16]; u32 m_1924, m_1928; }; struct Cx { u32 m_0[32]; u32 m_128, m_132; };
Gs g_01531688_ = {1};
extern "C" { void fn_00bc80a0(void*, int, u32); void fn_00bc8af0(void*, const void*, u32); void fn_00a3cfac(u32*, const u8*); u32 fn_00a3e2c0(L3*); void fn_00a3224c(void*); u32 fn_00a2e6f8(u32); void fn_00a3cf08(E16*, u64); }
static inline u64 q(const u32* p) { return ((u64)p[0] << 32) | p[1]; }
static inline u64 r8(const u8* p) { return q((const u32*)p); }
void f(const Cx* s_c) { fn_00bc80a0(g_01531688_.m_1408, 0, 256); for (int i = 0; i < 16; i++) fn_00a3cf08(&g_01531688_.m_1668[i], ((u64)s_c->m_0[i * 2] << 32) | s_c->m_0[i * 2 + 1]); g_01531688_.m_1924 = s_c->m_128; g_01531688_.m_1928 = fn_00a2e6f8(s_c->m_132); g_01531688_.m_1664(g_01531688_.m_1668); g_01531688_.m_1664 = 0; }
// as ._Z1fPK2Cx 00a3224c
