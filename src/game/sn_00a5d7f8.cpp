#include "wkc2.h"
struct Pp_00a5d7f8 { union { struct { int a, b; }; u64 v; }; };struct Pq_00a5d7f8 { int a, b; }; struct Ob_00a5d7f8; struct Vt_00a5d7f8 { int z[3]; void (*m_12)(u32, Pp_00a5d7f8); Ob_00a5d7f8* (*m_16)(u32, Pp_00a5d7f8); int y[2]; s64 (*m_28)(u32, Pp_00a5d7f8); int x; void (*m_36)(Pp_00a5d7f8*, u32); }; struct Gq_00a5d7f8 { int z[3]; u32 m_12; }; extern "C" { extern const Vt_00a5d7f8 g_01354784_; extern u32 g_015349d0_[]; extern Gq_00a5d7f8 g_01534a64_; }
struct Ob_00a5d7f8 { char z[104]; Pq_00a5d7f8 m_104; int m_112, y; int m_120, m_124, m_128, m_132; int m_136, m_140, m_144; char w[3052]; Pq_00a5d7f8 m_3200; }; struct Ia_00a5d7f8 { int a, b, c, d; int e, f, g; };
static inline Pp_00a5d7f8 mk(Pq_00a5d7f8 a) { Pp_00a5d7f8 r; r.v = (u32)a.b | ((u64)(u32)a.a << 32); return r; }
int f_00a5d7f8(Ob_00a5d7f8* p, Pq_00a5d7f8 id) { Pp_00a5d7f8 i; if (g_01354784_.m_16(g_01534a64_.m_12, mk(p->m_104))) goto er; g_01354784_.m_36(&i, g_01534a64_.m_12); { Ob_00a5d7f8* q = g_01354784_.m_16(g_01534a64_.m_12, i); if (!q) goto er; q->m_3200 = id; p->m_104 = *(Pq_00a5d7f8*)&i; return 0; } er: return -1; }
// as ._Z10f_00a5d7f8P11Ob_00a5d7f811Pq_00a5d7f8 00a5d7f8
