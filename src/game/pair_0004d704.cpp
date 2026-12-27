#include "wkc2.h"
#include "wkc2.h"
struct O { char z[44]; u32 k : 12; u32 z1 : 20; }; struct N { O* o; int z; u16 next; u16 z1; }; struct T { N* base; }; struct L { u16 i; char z[10]; T* t; N* get(u16 i) { if (!i) return 0; return &t->base[i - 1]; } }; struct S { char z[16]; L l; };
extern "C" { static S* __attribute__((noinline)) stub_0004ccf0(void* p0, int p1, int p2) { S* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_0004b5cc(S* p0, O* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0004d704(void* m, int a, int b, u32 k) { S* s = stub_0004ccf0(m, a, b); if (!s) return; L* l = &s->l; again: for (N* n = l->get(l->i); n; n = l->get(n->next)) if (n->o->k != k) { stub_0004b5cc(s, n->o); goto again; } }
