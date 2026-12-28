#include "wkc2.h"
struct E { char p[84]; int a; char q[20]; int k; char r[60]; u32 f; char t[160]; }; struct L0 { char p[72]; E* e; u32 y[2]; int n; }; struct S { char p[1120]; L0 l; }; extern "C" { void fn_00963c08(E*); void fn_00963344(E*, int); }
extern "C" {
extern "C" int fn_00972b4c(S* s, int k, u8 on) { L0* l = &s->l; int n = l->n; E* e = l->e; for (int i = 0; n != i; i++, e++) { if (e->a < 0 && e->k == k) { e->f = (e->f & 0xbffffffd) | 0x80000000; if (on) { fn_00963c08(e); fn_00963344(e, 1); } } } return 1; }
}
