#include "wkc2.h"
extern "C" u32  fn_00a2e6f8(u32);
extern "C" u32  fn_00a32a04();
extern "C" u32  fn_00a329c8();
struct Gv_00a2af5c { char z[68]; int (*m_68)(void*, int); }; extern "C" { extern Gv_00a2af5c* g_01531660_; }
u32 f_00a2af5c(int* o, void* a, int b) { if (!a) return 3; u32 r = fn_00a2e6f8(fn_00a32a04()); if (r) return r; if (!o) return 3; Gv_00a2af5c* g = g_01531660_; u32 k = 0; if (g) { *o = g->m_68(a, b); } else { *o = 0; k = 15; } u32 e = fn_00a2e6f8(fn_00a329c8()); if (e) return e; return k; }
// as ._Z10f_00a2af5cPiPvi 00a2af5c
