#include "wkc2.h"
struct X8 { int z[2]; int m_8; }; struct Xx { u32 m_0; X8* m_4; int m_8; }; struct Ft { int z[11]; void (*m_44)(u32, u16, int, const u8*); }; extern "C" { extern Ft* g_01534420_; }
extern "C" void fn_00a401d8(const u8*, u16*);
static u32 __attribute__((noinline)) stub_00a4f8d4(Xx*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Xx* x, int t, const u8* p, int n) { u32 k = 0xffff; if (t == 27) { u16 w; fn_00a401d8(p, &w); k = w; p += 2; n -= 2; } if (n != 64) return 2; g_01534420_->m_44(x->m_0 & 0x3fffffff, k, x->m_4->m_8, p); u32 r = 0; if (x->m_8 == 3) { r = stub_00a4f8d4(x); if (r == 0) x->m_8 = 4; } return r; }
// as ._Z1fP2XxiPKhi 00a4fb0c
