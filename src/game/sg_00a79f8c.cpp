#include "wkc2.h"
extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm_00a79f8c { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg_00a79f8c { u32 z[2]; u32 m_8; u32 y[6]; Bm_00a79f8c* m_36; int m_40; }; extern Gg_00a79f8c g_01534a84_;
extern "C" { static Bm_00a79f8c* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm_00a79f8c* r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a79c40(u64) { int r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a7a138(Bm_00a79f8c*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a79f8c(int id, int a, int b) { int zz0_ = a; Bm_00a79f8c* p = stub_00a799c0(id, "AlignBuf"); int o = 0; if (p) { int s = p->m_28; if (zz0_ > 0) { u32 s0 = s; s = (zz0_ + s - 1) / zz0_ * zz0_; o = s - s0; } int n = p->m_32 - o; if (0 < b) n = n / b * b; p->m_40 = s; p->m_44 = n; p->m_48 = zz0_; p->m_52 = b; } }
// as ._Z10f_00a79f8ciii 00a79f8c
