#include "wkc2.h"
typedef vector float vf; struct E { u8 a; char p[15]; vf v; float f; u8 b, c; }; struct S { char p[8]; char t[272]; u16 k; char q[62]; u8 x, y; char r[6]; E e; char u; }; extern "C" void fn_000c09dc(void*, int, int, int, int, int); extern "C" static void __attribute__((noinline)) stub_0021885c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
inline int st_(S* s) { return *(int*)((char*)s + 122508); } 
extern "C" {
extern "C" void fn_00218964(S* s, const E* e_) { E* e = (E*)e_; s->y = 1; if (e) { E* d = &s->e; d->a = e->a; d->v = e->v; d->f = e->f; d->b = e->b; d->c = e->c; } else s->e.a = 0; if (s->k) { int st = st_(s); s->x = 0; if (st != 2) s->y = 0; } else { stub_0021885c(s); if (!s->x) { s->y = 0; if (s->e.c) fn_000c09dc(s->t, 2, 322, 0, 0, 5); } } }
}
