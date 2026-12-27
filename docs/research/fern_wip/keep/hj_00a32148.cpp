#include "wkc2.h"
struct Pr { u32 a, b; }; struct E16 { char z[16]; }; struct Cf { char m_0[256]; u8 m_256; char y[15]; void (*m_272)(E16*); }; struct L3 { char b[256]; u32 m_256[2]; void (*m_264)(void*); }; struct Gs { char z[1408]; char m_1408[256]; void (*m_1664)(E16*); E16 m_1668[16]; u32 m_1924, m_1928; }; Gs g_01531688_ = {1};
extern "C" { void fn_00bc80a0(void*, int, u32); void fn_00bc8af0(void*, const void*, u32); void fn_00a3cfac(u32*, const u8*); u32 fn_00a3e2c0(L3*); void fn_00a3224c(void*); u32 fn_00a2e6f8(u32); void fn_00a3cf08(E16*, u64); }
static u32 __attribute__((noinline)) stub_00a31fb8(int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(const Cf* s) { if (!s || !s->m_272) return 3; u32 r; if (s->m_256) { L3 l; fn_00bc80a0(&l, 0, 268); fn_00bc8af0(l.b, s, 256); fn_00a3cfac(l.m_256, &s->m_256); l.m_264 = fn_00a3224c; r = fn_00a2e6f8(fn_00a3e2c0(&l)); } else { fn_00bc8af0(g_01531688_.m_1408, s, 256); r = stub_00a31fb8(0); } if (!r) g_01531688_.m_1664 = s->m_272; return r; }
// as ._Z1fPK2Cf 00a32148
