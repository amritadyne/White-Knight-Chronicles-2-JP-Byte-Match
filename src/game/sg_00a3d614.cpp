#include "wkc2.h"
struct Pp_00a3d614 { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp_00a3d614& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp_00a3d614& p) { return *(const ua*)&p; }
struct Dv_00a3d614 { int z[2]; int m_8; int m_12; }; struct Vt_00a3d614 { char z[20]; int (*m_20)(int, u64, void*, void*, void*, void*); int y; int (*m_28)(int, u64, void*, void*, void*); int (*m_32)(int, void*, u64, void*); char w[48]; int (*m_84)(u64); }; extern "C" { extern const Vt_00a3d614* g_0153165c_; }
extern "C" { static u32 __attribute__((noinline)) stub_00a3ca28(Dv_00a3d614*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a3d0cc(u32, u32, int) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a3d614(Dv_00a3d614* d, u32* o, Pp_00a3d614 k, void* a) { u32 r = 2; if (o) { *o = 0; if (g_0153165c_->m_84(F2(k)) == 0 && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 3) { r = g_0153165c_->m_32(d->m_8, o, F5(k), a); if (r == 0) stub_00a3d0cc(28, 0, 0); } } } return r; }
// as ._Z10f_00a3d614P11Dv_00a3d614Pj11Pp_00a3d614Pv 00a3d614
