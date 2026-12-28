// flags: -O2
// flags: -O2
#include "wkc2.h"
struct St { char z[140]; u32* m_140; u32 m_144; };
extern "C" St g_015348e4_ = {0};
static u32 __attribute__((noinline)) stub_00a40024(void*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3fc2c(void**) { __asm__ volatile ("" : : : "memory"); }
extern "C" void* memcpy(void*, const void*, u32);
static inline int al(void* o, u32 n) { *(void**)o = 0; return stub_00a40024((void*)((u32)o & ~15u), n); }
u32 f(u32* o) { *o = 0; void* q = 0; u32* p = 0; u32 n = g_015348e4_.m_144; u32 i; u32 k = 10;
if (n) { u32* t = g_015348e4_.m_140; for (i = 0; i < n; i++) if (t[i] == 0) goto found; k = i + 10; }
{ p = 0; u32 r = stub_00a40024(&p, k * 4 & ~3); if (r) return r; if (g_015348e4_.m_140) { memcpy(p, g_015348e4_.m_140, g_015348e4_.m_144 * 4); stub_00a3fc2c((void**)&g_015348e4_.m_140); } i = n; g_015348e4_.m_144 = k; g_015348e4_.m_140 = p; }
found: { int r = stub_00a40024(&q, 180); if (r) return r; *o = i; g_015348e4_.m_140[i] = (u32)q; } return 0; }
// as ._Z1fPj 00a4a29c
