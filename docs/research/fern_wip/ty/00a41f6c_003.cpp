// flags: -O2
#include "wkc2.h"
struct En { u32 a, b, c, d; }; struct Gs { u32 z[2]; u8 m_8; En* m_12; u32 m_16, m_20, m_24; }; extern Gs g_015346b8_;
#define G g_015346b8_
static inline bool em(En* e) { return e->a == 0 && e->c == 0; } static inline int em2(En* e) { if (e->a == 0 && e->c == 0) return 1; return 0; } static inline bool fu(En* e) { return e->a != 0 || e->c != 0; } static inline int fu2(En* e) { if (e->a) return 1; if (e->c) return 1; return 0; }
extern "C" u32 fn_00a41f6c(u32 a, u32 b, En** p) { if (__builtin_expect(!p, 0)) return 2; *p = 0; if (G.m_8 != 1) return 5; if (__builtin_expect(!G.m_12, 0)) return 5; if (__builtin_expect(!G.m_16, 0)) return 5; if (G.m_20 <= a) return 2; if (G.m_24 <= b) return 2; { En* e = &G.m_12[b + a * G.m_24]; *p = e; int r = 2; if (e->a != 0 || e->c != 0) r = 0; return r; } bad: return 2; }
