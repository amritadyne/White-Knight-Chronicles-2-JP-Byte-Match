#include "wkc2.h"
struct Pp { union { struct { int a, b; }; u64 v; }; };struct Pq { int a, b; }; struct Ob; struct Vt { int z[3]; void (*m_12)(u32, Pp); Ob* (*m_16)(u32, Pp); int y[2]; s64 (*m_28)(u32, Pp); int x; void (*m_36)(Pp*, u32); }; struct Gq { int z[3]; u32 m_12; }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; extern Gq g_01534a64_; }
struct Ob { char z[104]; Pq m_104; int m_112, y; int m_120, m_124, m_128, m_132; int m_136, m_140, m_144; char w[3052]; Pq m_3200; }; struct Ia { int a, b, c, d; int e, f, g; };
static inline Pp mk(Pq a) { Pp r; r.v = (u32)a.b | ((u64)(u32)a.a << 32); return r; }
int f(Ob* p, Pq id) { Pp i; if (g_01354784_.m_16(g_01534a64_.m_12, mk(p->m_104))) goto er; g_01354784_.m_36(&i, g_01534a64_.m_12); { Ob* q = g_01354784_.m_16(g_01534a64_.m_12, i); if (!q) goto er; q->m_3200 = id; p->m_104 = *(Pq*)&i; return 0; } er: return -1; }
// as ._Z1fP2Ob2Pq 00a5d7f8
