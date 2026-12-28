#include "wkc2.h"
struct C16 { u32 m_0; int y; int m_8; int z; }; struct Gt { int z[2]; u8 m_8; C16* m_12; void* m_16; u32 m_20, m_24; u32* m_28; }; extern Gt g_015346b8_;
u32 f(u32 i, u32* o, u32 n) { if (g_015346b8_.m_8 != 1 || !g_015346b8_.m_12 || !g_015346b8_.m_16 || !g_015346b8_.m_28) return 5; if (i >= g_015346b8_.m_20 || !o || g_015346b8_.m_24 > n) return 2; u32* s = &g_015346b8_.m_28[g_015346b8_.m_24 * i]; for (u32 k = 0; k != g_015346b8_.m_24; k++) *o++ = *s++; return 0; }
// as ._Z1fjPjj 00a42010
