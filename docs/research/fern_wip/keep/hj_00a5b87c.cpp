#include "wkc2.h"
struct Pp { union { struct { int a, b; }; u64 v; }; };struct Pq { int a, b; }; struct Ob; struct Vt { int z[3]; void (*m_12)(u32, Pp); Ob* (*m_16)(u32, Pp); int y[2]; s64 (*m_28)(u32, Pp); int x; void (*m_36)(Pp*, u32); }; struct Gq { int z[3]; u32 m_12; }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; extern Gq g_01534a64_; }
struct Ob { char z[296]; int m_296; int m_300, m_304; }; struct Ot { Pq a, b; int c, z[4]; int d; };
static int __attribute__((noinline)) stub_00a59fa8(void*, Ob*, Ob*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Pq id, Ot* o, Ob** pa, Ob** pb, void* k) { o->d = 0; o->a.a = 0; o->a.b = 0; o->b.a = 0; o->b.b = 0; o->c = 0; o->z[0] = 0; o->z[1] = 0; o->z[2] = 0; o->z[3] = 0; Pp i, j; i.b = id.b; i.a = id.a; Ob* q = g_01354784_.m_16(g_015349d0_[0], i); *pa = q; if (!q) return -16; int x = q->m_300, y = q->m_304; j.a = x; j.b = y; Ob* s = g_01354784_.m_16(g_015349d0_[1], j); *pb = s; if (!s) return -11; o->a = *(Pq*)&i; o->b = *(Pq*)&j; o->c = (*pa)->m_296; o->d = stub_00a59fa8(k, *pa, s); return 0; }
// as ._Z1f2PqP2OtPP2ObS4_Pv 00a5b87c
