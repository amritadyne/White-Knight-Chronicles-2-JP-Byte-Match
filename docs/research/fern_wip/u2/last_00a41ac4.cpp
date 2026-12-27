#include "wkc2.h"
struct Ce { u32 a, b, c, d; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; Ce* m_12; u32* volatile m_16; u32 m_20, m_24; };
extern "C" { extern Bk g_015346b8_; }
static inline u32 g(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { if (g_015346b8_.m_8 != 1) return 5; if (!g_015346b8_.m_12) return 5; if (!g_015346b8_.m_16) return 5; if (i > 255 || k >= g_015346b8_.m_20) return 2; u32* q = &g_015346b8_.m_16[k]; if (*q > g_015346b8_.m_24) return 1003; if (i >= *q) *q = i + 1; Ce* e = &g_015346b8_.m_12[i + k * g_015346b8_.m_24]; if (e->a) return 1002; e->a = a; e->b = b; e->c = c; e->d = d; if (g_015346b8_.m_0) g_015346b8_.m_0(i, k); return 0; }
u32 f(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { return g(i, k, a, b, c, d); }
// as ._Z1fjjjjjj 00a41ac4
