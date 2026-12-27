#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Bt;
struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };
extern "C" { void* fn_00bc80a0(void*, int, u32); int fn_00aa5bb0(void*, const char*, int*, int); char* fn_00aa6780(int, int); void fn_00aa4abc(Hd*, char*, int, int); void fn_00aa47f0(void*); void fn_00a80500(); }
static inline void in0(Hd* h) { h->l.p = h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void in1(Hd* h) { h->l.n = h->l.p = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void in2(Hd* h) { h->m_8 = -1; h->m_12 = 0; h->l.p = h->l.n = &h->l; }
static inline void in3(Hd* h) { h->m_12 = 0; h->m_8 = -1; h->l.p = h->l.n = &h->l; }
static inline void in4(Hd* h) { h->l.p = &h->l; h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void in5(Hd* h) { Ls* l = &h->l; l->n = l; l->p = l; h->m_8 = -1; h->m_12 = 0; }
struct Gp { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; Hd m_68; char* m_84; int m_88; s16 m_92[16][3]; int m_188; }; Gp g_01534c14_ = {1};
extern "C" { void fn_00a832f0(s16*); void fn_00aa5b28(const char*, ...); }
int f(int c) { fn_00bc80a0(&g_01534c14_, 0, 192); fn_00aa5bb0((void*)c, "sgx-port-nslot", &g_01534c14_.m_40, 128); fn_00aa5bb0((void*)c, "sgx-port-nunit", &g_01534c14_.m_64, 192); fn_00aa5bb0((void*)c, "sgx-port-nfade", &g_01534c14_.m_88, 128); fn_00aa5bb0((void*)c, "sgx-onwave-exp", &g_01534c14_.m_188, 0); if (g_01534c14_.m_188 && (g_0141b690_[0] & 4)) fn_00aa5b28(" on wave exp\n"); for (s16* q = g_01534c14_.m_92[0]; q != g_01534c14_.m_92[16]; q += 3) fn_00a832f0(q); g_01534c14_.m_36 = fn_00aa6780(g_01534c14_.m_40 * 192, 1); if (!g_01534c14_.m_36) goto e; in0(&g_01534c14_.m_4); in0(&g_01534c14_.m_20); fn_00aa4abc(&g_01534c14_.m_20, g_01534c14_.m_36, g_01534c14_.m_40, 192); g_01534c14_.m_60 = fn_00aa6780(g_01534c14_.m_64 * 408, 1); if (!g_01534c14_.m_60) goto e; in0(&g_01534c14_.m_44); fn_00aa4abc(&g_01534c14_.m_44, g_01534c14_.m_60, g_01534c14_.m_64, 408); g_01534c14_.m_84 = fn_00aa6780(g_01534c14_.m_88 * 40, 1); if (!g_01534c14_.m_84) goto e; in0(&g_01534c14_.m_68); fn_00aa4abc(&g_01534c14_.m_68, g_01534c14_.m_84, g_01534c14_.m_88, 40); g_01534c14_.m_0 = 1; return 1; e: if (g_01534c14_.m_84) fn_00aa47f0(g_01534c14_.m_84); if (g_01534c14_.m_60) fn_00aa47f0(g_01534c14_.m_60); if (g_01534c14_.m_36) fn_00aa47f0(g_01534c14_.m_36); return 0; }
// as ._Z1fi 00a86cc8
