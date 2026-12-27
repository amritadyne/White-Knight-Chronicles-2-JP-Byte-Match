#include "wkc2.h"
struct Ln_00a96658 { Ln_00a96658* n; Ln_00a96658* p; };
static inline void rm(Ln_00a96658* e) { Ln_00a96658* n = e->n; if (e != n) { n->p = e->p; e->p->n = n; e->p = e; e->n = e; } }
static inline void ad(Ln_00a96658* h, Ln_00a96658* e) { Ln_00a96658* n = h->n; e->p = h; e->n = n; n->p = e; e->p->n = e; }
struct Sn_00a96658 : Ln_00a96658 { int m_8; int m_12; u8 m_16; char z[95]; void* m_112; int m_116; void* m_120; }; struct Gc_00a96658 { char z[28]; Ln_00a96658 m_28; char z1[28]; int m_64, m_68, m_72; }; Gc_00a96658 g_01538a80_ = {{1}};
extern "C" { static Sn_00a96658* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Sn_00a96658* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa3420(int, int); void fn_00a92520(); void fn_00a91634();  void fn_00aa0490(int); void fn_00a9f28c(int); }
extern "C" { static int __attribute__((noinline)) stub_00a96098(int, char) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a964e4() { __asm__ volatile ("" : : : "memory"); } }
void f_00a96658(int h) { Sn_00a96658* s = stub_00a93b0c(h, "Close"); if (s) { s->m_16 = 1; fn_00aa3420(h, 0); stub_00a96098(h, 1); fn_00a92520(); s->m_12 = 0; rm(s); void* a = s->m_112; ad(&g_01538a80_.m_28, s); if (s->m_120) g_01538a80_.m_64--; if (s->m_112) { g_01538a80_.m_72--; stub_00a964e4(); }if (g_01538a80_.m_64 <= 0 && g_01538a80_.m_68 <= 0) fn_00aa0490(0); fn_00a91634(); if (a) fn_00a9f28c(1); } }
// as ._Z10f_00a96658i 00a96658
