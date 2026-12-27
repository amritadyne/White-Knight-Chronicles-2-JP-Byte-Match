#include "wkc2.h"
struct Bf { struct E { u32 a, b; } m_0[8]; u32 m_64; int m_68; }; struct Lk { int z; int m_4, m_8; void* m_12; void* m_16; }; struct Dv { int m_0; int z[2]; Lk* m_12; };
static s64 __attribute__((noinline)) stub_00a3d7b4(void*, u64, void*, Bf*, u32*) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static s64 __attribute__((noinline)) stub_00a3d91c(void*, Bf*, u32*) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline void sh(Bf* b, Bf::E* e, u32 d) { e->b -= d; b->m_64 -= d; }
static inline Bf::E* last(Bf* b) { return b->m_0 + b->m_68 - 1; }
static inline void cut(Bf* b, u32 d) { last(b)->b -= d; b->m_64 -= d; }
static inline void pop(Bf* b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }
u32 f(Dv* c, Bf* b, u32* o) { if (!b->m_68 || !b->m_64) return 0; int k = c->m_0; *o = 0; u32 n = b->m_64; u32 r; if (k == 0) { while (b->m_64 > 4096) { Bf::E* e = b->m_0 + b->m_68; e--; u32 d = b->m_64 - 4096; if (e->b < d) { pop(b); continue; } e->b -= d; b->m_64 -= d; break; } r = stub_00a3d91c(c->m_12->m_16, b, o); } else if (k == 1) { u32 l = b->m_64; if (l > 1603) l = 1603; while (b->m_64 > l) { pop(b); if (!b->m_68) return 0; } Lk* k = c->m_12; r = stub_00a3d7b4(k->m_16, (u32)k->m_8 | ((u64)k->m_4 << 32), k->m_12, b, o); } else r = 4; return r; }
// as ._Z1fP2DvP2BfPj 00a4db34
