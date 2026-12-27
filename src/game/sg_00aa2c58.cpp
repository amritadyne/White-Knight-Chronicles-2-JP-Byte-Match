#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
typedef long long s64; struct Sn_00aa2c58 { char z[12]; u32 m_12; char z0[2]; s16 m_18; int m_20; char z1[36]; char m_60[228]; u8 m_288, m_289; char z2[14]; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; u8 m_564[4]; } __attribute__((aligned(16))); extern "C" { static Sn_00aa2c58* __attribute__((noinline)) stub_00a9c84c(int, const char*) { Sn_00aa2c58* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int); int fn_00a88508(void*); void fn_00a92520(); void fn_00a91634(); }
static inline bool ck(int i) { if ((u32)i > 3) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1996, "out of filter index (%d)", i); return false; } return true; }
static inline void sb(u8* p, int b, int on) { int v = on ? b : 0; if ((p[1] & b) != v) { fn_00a92520(); p[0] |= b; p[1] = (p[1] & ~b) | v; fn_00a91634(); } }
void f_00aa2c58(int id) { Sn_00aa2c58* s = stub_00a9c84c(id, "Release"); if (s) { sb(&s->m_288, 8, 1); fn_00a92520(); s->m_12 |= 8; fn_00a91634(); } }
// as ._Z10f_00aa2c58i 00aa2c58
