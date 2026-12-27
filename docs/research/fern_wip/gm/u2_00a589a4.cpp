#include "wkc2.h"
struct Pv { void* p; int n; };
struct Gi { void* m_0; void* m_4; }; extern "C" { extern Gi g_015349c8_; }
extern "C" { extern void* g_01365ccc_[]; }
int f(Pv* o) { if (!g_015349c8_.m_4) return -1; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; o->p = g_015349c8_.m_4; o->n = 0; return 0; }
// as ._Z1fP2Pv 00a589a4
