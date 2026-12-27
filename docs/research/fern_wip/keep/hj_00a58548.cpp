#include "wkc2.h"
struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; struct Pp { union { struct { int a, b; }; u64 v; }; };struct Vu { int z[4]; void* (*m_16)(u32, Pp); Pp (*m_20)(u32); Pp (*m_24)(u32, Pp); int (*m_28)(u32, Pp); Un* (*m_32)(u32, Pp); }; extern "C" { extern const Vu g_013547b8_; extern u32 g_015349c8_[]; }
int f(void* o, int a, int b, Un** r) { u32 l = g_015349c8_[1]; if (!o || !r) return -21; if (!a) return -12; Pp n; Pp i = g_013547b8_.m_20(l); while (!g_013547b8_.m_28(l, i)) { Un* u = g_013547b8_.m_32(l, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; n = g_013547b8_.m_24(l, i); i = n; } return -12; }
// as ._Z1fPviiPP2Un 00a58548
