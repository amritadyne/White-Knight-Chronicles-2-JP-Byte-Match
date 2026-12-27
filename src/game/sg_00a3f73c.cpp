#include "wkc2.h"
struct Cc_00a3f73c { int a[7]; }; struct Kd_00a3f73c { int a[42]; const u8* m_168; void* m_172; }; struct Fp_00a3f73c { void (*f)(Kd_00a3f73c*); void* a; }; static inline const u8* sk(const u8* p, int n) { return p + n; }
static inline const u8* sk2(const u8* p, int n) { n += 4; return p + n; }
extern "C" { extern Fp_00a3f73c g_0157f5d8_[2]; }
extern "C" { int fn_00a402dc(const u8*, u32*); void fn_00a41a38(Cc_00a3f73c*, const u8*, const u8*, int); void fn_00a419b0(Cc_00a3f73c*, int*); }
extern "C" { static void __attribute__((noinline)) stub_00a3f6c4(Cc_00a3f73c*, Kd_00a3f73c*) { __asm__ volatile ("" : : : "memory"); } }
int f_00a3f73c(int, int, int, const u8* k) { u32 n; int m; Cc_00a3f73c c; Kd_00a3f73c d; fn_00a402dc(k, &n); if (g_0157f5d8_[0].f) { fn_00a41a38(&c, k + 4, k + 180, 2); stub_00a3f6c4(&c, &d); fn_00a419b0(&c, &m); d.m_168 = (const u8*)((u32)k + (m + 4)); d.m_172 = g_0157f5d8_[0].a; g_0157f5d8_[0].f(&d); } return n; }
// as ._Z10f_00a3f73ciiiPKh 00a3f73c
