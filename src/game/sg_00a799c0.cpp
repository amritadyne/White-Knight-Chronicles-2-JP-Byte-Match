#include "wkc2.h"
extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm_00a799c0 { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg_00a799c0 { u32 z[2]; u32 m_8; u32 y[6]; Bm_00a799c0* m_36; int m_40; }; extern Gg_00a799c0 g_01534a84_;
extern "C" { static Bm_00a799c0* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm_00a799c0* r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a79c40(int) { int r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a7a138(Bm_00a799c0*) { __asm__ volatile ("" : : : "memory"); } }
Bm_00a799c0* f_00a799c0(int id, const char* n) { if (id >= 0 && id <= g_01534a84_.m_40 - 1) { Bm_00a799c0* b = &g_01534a84_.m_36[id]; if (b->m_12 & 1) return b; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbmg.c", 108, "sgxBmg%s unknown ID (%d)\n", n, id); return 0; }
// as ._Z10f_00a799c0iPKc 00a799c0
