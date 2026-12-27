#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00049014(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
#define RT E*
struct E { void* p; int z; u16 n; u16 y; };
struct T { E* e; };
struct L { u16 h; u16 y; int w[2]; T* t; RT first() { if (!h) return 0; return (RT)&t->e[h - 1]; } RT next(E* p) { if (!p->n) return 0; return (RT)&t->e[p->n - 1]; } };
struct S { char p[36]; L l; };
extern "C" void fn_0004aee8(S* s, int k) { L* l = &s->l; for (E* e = (E*)l->first(); e; e = (E*)l->next(e)) { if (e->p) stub_00049014(e->p, k); } }
