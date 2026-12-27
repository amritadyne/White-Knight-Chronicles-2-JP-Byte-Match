#include "wkc2.h"
struct Gm { char z[9]; u8 m_9; char y[2]; char m_12[4]; }; extern "C" { extern Gm g_01534708_; }
extern "C" void fn_00a4434c();
extern "C" u32 fn_00a43dd4(char*);
u32 f() { u32 r = 1600; if (g_01534708_.m_9 != 1) { fn_00a4434c(); r = fn_00a43dd4(g_01534708_.m_12); if (r == 0) g_01534708_.m_9 = 1; } return r; }
// as ._Z1fv 00a440d0
