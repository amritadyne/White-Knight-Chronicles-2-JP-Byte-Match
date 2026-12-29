#include "wkc2.h"
struct Nd { u16 k0, id; Nd* nx, *pv; }; struct Li { char p[9268]; Nd* first; u32 z; Nd end; }; struct P { char p[8]; u16 h8, h10; char q[300]; P* k312; }; struct S { char p[11640]; u16 h11640, h11642; char q[40]; P* k11684; char r[211240]; Li l; }; extern "C" void fn_00c17378(Li*, Nd*);
extern "C" static void __attribute__((noinline)) stub_002bdf74(S* p0, u16 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_002be004(S* s, u32 id) { for (Nd* n = s->l.first; n != &s->l.end; ) { Nd* x = n->nx; if (n->id == (u16)id) { x->pv = n->pv; n->pv->nx = x; fn_00c17378(&s->l, n); } n = x; } for (P* p = s->k11684; p; p = p->k312) if (p->h10 == (u16)id) stub_002bdf74(s, p->h8); if (s->h11640 != 0xffff && s->h11642 == (u16)id) stub_002bdf74(s, s->h11640); }
