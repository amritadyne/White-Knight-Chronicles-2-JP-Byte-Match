#include "wkc2.h"
struct X8_00a4fb0c { int z[2]; u32 m_8; }; struct Xx_00a4fb0c { u32 m_0; X8_00a4fb0c* m_4; int m_8; }; struct Ft_00a4fb0c { int z[11]; void (*m_44)(u32, u16, u32, const u8*); }; extern "C" { extern Ft_00a4fb0c* g_01534420_; }
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" { static u32 __attribute__((noinline)) stub_00a4f8d4(Xx_00a4fb0c*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a4fb0c(Xx_00a4fb0c* x, int t, const u8* p, int n) { u32 k = 0xffff; if (t == 27) { u16 w; fn_00a401d8(p, &w); k = w; p += 2; n -= 2; } if (n != 64) return 2; g_01534420_->m_44(x->m_0 & 0x3fffffff, k, x->m_4->m_8, p); u32 r = 0; if (x->m_8 == 3) { r = stub_00a4f8d4(x); if (r == 0) x->m_8 = 4; } return r; }
// as ._Z10f_00a4fb0cP11Xx_00a4fb0ciPKhi 00a4fb0c
