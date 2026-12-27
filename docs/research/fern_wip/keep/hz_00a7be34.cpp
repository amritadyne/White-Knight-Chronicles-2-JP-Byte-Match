#include "wkc2.h"
struct Sz { int z[7]; u32 m_28, m_32; }; struct En { int z[2]; Sz* m_8; char y[36]; s8 m_48, m_49, m_50, m_51; char x[88]; void* m_140; void* m_144; }; struct Gg { int z[16]; En* m_64; int m_68; int y; int m_76; }; extern Gg g_01534ab0_; extern "C" void* fn_00bc80a0(void*, int, u32);
extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; int fn_00aa5d44(void*, const char*, int, const char*, ...); }
static void __attribute__((noinline)) stub_00a92520() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a91634() { __asm__ volatile ("" : : : "memory"); }
int f(int k, int m, int on) { if (k < 0 || k > g_01534ab0_.m_68 - 1) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 2288, "out of range effect id (%d)\n", k); return 0; } En* e = &g_01534ab0_.m_64[k]; int old = e->m_51; m = on ? old | m : old & ~m; if (m == old) return 1; e->m_51 = m; int a = 8, c = 8; if (__builtin_expect(!on, 0)) { if (e->m_140) fn_00bc80a0(e->m_140, 0, e->m_8->m_28);  if (e->m_144) { a = c = 24; fn_00bc80a0(e->m_144, 0, e->m_8->m_32);  } } stub_00a92520(); e->m_48 |= c; g_01534ab0_.m_76 |= a; stub_00a91634(); return 1; }
// as ._Z1fiii 00a7be34
