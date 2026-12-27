#include "wkc2.h"
struct Bf_00a4db34 { struct E_00a4db34 { u32 a, b; } m_0[8]; u32 m_64; int m_68; }; struct Lk_00a4db34 { int z; int m_4, m_8; void* m_12; void* m_16; }; struct Dv_00a4db34 { int m_0; int z[2]; Lk_00a4db34* m_12; };
extern "C" s64  fn_00a3d7b4(void*, u64, void*, Bf_00a4db34*, u32*);
extern "C" s64  fn_00a3d91c(void*, Bf_00a4db34*, u32*);
static inline void sh(Bf_00a4db34* b, Bf_00a4db34::E_00a4db34* e, u32 d) { e->b -= d; b->m_64 -= d; }
static inline Bf_00a4db34::E_00a4db34* last(Bf_00a4db34* b) { return b->m_0 + b->m_68 - 1; }
static inline void cut(Bf_00a4db34* b, u32 d) { last(b)->b -= d; b->m_64 -= d; }
static inline void pop(Bf_00a4db34* b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }
u32 f_00a4db34(Dv_00a4db34* c, Bf_00a4db34* b, u32* o) { if (!b->m_68 || !b->m_64) return 0; int k = c->m_0; *o = 0; u32 n = b->m_64; u32 r; if (k == 0) { while (b->m_64 > 4096) { Bf_00a4db34::E_00a4db34* e = b->m_0 + b->m_68; e--; u32 d = b->m_64 - 4096; if (e->b < d) { pop(b); continue; } e->b -= d; b->m_64 -= d; break; } r = fn_00a3d91c(c->m_12->m_16, b, o); } else if (k == 1) { u32 l = b->m_64; if (l > 1603) l = 1603; while (b->m_64 > l) { pop(b); if (!b->m_68) return 0; } Lk_00a4db34* k = c->m_12; r = fn_00a3d7b4(k->m_16, (u32)k->m_8 | ((u64)k->m_4 << 32), k->m_12, b, o); } else r = 4; return r; }
// as ._Z10f_00a4db34P11Dv_00a4db34P11Bf_00a4db34Pj 00a4db34
