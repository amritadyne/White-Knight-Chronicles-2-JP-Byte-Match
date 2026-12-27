#include "wkc2.h"
struct Gi { void* m_0; int m_4; }; struct Vq { int (*m_0)(int*, int, u16); }; extern "C" { extern Gi g_015349c8_; }
extern "C" { extern void* g_01365ccc_[]; extern Vq g_013547b8_; }
int f(u16 n) { int r = -1; if (g_015349c8_.m_4 == 0) { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; r = g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); } return r; }
// as ._Z1ft 00a588bc
