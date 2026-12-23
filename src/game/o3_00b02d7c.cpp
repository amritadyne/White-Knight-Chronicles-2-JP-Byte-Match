extern "C" void stub_any();
#include "wkc2.h"
struct O_00b02d7c;
struct Pk_00b02d7c { short a, b; O_00b02d7c* c; }; struct O_00b02d7c { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b02d7c { O_00b02d7c* o; };
extern "C" Pk_00b02d7c* fn_00c62684(H_00b02d7c*, int);
void f_00b02d7c(H_00b02d7c* h, int, H_00b02d7c* q) { Pk_00b02d7c* p = fn_00c62684(h, 16); p->a = 3; p->b = 0; p->c = 0; O_00b02d7c* o = h->o; o->cur = o->beg + 16; o->b = false; }
// as ._Z10f_00b02d7cP10H_00b02d7ciS0_ 00b02d7c
