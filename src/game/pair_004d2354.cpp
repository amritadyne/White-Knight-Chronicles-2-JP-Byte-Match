#include "wkc2.h"
extern "C" { void fn_00bc3740(void*); void fn_00bc37a0(void*); }
struct P { void* p; void rel() { if (p) { fn_00bc3740(p); p = 0; } } void set(const P& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } } };
extern "C" struct S { char x[12]; P b; P a; }; extern "C" void fn_004d2354(S* s, P* x, P* y) { s->a.set(*x); s->b.set(*y); }
