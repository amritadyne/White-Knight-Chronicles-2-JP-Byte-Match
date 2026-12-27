#include "wkc2.h"
struct Ls_00a97090 { Ls_00a97090 *n, *p; }; struct Hd_00a97090 { Ls_00a97090 l; int m_8; int m_12; };
struct Sg_00a97090 { int m_0; char* m_4; int m_8; Hd_00a97090 m_12; Hd_00a97090 m_28; int z[8]; }; extern "C" {  void* fn_00bc80a0(void*, int, u32); int fn_00aa5bb0(void*, const char*, int*, int); int fn_00aa6780(int, int); void fn_00aa4abc(Hd_00a97090*, char*, int, int); }
static inline void in(Hd_00a97090* h) { h->l.n = &h->l; h->l.p = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void i2(Hd_00a97090* h) { h->l.p = &h->l; h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
Sg_00a97090 g_01538a80_;
int f_00a97090(u32 cfg) { fn_00bc80a0(&g_01538a80_, 0, 76); fn_00aa5bb0((void*)cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (char*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; g_01538a80_.m_28.l.p = g_01538a80_.m_28.l.n = &g_01538a80_.m_28.l; g_01538a80_.m_28.m_8 = -1; g_01538a80_.m_28.m_12 = 0; g_01538a80_.m_12.l.p = g_01538a80_.m_12.l.n = &g_01538a80_.m_12.l; g_01538a80_.m_12.m_8 = -1; g_01538a80_.m_12.m_12 = 0; fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1; }
// as ._Z10f_00a97090j 00a97090
