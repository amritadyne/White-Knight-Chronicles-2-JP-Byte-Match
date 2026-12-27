#include "wkc2.h"
extern "C" void stub_any();
struct Ob; struct Rc { int a; int n; };
struct Ob { virtual void v0(); virtual void v1(); Rc* r; };
struct WW { int z; int* p; int off; }; struct Hn { int* p; int off; Hn(const WW* w) { p = 0; off = 0;  if (w) { p = w->p; off = w->off; Ob* b = p ? (Ob*)(*p + off) : 0; ++b->r->n; } } Ob* get() { return p ? (Ob*)(*p + off) : 0; } Hn() { off = 0; p = 0; } void rel() { if (p) { Ob* o = (Ob*)(*p + off); if (--o->r->n == 0) o->v1(); p = 0; off = 0; } } ~Hn() { rel(); }
 Hn& operator=(const Hn& o) { if (this != &o) { rel(); p = o.p; off = o.off; if (p) { Ob* b = (Ob*)(*p + off); ++b->r->n; } } return *this; } };
struct Vec; extern "C" void fn_00c86620(void*, int); struct Vec { Hn* p; int n; u32 cap; bool full() { return n == (int)(cap & 0x3fffffff); } void push(const Hn& h) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, 8); Hn* q = &p[n++]; *q = h; } };
struct D { char p[16]; Vec v; };
extern "C" void fn_0093b27c(D* t, const WW* w) { Vec& v = t->v; if (v.n == 128) return; v.push(Hn(w)); }
