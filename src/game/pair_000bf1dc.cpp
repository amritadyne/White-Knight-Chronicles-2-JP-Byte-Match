#include "wkc2.h"
#include "wkc2.h"
struct N { N* next; struct K { u8 k; } k; }; struct T { char z[44]; N* l; char z1[8]; int n; }; struct X { int z; T t; }; struct S;
extern "C" { static X* __attribute__((noinline)) stub_000be218(S* p0, int p1) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_000be894(S* p0, X* p1, N::K* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" int fn_000bf1dc(S* s, int a, u8 k) { X* x = stub_000be218(s, a); if (!x) return 0; T* t = &x->t; if (!t->n) return 0; N* n = t->l; while (n) { N* m = n->next; if (n->k.k < k) stub_000be894(s, stub_000be218(s, a), &n->k); n = m; } return 1; }
