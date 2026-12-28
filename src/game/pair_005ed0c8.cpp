#include "wkc2.h"
struct D { u32 a; char p[48]; u32 b; }; struct S { char p[5204]; D* d; }; struct O { char p[1960]; u32 a, b; char q[20]; D* d; char r[32]; char t[152]; u8 f; }; struct H { char p[4728]; O o; }; struct G { u32 z; H* h; }; extern "C" { extern G* g_005ed0c8_0; void fn_001d3334(O*, D*); void fn_00bc2f30(void*, int, u32); }
extern "C" {
extern "C" int fn_005ed0c8(S* s) { D* d = s->d; if (!d || !d->a) return 0; O* o = &g_005ed0c8_0->h->o; fn_001d3334(o, d); o->d = s->d; o->a = s->d->a; o->b = ((D*)s->d->a)->b; fn_00bc2f30(o->t, 0, 152); o->f = 0; return 1; }
}
