#include "wkc2.h"
struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; struct Pp { union { struct { int a, b; }; u64 v; }; };struct Pq { int a, b; }; struct Vu { int z[4]; void* (*m_16)(u32, Pp); void (*m_20)(Pp*, u32); void (*m_24)(Pp*, u32, Pp); int (*m_28)(u32, Pp); Un* (*m_32)(u32, Pp); }; extern "C" { extern const Vu g_013547b8_; extern u32 g_015349c8_[]; }
u32 f(Pq p) { u32 n = 0; Pp i; Pp q __attribute__((aligned(16))); g_013547b8_.m_20(&i, g_015349c8_[1]); while (!g_013547b8_.m_28(g_015349c8_[1], i)) { Un* u = g_013547b8_.m_32(g_015349c8_[1], i); if (u && u->m_4 == p.a) n += u->m_8 == p.b; g_013547b8_.m_24(&q, g_015349c8_[1], i); i.a = q.a; i.b = q.b; } return n; }
// as ._Z1f2Pq 00a58744
