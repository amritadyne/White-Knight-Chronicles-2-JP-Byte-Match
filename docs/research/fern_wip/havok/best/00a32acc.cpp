#include "wkc2.h"
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3def8() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a3cf08(void*, u64);
struct En { u8 m_0; int m_4, m_8; char y[16]; void (*m_28)(int, void*, int); }; struct Gx { char z[1932]; En m_1932[256]; int m_10124; }; extern "C" { extern Gx g_01531688_; void* memset(void*, int, unsigned int); }
u32 f() { char b[16]; for (int i = 0; i < 255; i++) { En* e = &g_01531688_.m_1932[i];  if (e->m_0 == 1 || e->m_0 == 2) e->m_0 = 4; else if (e->m_0 != 4) continue; fn_00a3cf08(b, ((u64)(u32)e->m_4 << 32) | (u32)e->m_8); if (e->m_28) { e->m_28(13, b, 0); e->m_28 = 0; } e->m_0 = 0; } if (g_01531688_.m_10124) { u32 r = stub_00a2e6f8(stub_00a3def8()); if (r) return r; g_01531688_.m_10124 = 0; } memset(g_01531688_.m_1932, 0, 8192); return 0; }
// as ._Z1fv 00a32acc
