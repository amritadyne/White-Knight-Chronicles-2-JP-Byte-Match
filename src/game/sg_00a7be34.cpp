#include "wkc2.h"
struct Sz_00a7be34 { int z[7]; u32 m_28, m_32; }; struct En_00a7be34 { int z[2]; Sz_00a7be34* m_8; char y[36]; s8 m_48, m_49, m_50, m_51; char x[88]; void* m_140; void* m_144; }; struct Gg_00a7be34 { int z[16]; En_00a7be34* m_64; int m_68; int y; int m_76; }; extern Gg_00a7be34 g_01534ab0_; extern "C" void* fn_00bc80a0(void*, int, u32);
extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; int fn_00aa5d44(void*, const char*, int, const char*, ...); }
extern "C" void  fn_00a92520();
extern "C" void  fn_00a91634();
int f_00a7be34(int k, int m, int on) { if (k < 0 || k > g_01534ab0_.m_68 - 1) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 2288, "out of range effect id (%d)\n", k); return 0; } En_00a7be34* e = &g_01534ab0_.m_64[k]; int old = e->m_51; m = on ? old | m : old & ~m; if (m == old) return 1; e->m_51 = m; int a; int c; if (on) { a = 8; c = 8; } else { if (e->m_140) fn_00bc80a0(e->m_140, 0, e->m_8->m_28);  a = 24; c = 24; if (e->m_144) fn_00bc80a0(e->m_144, 0, e->m_8->m_32);  } fn_00a92520(); e->m_48 |= c; g_01534ab0_.m_76 |= a; fn_00a91634(); return 1; }
// as ._Z10f_00a7be34iii 00a7be34
