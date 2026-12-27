#include "wkc2.h"
struct Q; struct P { char q[56]; Q* o; char q1[60]; u32 m; void set(int k, u8 f) { if (f) m |= k; else m &= ~k; } };
struct E { P* p; int z; u16 n; u16 y; };
struct T { E* e; };
struct L { u16 h; u16 y; int w[2]; T* t; E* first() { if (!h) return 0; return &t->e[h - 1]; } E* next(E* p) { if (!p->n) return 0; return &t->e[p->n - 1]; } };
struct S { char p[12]; L l; };
extern "C" { static S* __attribute__((noinline)) stub_0004c184(void* a0, void* a1) { S* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static Q* __attribute__((noinline)) stub_0004bc20(S* a0, void* a1) { Q* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" void fn_0004c6dc(void* s, void* a, void* b, u32 m, u8 f) { S* q = stub_0004c184(s, a); if (!q) return; Q* o = stub_0004bc20(q, b); if (!o) return; L* l = &q->l; for (E* e = (E*)l->first(); e; e = (E*)l->next(e)) { P* p = e->p; if (p->o == o) p->set(m, f); } }
