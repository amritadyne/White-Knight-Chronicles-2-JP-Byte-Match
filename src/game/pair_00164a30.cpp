#include "wkc2.h"
struct P { char p[32]; u16 z : 13; u16 on : 1; u16 y : 2; char q[7]; u8 n; char r[6]; }; struct S { char p[244]; P t[8]; }; extern "C" static void __attribute__((noinline)) stub_001649cc(P* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_00164a30(S* s, P* p) { if (!p || !p->on) return; P* q = &s->t[p->n]; if (q->n && --q->n == 0) stub_001649cc(q, 2, 0); stub_001649cc(p, 4, 0); p->n = 0; }
}
