#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_01431570_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; }; struct Sl { Ls l; int m_8, m_12; int m_16; Hd m_20; int m_36, m_40, m_44; }; struct Sm { int m_0; Ls m_4; int z[3]; Sl* m_24; }; extern "C" {  }
static inline void rm(Ls* a) { Ls* n = a->n; if (n == a) return; n->p = a->p; a->p->n = n; a->p = a; a->n = a; }
static inline void ad(Ls* a, Ls* h) { a->p = h; Ls* n = h->n; a->n = n; n->p = a; a->p->n = a; }
static inline void in(Hd* h) { h->l.p = h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void i2(Hd* h) { h->l.n = &h->l; h->l.p = &h->l; h->m_12 = 0; h->m_8 = -1; }
Sm g_01538acc_;
int f(int k) { Sl* s = g_01538acc_.m_24; if (s->m_8 < 0) { if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 268, "empty sequence slot\n"); return -1; } i2(&s->m_20); s->m_36 = 0; Sm* g = &g_01538acc_; s->m_44 = 0; rm(&s->l); ad(&s->l, &g->m_4); return s->m_8; s->m_12 = 1; s->m_16 = k; s->m_40 = 0; }
// as ._Z1fi 00a9b758
