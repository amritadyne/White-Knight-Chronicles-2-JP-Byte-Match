extern "C" void stub_any();
#include "wkc2.h"
struct O;
struct Pk { short a, b; O* c; }; struct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };
extern "C" Pk* fn_00c62684(H*, int);
void f(H* h, int, H* q) { Pk* p = fn_00c62684(h, 16); p->c = 0; p->a = 21; p->b = 0; O* o = h->o; o->cur = o->beg + 16; o->b = false; }
// as ._Z1fP1HiS0_ 00b031c0
