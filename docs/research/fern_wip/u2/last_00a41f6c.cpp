#include "wkc2.h"
struct C16 { u32 m_0, m_4, m_8, m_12; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; C16* m_12; u32* m_16; u32 m_20, m_24; u32* m_28; }; extern Bk g_015346b8_;
u32 f(u32 i, u32 j, C16** o) { if (__builtin_expect(!o, 0)) return 2; *o = 0; if (g_015346b8_.m_8 != 1 || !g_015346b8_.m_12 || !g_015346b8_.m_16) return 5; if (i >= g_015346b8_.m_20) return 2; if (j >= g_015346b8_.m_24) return 2; C16* c = &g_015346b8_.m_12[i * g_015346b8_.m_24 + j]; *o = c; if (c->m_0 || c->m_8) return 0; return 2; }
// as ._Z1fjjPP3C16 00a41f6c
