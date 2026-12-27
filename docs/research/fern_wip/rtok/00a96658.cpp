#include "wkc2.h"
struct Ln { Ln* n; Ln* p; };
static inline void rm(Ln* e) { Ln* n = e->n; if (e != n) { n->p = e->p; e->p->n = n; e->p = e; e->n = e; } }
static inline void ad(Ln* h, Ln* e) { Ln* n = h->n; e->p = h; e->n = n; n->p = e; e->p->n = e; }
struct Sn : Ln { int m_8; int m_12; u8 m_16; char z[95]; void* m_112; int m_116; void* m_120; }; struct Gc { char z[28]; Ln m_28; char z1[28]; int m_64, m_68, m_72; }; Gc g_01538a80_;
extern "C" { Sn* fn_00a93b0c(int, const char*); void fn_00aa3420(int, int); void fn_00a92520(); void fn_00a91634(); void fn_00a964e4(); void fn_00aa0490(int); void fn_00a9f28c(int); }
static int __attribute__((noinline)) stub_00a96098(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a964e4() { __asm__ volatile ("" : : : "memory"); }
void f(int h) { Sn* s = fn_00a93b0c(h, "Close"); if (s) { s->m_16 = 1; fn_00aa3420(h, 0); stub_00a96098(h, 1); fn_00a92520(); s->m_12 = 0; rm(s); void* a = s->m_112; ad(&g_01538a80_.m_28, s); if (s->m_120) g_01538a80_.m_64--; if (s->m_112) { g_01538a80_.m_72--; stub_00a964e4(); }if (g_01538a80_.m_64 <= 0 && g_01538a80_.m_68 <= 0) fn_00aa0490(0); fn_00a91634(); if (a) fn_00a9f28c(1); } }
// as ._Z1fi 00a96658
