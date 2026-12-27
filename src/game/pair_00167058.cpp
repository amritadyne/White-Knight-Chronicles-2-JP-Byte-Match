#include "wkc2.h"

#define RT E*
struct E { char p[6]; u8 a, b; char q[16]; u16 n; u16 y; };
struct T { E* e; };
struct L { u16 h; u16 y; int w[2]; T* t; RT first() { if (!h) return 0; return (RT)&t->e[h - 1]; } RT next(E* p) { if (!p->n) return 0; return (RT)&t->e[p->n - 1]; } };
struct Q { char p[20]; Q* n; char q[12]; u16 k; }; struct S { char p[4160]; L l; char q2[84]; Q* q; char r[42]; u16 k; };
extern "C" u32 fn_00167058(S* s) { u32 c = 0; for (E* e = (E*)s->l.first(); e; e = (E*)s->l.next(e)) { c += e->a; e->a = 0; e->b = 0; } for (Q* q = s->q; q; q = q->n) q->k = 0; s->k = 0; return c; }
