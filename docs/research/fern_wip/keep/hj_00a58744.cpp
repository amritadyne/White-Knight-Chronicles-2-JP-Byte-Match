#include "wkc2.h"
struct Pp { char c[8]; int g(int i) const { return ((int*)this)[i]; } }; struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; struct Vu { int z[5]; Pp (*m_20)(void*); Pp (*m_24)(void*, Pp); int (*m_28)(void*, Pp); Un* (*m_32)(void*, Pp); }; extern "C" { extern const Vu g_013547b8_; extern void* g_015349c8_[]; }
u32 f(Pp p) { u32 n = 0; for (Pp i = g_013547b8_.m_20(g_015349c8_[1]); !g_013547b8_.m_28(g_015349c8_[1], i); i = g_013547b8_.m_24(g_015349c8_[1], i)) { Un* u = g_013547b8_.m_32(g_015349c8_[1], i); if (u && u->m_4 == ((int*)&p)[0]) n += u->m_8 != ((int*)&p)[1]; } return n; }
// as ._Z1f2Pp 00a58744
