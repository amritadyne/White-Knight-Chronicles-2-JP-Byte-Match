// flags: -O2
#include "wkc2.h"
extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg { u32 z[2]; u32 m_8; u32 y[6]; Bm* m_36; int m_40; }; extern Gg g_01534a84_;
static Bm* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm* r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_00a79c40(int) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static void __attribute__((noinline)) stub_00a7a138(Bm*) { __asm__ volatile ("" : : : "memory"); }
void f(Bm* p) { if (p->m_22 > 0) return; if (p->m_72 == 0) return; u16 k = p->m_64; if (p->m_84 < k) return; fn_00a92520(); p->m_22++; fn_00a91634(); p->m_72(p->m_80, p->m_76); fn_00a92520(); p->m_22--; fn_00a91634(); }
// as ._Z1fP2Bm 00a7a138
