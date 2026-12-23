extern "C" void stub_any();
#include "wkc2.h"
struct P; struct O { int x[2]; P* fr; int y; int s; }; struct P { int x[3]; int rc; int y; int st; int z[4]; O* o; int w; P* nx; }; struct T { P* p; };
void f(T* t) { P* p = t->p; if (!p) return; if (--p->rc == 0) { O* o = p->o; p->nx = o->fr; p->st = o->s; o->fr = p; } t->p = 0; }
// as ._Z1fP1T 00b89af8
