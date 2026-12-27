#include "wkc2.h"
#include "wkc2.h"
struct E { u8 z[3]; u8 a; u8 z1[3]; u8 b; }; struct VV { E e[8]; int n; E& back() { return e[n - 1]; } }; struct U { U() {} char z[20]; u8 k; }; struct D { void* h; int z; void** t; int z1; U* u; int z2[2]; void* r; char z3[988]; VV v; char z4[4372]; u8 k; }; extern "C" { void fn_0057f28c(void*, void*, U*, E*, u8); void* fn_00575854(void*, E*); }
extern "C" void fn_00589bec(void*, D** p) { D* d = *p; void* h = d->h; U* u = d->u; E* e = &d->v.back(); fn_0057f28c(*d->t, h, u, e, d->k); if (!e->a) e->b = u->k; __typeof__(fn_00575854(h, e)) x_0 = fn_00575854(h, e); (*p)->r = x_0;}
