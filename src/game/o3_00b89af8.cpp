extern "C" void stub_any();
#include "wkc2.h"
struct P_00b89af8; struct O_00b89af8 { int x[2]; P_00b89af8* fr; int y; int s; }; struct P_00b89af8 { int x[3]; int rc; int y; int st; int z[4]; O_00b89af8* o; int w; P_00b89af8* nx; }; struct T_00b89af8 { P_00b89af8* p; };
void f_00b89af8(T_00b89af8* t) { P_00b89af8* p = t->p; if (!p) return; if (--p->rc == 0) { O_00b89af8* o = p->o; p->nx = o->fr; p->st = o->s; o->fr = p; } t->p = 0; }
// as ._Z10f_00b89af8P10T_00b89af8 00b89af8
