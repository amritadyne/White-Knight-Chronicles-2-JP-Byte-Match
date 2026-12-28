#include "wkc2.h"
struct X1 { char p[2012]; u32 z : 30; u32 f2 : 1; u32 f1 : 1; char q[4608]; u16 n; }; struct X { char p[21216]; X1 x; }; struct T8 { char p[856012]; X* x; X1* gx() { return x ? &x->x : 0; } }; struct G { char p[128]; T8* t; }; struct R { char p[6]; u16 k; bool a, b; char q[2]; bool c; }; extern "C" { extern G* g_002f7d4c_0; u32 fn_0054bf8c(); }
extern "C" {
extern "C" void fn_002f7d4c(int, int, R* r) {   X1* x = g_002f7d4c_0->t->gx(); if (!x || !x->f2) { r->k = 3374; r->a = 0; r->b = 0; return; } u16 n = x->n; if (n < fn_0054bf8c()) { r->c = false; r->a = 1; }   }
}
