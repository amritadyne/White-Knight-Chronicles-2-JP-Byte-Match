#include "wkc2.h"
struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Fz { int z[5]; u32 (*m_20)(int, u64, void*, void*, void*, u32*); int y[15]; u32 (*m_84)(u64); }; extern "C" { extern Fz* g_0153165c_; }
static u32 __attribute__((noinline)) stub_00a3ca28(Dv*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3d0cc(u32, u32, int) { __asm__ volatile ("" : : : "memory"); }
u32 f(Dv* d, u64 k, void* a, void* b, void* c, u32* o) { u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q == 0) { *(int*)o = 0; if (b && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } } } return r; }
// as ._Z1fP2DvyPvS1_S1_Pj 00a3da6c
