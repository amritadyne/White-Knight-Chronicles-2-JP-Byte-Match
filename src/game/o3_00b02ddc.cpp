extern "C" void stub_any();
#include "wkc2.h"
struct O_00b02ddc;
struct Pk_00b02ddc { short a, b; O_00b02ddc* c; }; struct O_00b02ddc { int x[3]; int cur; int y; int beg; bool b; }; struct H_00b02ddc { O_00b02ddc* o; };
extern "C" Pk_00b02ddc* fn_00c62684(H_00b02ddc*, int);
void f_00b02ddc(H_00b02ddc* h, int, Pk_00b02ddc* q) { if (q->c != 0) { Pk_00b02ddc* p = fn_00c62684(h, 16); p->a = 4; p->b = 0; p->c = 0; O_00b02ddc* o = h->o; o->cur = o->beg + 16; o->b = false; } }
// as ._Z10f_00b02ddcP10H_00b02ddciP11Pk_00b02ddc 00b02ddc
