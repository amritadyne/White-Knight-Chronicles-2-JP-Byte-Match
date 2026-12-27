#include "wkc2.h"
struct P { char q[120]; u32 m; void set(int k, u8 f) { if (f) m |= k; else m &= ~k; } };
#define RT E*
struct E { P* p; int z; u16 n; u16 y; };
struct T { E* e; };
struct L { u16 h; u16 y; int w[2]; T* t; RT first() { if (!h) return 0; return (RT)&t->e[h - 1]; } RT next(E* p) { if (!p->n) return 0; return (RT)&t->e[p->n - 1]; } };
struct S { char p[12]; L l; };extern "C" { static S* __attribute__((noinline)) stub_0004c184(void* p0, int p1) { S* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_0004c7f0(void* s, int a, u32 m, u8 f) { S* q = stub_0004c184(s, a); if (q) { L* l = &q->l; for (E* e = (E*)l->first(); e; e = (E*)l->next(e)) { P* p = e->p; p->set(m, f); } } }
