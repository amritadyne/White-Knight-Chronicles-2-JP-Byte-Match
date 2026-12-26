#include "wkc2.h"
extern "C" void stub_any();
struct Ob; struct Rc { int a; int n; };
struct Ob { virtual void v0(); virtual void v1(); Rc* r; };
struct Hn { int* p; int off; Hn() { off = 0; p = 0; } void rel() { if (p) { Ob* o = (Ob*)(*p + off); if (--o->r->n == 0) o->v1(); p = 0; off = 0; } } ~Hn() { rel(); }
 Hn& operator=(const Hn& o) { if (this != &o) { rel(); p = o.p; off = o.off; if (p) { Ob* b = (Ob*)(*p + off); ++b->r->n; } } return *this; } };
struct D_00935fe4 { char p[24]; Hn h; };
extern "C" void fn_00935fe4(D_00935fe4* t) { t->h = Hn(); }
struct D_009367cc { char p[24]; Hn h; };
extern "C" void fn_009367cc(D_009367cc* t) { t->h = Hn(); }
