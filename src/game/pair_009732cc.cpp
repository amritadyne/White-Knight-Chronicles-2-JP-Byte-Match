#include "wkc2.h"
struct E { char p[112]; int k; char q[56]; u32 f; char r[160]; }; struct Ls { char p[72]; E* e; u32 z[2]; int n; }; struct S { char p[1120]; Ls l; }; struct K { char p[100]; int k; }; extern "C" { void fn_00963c08(E*); void fn_00963344(E*, int); }
extern "C" {
extern "C" int fn_009732cc(S* s, K* k, bool on) { if (!s) return 0; Ls* l = &s->l; int n = l->n; for (int i = 0; i < n; i++) { E* e = &l->e[i]; if (!e) continue; if (e->k != k->k) continue; e->f = (e->f & 0xbffffffdu) | 0x80000000u; if (on) { fn_00963c08(e); fn_00963344(e, 0); } } return 1; }
}
