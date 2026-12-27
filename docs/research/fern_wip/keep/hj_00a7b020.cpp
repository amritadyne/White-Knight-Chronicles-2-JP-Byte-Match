#include "wkc2.h"
struct Ls { Ls* a; Ls* b; int c; int d; }; struct Gi { u32 m_0; Ls l4; Ls l20; u32 m_36; int m_40; }; Gi g_01534a84_;
extern "C" { void fn_00aa5bb0(int, const char*, int*, int); void* fn_00aa6780(int, int); void fn_00aa4abc(Ls*, void*, int, int); }
int f() { int z; Gi* g = &g_01534a84_; g_01534a84_.m_0 = 0; g_01534a84_.l4.a = 0; g_01534a84_.l4.b = 0; g_01534a84_.l4.c = 0; g_01534a84_.l4.d = 0; g_01534a84_.l20.a = 0; g_01534a84_.l20.b = 0; g_01534a84_.l20.c = 0; g_01534a84_.l20.d = 0; g_01534a84_.m_36 = 0; g_01534a84_.m_40 = 0; fn_00aa5bb0(z, "sgx-bmg-nslot", &g->m_40, 32); void* m = fn_00aa6780(g->m_40 * 88, 1); g->m_36 = (u32)m; if (m == 0) return 0; Ls* l = &g->l4; l->a = l->b = l; l->c = -1; l->d = 0; Ls* k = &g->l20; k->a = k->b = k; k->c = -1; k->d = 0; fn_00aa4abc(k, m, g->m_40 * 1, 88); g->m_0 = 1;  return 1; }
// as ._Z1fv 00a7b020
