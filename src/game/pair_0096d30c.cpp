#include "wkc2.h"
#include "wkc2.h"
struct A8 { int a, b, c; }; struct O5 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void f(); }; extern "C" void fn_00b2decc(void*); struct Rf { void* p; void cl() { if (p) { fn_00b2decc(p); p = 0; } } }; struct S { char p0[4]; O5* o; int a; char p1[12]; Rf r; char p2[1492]; int q; };
extern "C" { A8 fn_00bc8a30(int); void fn_00c49b38(O5*, A8, O5*); void fn_009733e0(int*); void fn_00bccd00(int*); }
extern "C" void fn_0096d30c(S* s) { if (s->o) { s->o->f(); fn_00c49b38(s->o, fn_00bc8a30(14), s->o); s->o = 0; } fn_009733e0(&s->a); s->r.cl(); fn_00bccd00(&s->q); }
