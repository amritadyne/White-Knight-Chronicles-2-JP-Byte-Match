#include "wkc2.h"
struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp& p) { return *(const ua*)&p; }
struct Pt { u16* a; u32 b; }; struct Bf { Pt m_0[8]; u32 m_64; int m_68; }; struct Gp { char z[8]; u32 m_8; }; struct Gv { char z[80]; u32 (*m_80)(u32, int, u64, u32, Bf*); }; extern "C" { extern Gv* g_01531668_; extern Gp* g_014313c0_; }
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a3ce2c(u64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline void ad(Bf* b, u32 p, u32 n) { if (b->m_68 < 8) { b->m_0[b->m_68].a = (u16*)p; b->m_0[b->m_68].b = n; b->m_64 += n; b->m_68++; } }
static inline void rm(Bf* b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }
u32 f(Pp id, u32 p, u32 t, u32 k, Bf* b) { if (t > 5 || k > 255 || !b || !b->m_64) return 3; if (b->m_64 > 1398) return 26; if (stub_00a3ce2c(F2(id))) return 3; u8 hd[2]; hd[0] = t; hd[1] = k; if (b->m_68 <= 7) { int i = b->m_68; b->m_0[i].a = (u16*)((u32)hd); b->m_0[i].b = 2; b->m_64 += 2; b->m_68++; } u32 r = g_01531668_->m_80(g_014313c0_->m_8, 0, F5(id), p, b); b->m_68--; b->m_64 -= b->m_0[b->m_68].b; return stub_00a2e6f8(r); }
// as ._Z1f2PpjjjP2Bf 00a332d8
