#include "wkc2.h"
struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp& p) { return *(const ua*)&p; }
struct Dv { int z[2]; int m_8; int m_12; }; struct Vt { char z[20]; int (*m_20)(int, u64, void*, void*, void*, void*); int y; int (*m_28)(int, u64, void*, void*, void*); int (*m_32)(int, void*, u64, void*); char w[48]; u32 (*m_84)(u64); }; extern "C" { extern const Vt* g_0153165c_; }
static u32 __attribute__((noinline)) stub_00a3ca28(Dv*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3d0cc(u32, u32, int) { __asm__ volatile ("" : : : "memory"); }
u32 f(Dv* d, Pp k, void* a, void* b, void* c, u32* o) { u32 r = 2; int q = g_0153165c_->m_84(F2(k)); if (q) return r; *o = q; if (b && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, F5(k), a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } } return r; }
// as ._Z1fP2Dv2PpPvS2_S2_Pj 00a3da6c
