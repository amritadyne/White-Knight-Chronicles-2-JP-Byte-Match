#include "wkc2.h"
struct Qg_00a2b944 { char z[24]; int m_24; int m_28; }; extern "C" { extern int g_015305b8_; extern Qg_00a2b944* g_014313c0_[]; int fn_00a40bac(void*, int); }
extern "C" u32  fn_00a2e6f8(u32);
extern "C" int  fn_00a30170(u32, int, u32, u32, u32, u32);
extern "C" int  fn_00a40970(void*, int);
u32 f_00a2b944(u32 a, int b, u32 c, u32 d, u32 e, u32 g) { if (g_015305b8_ != 1) return 2; Qg_00a2b944* q = g_014313c0_[0]; if (q->m_24 != 1) return 2000; u32 r = fn_00a2e6f8(fn_00a40bac(&q->m_28, 0)); if (r) return r; r = fn_00a30170(a, b, c, d, e, g); u32 x = fn_00a2e6f8(fn_00a40970(&g_014313c0_[0]->m_28, 0)); if (x) r = x; return r; }
// as ._Z10f_00a2b944jijjjj 00a2b944
