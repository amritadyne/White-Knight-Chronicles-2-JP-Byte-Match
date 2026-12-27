#include "wkc2.h"
struct Bt;
struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };
extern "C" { void* fn_00bc80a0(void*, int, u32); int fn_00aa5bb0(void*, const char*, int*, int); char* fn_00aa6780(int, int); void fn_00aa4abc(Hd*, char*, int, int); void fn_00aa47f0(void*); void fn_00a80500(); }
static inline void in0(Hd* h) { h->l.p = h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void in1(Hd* h) { h->l.n = h->l.p = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void in2(Hd* h) { h->m_8 = -1; h->m_12 = 0; h->l.p = h->l.n = &h->l; }
static inline void in3(Hd* h) { h->m_12 = 0; h->m_8 = -1; h->l.p = h->l.n = &h->l; }
static inline void in4(Hd* h) { h->l.p = &h->l; h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void in5(Hd* h) { Ls* l = &h->l; l->n = l; l->p = l; h->m_8 = -1; h->m_12 = 0; }
struct Bt { Ls l; int a, b; }; struct Gq { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};
int f(int c) { fn_00bc80a0(&g_01538acc_, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &g_01538acc_.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &g_01538acc_.m_64, 128); { char* p = (char*)fn_00aa6780(g_01538acc_.m_40 * 48, 1); g_01538acc_.m_36 = (char*)p; if (p) { in0(&g_01538acc_.m_4); in0(&g_01538acc_.m_20); fn_00aa4abc(&g_01538acc_.m_20, (char*)g_01538acc_.m_36, g_01538acc_.m_40, 48); { char* p = (char*)fn_00aa6780(g_01538acc_.m_64 * 140, 1); g_01538acc_.m_60 = (char*)p; if (p) { in0(&g_01538acc_.m_44); fn_00aa4abc(&g_01538acc_.m_44, (char*)g_01538acc_.m_60, g_01538acc_.m_64, 140); g_01538acc_.m_0 = 1; return 1; } } } } if (g_01538acc_.m_60) fn_00aa47f0((void*)g_01538acc_.m_60); if (g_01538acc_.m_36) fn_00aa47f0((void*)g_01538acc_.m_36); return 0; }
// as ._Z1fi 00a9b854
