#include "wkc2.h"
#include "wkc2.h"
struct T { char z[20]; u16 k; char z1[98]; u32 f; }; struct E { T* p; u32 key; u16 n, at; }; struct TT { E* e; }; struct L { u16 h; u16 y; int w[2]; TT* t; E* first() { if (!h) return 0; return &t->e[h - 1]; } E* next(E* p) { if (!p->n) return 0; return &t->e[p->n - 1]; } }; struct S { char z[40]; L l; char z1[16]; bool d; }; struct A;
extern "C" { static void __attribute__((noinline)) stub_0005dd60(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_00052054(A* p0, T* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_0005df80(A* a, S* s, u32 c) { L* l; if (s->d) { stub_0005dd60(s); s->d = 0; } l = &s->l; for (E* e = l->first(); e; e = l->next(e)) { T* t = e->p; if (t && t->k && (1 & t->f)) stub_00052054(a, t, c); }}
