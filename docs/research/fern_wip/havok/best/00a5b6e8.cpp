#include "wkc2.h"
struct Pp { union { struct { int a, b; }; u64 v; }; };struct Pq { int a, b; }; struct Ob; struct Vt { int z[3]; void (*m_12)(u32, Pp); Ob* (*m_16)(u32, Pp); int y[2]; s64 (*m_28)(u32, Pp); int x; void (*m_36)(Pp*, u32); }; struct Gq { int z[3]; u32 m_12; }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; extern Gq g_01534a64_; }
struct Ob { char z[104]; Pq m_104; int m_112, y; int m_120, m_124, m_128, m_132; int m_136, m_140, m_144; char w[3052]; Pq m_3200; }; struct Ia { int a, b, c, d; int e, f, g; };
struct Ib { int v[4]; }; struct Ic { int v[3]; }; struct Id { int v[7]; };
static int __attribute__((noinline)) stub_00a5d7f8(Ob*, u64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(const Ia* a, Pq* o) { int r = -21; if (!a) return r; if (!o) return r; r = -23; Pp i; g_01354784_.m_36(&i, g_015349d0_[1]); s64 e = g_01354784_.m_28(g_015349d0_[1], i); if (e) return r; r = -10; Ob* p = g_01354784_.m_16(g_015349d0_[1], i); if (p) { *(Id*)&p->m_120 = *(const Id*)a; p->m_112 = e; *o = *(Pq*)&i; r = stub_00a5d7f8(p, (u32)i.b | ((u64)(u32)i.a << 32)); if (r == 0) return r; } g_01354784_.m_12(g_015349d0_[1], i); return r; }
// as ._Z1fPK2IaP2Pq 00a5b6e8
