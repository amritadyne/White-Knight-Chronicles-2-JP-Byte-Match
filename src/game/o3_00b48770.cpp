extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b7c474(void*, void*, void*); void fn_00bcdfa0(void*, u32, u32); }
struct Cx_00b48770 { u32 *b, *e, *c; int (*cb)(Cx_00b48770*, u32); };
static inline void w(Cx_00b48770* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }
struct R_00b48770 { int x[2]; u32 f8; int y; u32 f16; int z; u32 f24; int w; unsigned long long f32; }; struct K_00b48770 { int x[3]; u32 f12; }; struct A_00b48770 { int x[5]; Cx_00b48770* c; }; struct M_00b48770 { char x[92]; A_00b48770* a; char y[16]; unsigned long long f112; K_00b48770* k; };
struct V_00b48770 { int x[4]; R_00b48770* r; }; struct U_00b48770 { int x; M_00b48770* m; }; struct T_00b48770 { int x[2]; V_00b48770* v; };
void f_00b48770(T_00b48770* t, U_00b48770* u) { M_00b48770* m = u->m; R_00b48770* r = t->v->r; bool ch = false; if (m->k->f12 != r->f24) { fn_00b7c474(m, m->a, r); r->f24 = m->k->f12; ch = true; } if (m->f112 != r->f32) { fn_00bcdfa0(m->a->c, r->f8, r->f16); m->f112 = r->f32; } else if (ch) { w(m->a->c, 0x408e4, r->f16 | 1); } }
// as ._Z10f_00b48770P10T_00b48770P10U_00b48770 00b48770
