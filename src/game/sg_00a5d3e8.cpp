#include "wkc2.h"
struct Pp_00a5d3e8 { union { struct { int a, b; }; u64 v; }; };struct Pq_00a5d3e8 { int a, b; }; struct Ob_00a5d3e8; struct Vt_00a5d3e8 { int z[3]; void (*m_12)(u32, Pp_00a5d3e8); u32 (*m_16)(u32, Pp_00a5d3e8); int y[2]; s64 (*m_28)(u32, Pp_00a5d3e8); int x; void (*m_36)(Pp_00a5d3e8*, u32); }; struct Gq_00a5d3e8 { int z[3]; u32 m_12; }; extern "C" { extern const Vt_00a5d3e8 g_01354784_; extern u32 g_015349d0_[]; extern Gq_00a5d3e8 g_01534a64_; }
struct Ob_00a5d3e8 { char z[104]; Pq_00a5d3e8 m_104; }; struct Sl_00a5d3e8 { int m_0, m_4; void* m_8; int m_12; void* m_16; }; struct Ow_00a5d3e8 { char z[36]; int m_36; }; struct V2t_00a5d3e8 { int z[10]; int (*m_40)(void*); }; extern "C" { extern const V2t_00a5d3e8 g_01354468_; }
static inline Pp_00a5d3e8 mk(Pq_00a5d3e8 a) { Pp_00a5d3e8 r; r.v = (u32)a.b | ((u64)(u32)a.a << 32); return r; }
extern "C" Ob_00a5d3e8*  fn_00a59cc8(Ow_00a5d3e8*);
int f_00a5d3e8(u32* o, int z, void* p, void* u, int a, Ow_00a5d3e8* w) { if (z || !a || !p || !o || !w) return -21; Ob_00a5d3e8* b = fn_00a59cc8(w); if (!b) return -11; u32 h = g_01354784_.m_16(g_01534a64_.m_12, mk(b->m_104)) + 3168; int k = w->m_36; Sl_00a5d3e8* s = (Sl_00a5d3e8*)h; s->m_0 = a; s->m_4 = k; s->m_8 = p; s->m_16 = u; s->m_12 = g_01354468_.m_40(p); *o = h; return 0; }
// as ._Z10f_00a5d3e8PjiPvS0_iP11Ow_00a5d3e8 00a5d3e8
