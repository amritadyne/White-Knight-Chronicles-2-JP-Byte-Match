#include "wkc2.h"
extern "C" void stub_any();
struct Ob; struct Rc { int a; int n; };
struct Ob { virtual void v0(); virtual void v1(); Rc* r; };
struct WW { int z; int* p; int off; }; struct Hn { int* p; int off; Hn(const WW* w) { p = 0; off = 0;  if (w) { p = w->p; off = w->off; Ob* b = p ? (Ob*)(*p + off) : 0; ++b->r->n; } } Ob* get() { return p ? (Ob*)(*p + off) : 0; } Hn() { off = 0; p = 0; } void rel() { if (p) { Ob* o = (Ob*)(*p + off); if (--o->r->n == 0) o->v1(); p = 0; off = 0; } } ~Hn() { rel(); }
 Hn& operator=(const Hn& o) { if (this != &o) { rel(); p = o.p; off = o.off; if (p) { Ob* b = (Ob*)(*p + off); ++b->r->n; } } return *this; } };
extern "C" struct D { char p[3136]; Hn h[4]; }; extern "C" void fn_0093db20(D* t, int i, const WW* w) { t->h[i] = Hn(w); }
