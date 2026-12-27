#include "wkc2.h"
struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp& p) { return *(const ua*)&p; }
struct Ad { int m_0; u8 m_4[16]; u32 m_20; }; struct Gp { char z[8]; u32 m_8; }; struct Gv { char z[152]; u32 (*m_152)(u32, u64, u32); }; extern "C" { extern int g_01531688_[]; extern Gv* g_01531668_; extern Gp* g_014313c0_; }
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a3cfac(void*, const void*);
static void __attribute__((noinline)) stub_00a3cfac(void*, const void*) { __asm__ volatile ("" : : : "memory"); }
u32 f(const Ad* a) { if (!a) return 3; Pp i; u32 r = 0; if (g_01531688_[0] && g_01531668_) { u32 p = a->m_20;  r = 2; if (a->m_0 == 3) { fn_00a3cfac(&i, a->m_4); r = g_01531668_->m_152(g_014313c0_->m_8, F2(i), p); } else if (a->m_0 == 8) { __builtin_memset(&i, 0, 8); __builtin_memcpy(&i, a->m_4, 4); g_01531668_->m_152(g_014313c0_->m_8, F2(i), p); __builtin_memcpy(&i, a->m_4 + 4, 4); r = g_01531668_->m_152(g_014313c0_->m_8, F5(i), p); } } return stub_00a2e6f8(r); }
// as ._Z1fPK2Ad 00a31e14
