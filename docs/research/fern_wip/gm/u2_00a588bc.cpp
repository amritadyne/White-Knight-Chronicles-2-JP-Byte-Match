#include "wkc2.h"
struct Gi { void* m_0; void* m_4; }; struct Vq { int (*m_0)(void*, int, u16); }; extern "C" { extern Gi g_015349c8_; }
extern "C" { extern void* g_01365ccc_[]; extern Vq g_013547b8_; }
int f(u16 n) { if (g_015349c8_.m_4) return -1; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); }
// as ._Z1ft 00a588bc
