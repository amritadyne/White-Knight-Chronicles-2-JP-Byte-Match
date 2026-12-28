#include "wkc2.h"
struct Bk_00a41c68_00a41c68 { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20; u16* m_24; };
extern "C" { extern Bk_00a41c68_00a41c68 g_015346b8_; }
extern "C" { static u32 __attribute__((noinline)) stub_00a41d7c(u32, u32, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
#define g g_015346b8_
extern "C" u32 fn_00a41c68(u32* o, u32 k, const char* a) { u32* q = &g.m_16[k]; if (!g.m_16) return 5; s32 i = *q; if ((u16*)i > g.m_24) return 1003; *q = 1 + i; u32 r = stub_00a41d7c(i, k, (void*)a); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r; }
// as .fn_00a41c68 00a41c68
