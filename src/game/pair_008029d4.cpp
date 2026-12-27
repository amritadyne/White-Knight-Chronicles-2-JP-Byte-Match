#include "wkc2.h"
struct P { u8 a; int b; }; extern "C" void fn_008050bc(void*, void*, P); struct S { char p[4340]; void* q; };
extern "C" void fn_008029d4(S* s, void* x, P p) { P q; q.a = p.a; q.b = p.b; fn_008050bc(s->q, x, q); }
