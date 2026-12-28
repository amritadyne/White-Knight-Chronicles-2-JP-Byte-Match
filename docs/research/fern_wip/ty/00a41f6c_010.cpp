// flags: -O2
#include "wkc2.h"
struct En { u32 a, b, c, d; }; struct Gs { u32 z[2]; u8 m_8; En* m_12; u32 m_16, m_20, m_24; }; extern Gs g_015346b8_;
#define G g_015346b8_
extern "C" u32 fn_00a41f6c(u32 a, u32 b, En** p) { if (!p) return 2; *p = 0; if (G.m_8 != 1) return 5; if (!G.m_12) return 5; if (!G.m_16) return 5; if (G.m_20 <= a) return 2; if (G.m_24 <= b) return 2; En* e = &G.m_12[b + a * G.m_24]; *p = e; if (e->a != 0) return 0; if (e->c != 0) return 0; return 2; }
