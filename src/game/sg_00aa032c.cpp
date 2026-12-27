#include "wkc2.h"
typedef long long s64; struct Ls_00aa032c { Ls_00aa032c *n, *p; }; struct Cb_00aa032c { char z[4]; void (*m_4)(void*); char z1[16]; void (*m_24)(void*, int); void (*m_28)(void*, int*, int*); };
struct Sn_00aa032c { Ls_00aa032c l; int m_8; u32 m_12; char z0[2]; s16 m_18; int m_20; char z9[10]; s16 m_34; char z1[24]; char m_60[228]; u8 m_288, m_289; char z2[3]; u8 m_293; char z22[2]; Cb_00aa032c* m_296; int m_300; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; };
extern "C" { Sn_00aa032c* fn_00a9c84c(int, const char*); void fn_00a92520(); void fn_00a91634(); u32 fn_00a9844c(int); float fn_00a98418(int); float fn_00a983e4(int); float fn_00a983b0(int); void fn_00a7a920(int); int fn_00a7af6c(u32, int, u32); void fn_00a79f8c(int, int, int); void fn_00a94c20(int); }
struct Sg_00aa032c { int m_0; Ls_00aa032c m_4; int m_12; int m_16; Ls_00aa032c m_20; int m_28, m_32; char* m_36; int m_40; int m_44, m_48; struct { int a, b; } m_52[32]; };
struct Se_00aa032c { int a, b; char z[248]; int c, d; };
static inline void rm(Ls_00aa032c* a) { Ls_00aa032c* n = a->n; if (n == a) return; n->p = a->p; a->p->n = n; a->n = a; a->p = a; }
static inline void ad(Ls_00aa032c* a, Ls_00aa032c* h) { a->p = h; Ls_00aa032c* n = h->n; a->n = n; n->p = a; a->p->n = a; }
Sg_00aa032c g_01538b14_;
void f_00aa032c(Sn_00aa032c* s, int k) { if (s->m_293 & 1) { if (k) { if (s->m_296->m_24) s->m_296->m_24(s, 1); } if (s->m_296->m_4) s->m_296->m_4(s); } if (s->m_18 >= 0) fn_00a94c20(s->m_18); if (s->m_34 >= 0) fn_00a7a920(s->m_34); s->m_12 = 0; fn_00a92520(); rm(&s->l); Sg_00aa032c* g = &g_01538b14_; ad(&s->l, &g->m_20); fn_00a91634(); }
// as ._Z10f_00aa032cP11Sn_00aa032ci 00aa032c
