#include "wkc2.h"
struct Pp_00a31e14 { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp_00a31e14& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp_00a31e14& p) { return *(const ua*)&p; }
struct Ad_00a31e14 { int m_0; u8 m_4[16]; u32 m_20; }; struct Gp_00a31e14 { char z[8]; u32 m_8; }; struct Gv_00a31e14 { char z[152]; u32 (*m_152)(u32, u64, u32); }; extern "C" { extern int g_01531688_[]; extern Gv_00a31e14* g_01531668_; extern Gp_00a31e14* g_014313c0_; }
extern "C" { static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a3cfac(void*, const void*);
extern "C" void  fn_00a3cfac(void*, const void*);
u32 f_00a31e14(const Ad_00a31e14* a) { if (!a) return 3; Pp_00a31e14 i; u32 r = 0; if (g_01531688_[0] && g_01531668_) { u32 p = a->m_20;  r = 2; if (a->m_0 == 3) { fn_00a3cfac(&i, a->m_4); r = g_01531668_->m_152(g_014313c0_->m_8, F2(i), p); } else if (a->m_0 == 8) { __builtin_memset(&i, 0, 8); __builtin_memcpy(&i, a->m_4, 4); g_01531668_->m_152(g_014313c0_->m_8, F2(i), p); __builtin_memcpy(&i, a->m_4 + 4, 4); r = g_01531668_->m_152(g_014313c0_->m_8, F5(i), p); } } return stub_00a2e6f8(r); }
// as ._Z10f_00a31e14PK11Ad_00a31e14 00a31e14
