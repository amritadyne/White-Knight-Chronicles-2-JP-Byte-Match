#include "wkc2.h"
#include "wkc2.h"
struct O5 { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(float); }; struct D { O5* o; }; struct N { N* pv; N* nx; D* d; }; struct S { char p0[23056]; N* hd; };

extern "C" int fn_00980284(S* s, float t) { N* n = s->hd; while (n) { D* d = n->d; N* nx = n->nx; if (d) { O5* o = d->o; if (o) o->f(t); } n = nx; } return 1; }
