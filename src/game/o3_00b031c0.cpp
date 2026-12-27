extern "C" void stub_any();
#include "wkc2.h"
struct O_00b031c0;
struct Pk_00b031c0 { short a, b; O_00b031c0* c; }; struct O_00b031c0 { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b031c0 { O_00b031c0* o; };
extern "C" Pk_00b031c0* fn_00c62684(H_00b031c0*, int);
void f_00b031c0(H_00b031c0* h, int, H_00b031c0* q) { Pk_00b031c0* p = fn_00c62684(h, 16); p->c = 0; p->a = 21; p->b = 0; O_00b031c0* o = h->o; o->cur = o->beg + 16; o->b = false; }
// as ._Z10f_00b031c0P10H_00b031c0iS0_ 00b031c0
