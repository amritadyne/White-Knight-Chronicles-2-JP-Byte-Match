#include "wkc2.h"
struct P { char q[44]; u32 k : 12, f : 1, b : 19; };extern "C" { static void* __attribute__((noinline)) stub_0004ccf0(void* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } 
#define RT E*
struct E { P* p; int z; u16 n; u16 y; };
struct T { E* e; };
struct L { u16 h; u16 y; int w[2]; T* t; RT first() { if (!h) return 0; return (RT)&t->e[h - 1]; } RT next(E* p) { if (!p->n) return 0; return (RT)&t->e[p->n - 1]; } };
struct S { char p[16]; L l; };
extern "C" void fn_0004cf10(void* s, int a, int b, u32 k, u8 f) { L* l = (L*)((u32)stub_0004ccf0(s, a, b)); if (l) { l = &((S*)l)->l; for (E* e = (E*)l->first(); e; e = (E*)l->next(e)) { if (e->p->k == k) e->p->f = f; else e->p->f = f ^ 1; } } }
