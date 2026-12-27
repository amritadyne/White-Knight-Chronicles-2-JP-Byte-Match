extern "C" void stub_any();
#include "wkc2.h"
struct O_00b02d1c;
struct Pk_00b02d1c { short a, b; O_00b02d1c* c; }; struct O_00b02d1c { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b02d1c { O_00b02d1c* o; };
extern "C" Pk_00b02d1c* fn_00c62684(H_00b02d1c*, int);
void f_00b02d1c(H_00b02d1c* h, int, H_00b02d1c* q) { Pk_00b02d1c* p = fn_00c62684(h, 16); p->a = 4; p->b = 0; p->c = 0; O_00b02d1c* o = h->o; o->cur = o->beg + 16; o->b = false; }
// as ._Z10f_00b02d1cP10H_00b02d1ciS0_ 00b02d1c
