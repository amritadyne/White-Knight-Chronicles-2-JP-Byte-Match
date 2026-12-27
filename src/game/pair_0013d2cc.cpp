#include "wkc2.h"
#include "wkc2.h"
struct S { char z[28]; int id; }; struct O; struct U { char z[2012]; volatile u32 f; }; struct X { char z[21216]; U u; }; struct WW { char z[856012]; X* x; U* get() { return x ? &x->u : 0; } }; struct G { char z[128]; WW* w; }; struct Q { O* o; }; extern "C" { extern Q* g_014fae3c; extern G* g_014a54b8; void* fn_002e4124(O*); void fn_0032461c(void*, int); void fn_002ecb40(O*); }
extern "C" void fn_0013d2cc(S* s) { O* o = g_014fae3c->o; fn_0032461c(fn_002e4124(o), s->id); U* u = g_014a54b8->w->get(); if (u && (u->f & 2) && (u->f & 4)) fn_002ecb40(o); }
