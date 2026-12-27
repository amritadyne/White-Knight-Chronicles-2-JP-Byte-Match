#include "wkc2.h"
extern "C" u32  fn_00a2e6f8(u32);
extern "C" u32  fn_00a32a04();
extern "C" u32  fn_00a329c8();
struct Gv_00a2b398 { char z[20]; u32 (*m_20)(void*, int, int, int, int, int, int, void*, void*); }; extern "C" { extern Gv_00a2b398* g_01531660_; }
u32 f_00a2b398(void* a, int b, int c, int d, int e_, int f, int g_, void* h, void* j) { u32 r = fn_00a2e6f8(fn_00a32a04()); if (r) return r; u32 k = 15; Gv_00a2b398* g = g_01531660_; if (g) k = g->m_20(a, b, c, d, e_, f, g_, h, j); u32 e = fn_00a2e6f8(fn_00a329c8()); if (e) return e; return k; }
// as ._Z10f_00a2b398PviiiiiiS_S_ 00a2b398
