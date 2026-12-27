#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
struct T { int z; s16* a; int z1[2]; int n; }; struct H { int z[2]; P* p; char z1[20]; int* k; char z2[8]; T* t; }; struct S { char z[92]; H* h; };
extern "C" { static void __attribute__((noinline)) stub_000accb0(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_000acfdc(S* s) { for (int i = 0; i < s->h->t->n; i++) { P v = 0; int k = s->h->k[i]; if (k >= 0) v = s->h->p[k]; stub_000accb0(v, i, s->h->t->a[i]); } }
