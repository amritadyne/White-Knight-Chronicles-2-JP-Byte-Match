#include "wkc2.h"
struct Gi_00a588bc { void* m_0; void* m_4; }; struct Vq_00a588bc { int (*m_0)(void*, int, u16); }; extern "C" { extern Gi_00a588bc g_015349c8_; }
extern "C" { extern void* g_01365ccc_[]; extern Vq_00a588bc g_013547b8_; }
int f_00a588bc(u16 n) { if (g_015349c8_.m_4) return -1; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); }
// as ._Z10f_00a588bct 00a588bc
