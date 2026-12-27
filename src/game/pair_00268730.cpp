#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00266c88(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } 
#define RT E*
struct E { char p[148]; u16 n; char q[10]; };
struct T { E* e; };
struct L { u16 h; u16 y; int w[2]; T* t; RT first() { if (!h) return 0; return (RT)&t->e[h - 1]; } RT next(E* p) { if (!p->n) return 0; return (RT)&t->e[p->n - 1]; } };

extern "C" void fn_00268730(L* l) { for (E* e = (E*)l->first(); e; e = (E*)l->next(e)) { stub_00266c88(e, 16, 1); } }
