#include "wkc2.h"
struct Pp { union { struct { int a, b; }; u64 v; }; };struct Pq { int a, b; }; struct Ob; struct Vt { int z[3]; void (*m_12)(u32, Pp); u32 (*m_16)(u32, Pp); int y[2]; s64 (*m_28)(u32, Pp); int x; void (*m_36)(Pp*, u32); }; struct Gq { int z[3]; u32 m_12; }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; extern Gq g_01534a64_; }
struct Ob { char z[104]; Pq m_104; }; struct Sl { int m_0, m_4; void* m_8; int m_12; void* m_16; }; struct Ow { char z[36]; int m_36; }; struct V2t { int z[10]; int (*m_40)(void*); }; extern "C" { extern const V2t g_01354468_; }
static inline Pp mk(Pq a) { Pp r; r.v = (u32)a.b | ((u64)(u32)a.a << 32); return r; }
static Ob* __attribute__((noinline)) stub_00a59cc8(Ow*) { Ob* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(u32* o, int z, void* p, void* u, int a, Ow* w) { if (z || !a || !p || !o || !w) return -21; Ob* b = stub_00a59cc8(w); if (!b) return -11; u32 h = g_01354784_.m_16(g_01534a64_.m_12, mk(b->m_104)) + 3168; int k = w->m_36; Sl* s = (Sl*)h; s->m_0 = a; s->m_4 = k; s->m_8 = p; s->m_16 = u; s->m_12 = g_01354468_.m_40(p); *o = h; return 0; }
// as ._Z1fPjiPvS0_iP2Ow 00a5d3e8
