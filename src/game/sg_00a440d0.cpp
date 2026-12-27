#include "wkc2.h"
struct Gm_00a440d0 { char z[9]; u8 m_9; char y[2]; char m_12[4]; }; extern "C" { extern Gm_00a440d0 g_01534708_; }
extern "C" void fn_00a4434c();
extern "C" { static u32 __attribute__((noinline)) stub_00a43dd4(char*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a440d0() { u32 r = 1600; if (g_01534708_.m_9 != 1) { fn_00a4434c(); r = stub_00a43dd4(g_01534708_.m_12); if (r == 0) g_01534708_.m_9 = 1; } return r; }
// as ._Z10f_00a440d0v 00a440d0
