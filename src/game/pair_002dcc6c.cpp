#include "wkc2.h"
#include "wkc2.h"
struct C { char z[20]; void* h; }; extern C* g_014fae3c;
struct N { char z[32]; N* nx; }; struct S { char p0[43072]; N* n; char p1[132]; bool b; };
extern "C" { u8 fn_00bc5f30(void*, N*); void fn_00bc66c0(void*, N*, u8); }
extern "C" void fn_002dcc6c(S* s) { void* h = g_014fae3c->h; if (!h) return; bool b = !s->b; for (N* n = s->n; n; n = n->nx) if (fn_00bc5f30(h, n)) fn_00bc66c0(h, n, b); }
