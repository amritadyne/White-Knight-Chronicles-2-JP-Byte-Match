#include "wkc2.h"
typedef unsigned long size_t;
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; }; struct Rs { char z[424]; }; struct Gr { int m_0; Rs* m_4; int m_8; Nd m_12; Nd m_28; int y[8]; }; Gr g_01538a80_; extern "C" { void* memset(void*, int, size_t); void* fn_00aa6780(int, int); int fn_00aa5bb0(const char*, const char*, int*, int); void fn_00aa4abc(Nd*, void*, int, int); }
static inline void ini(Nd* s) { s->m_4 = s; s->m_0 = s; s->m_8 = -1; s->m_12 = 0; }
int f(const char* c) { memset(&g_01538a80_, 0, 76); fn_00aa5bb0(c, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (Rs*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; ini(&g_01538a80_.m_28); ini(&g_01538a80_.m_12); fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1; }
// as ._Z1fPKc 00a97090
