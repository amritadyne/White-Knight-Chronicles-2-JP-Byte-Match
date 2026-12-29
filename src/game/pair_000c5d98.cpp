#include "wkc2.h"
extern "C" { void fn_00bc3750(void*); void fn_000f3500(int, void*, unsigned int); void* fn_00bc2ee0(void*, const void*, unsigned int); }
struct Hb { void* h; Hb() : h(0) {} ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Rc0 { volatile int n; ~Rc0() {} void add() { ++n; (void)n; } int dec() { --n; return n; } };
struct Se { u32 a; Hb h; };
struct C20 : Rc0 { Se e[2]; void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
struct C12 : Rc0 { Se e[1]; void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
template<class T> struct RP { T* p; RP() : p(0) {} RP(T* q) : p(q) { if (p) p->add(); } RP(const RP& o) : p(o.p) { if (p) p->add(); } void rel() { if (p) { if (p->dec() == 0) delete p; p = 0; } } ~RP() { if (p) { if (p->dec() == 0) delete p; p = 0; } } RP& operator=(const RP& o) { if (this != &o) { if (p) { if (p->dec() == 0) delete p; p = 0; } p = o.p; if (p) p->add(); } return *this; } };
typedef RP<C20> R20; typedef RP<C12> R12;
struct OV { virtual void v0(); virtual void del(); Rc0 n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } };
extern "C" void fn_00bc3740(void*);
struct R1 { void* p; void rel() { if (p) { fn_00bc3740(p); p = 0; } } }; struct M8 { u32 a, b, c, d, e, f, g, h; void z() { __builtin_memset(this, 0, sizeof(*this)); } };
struct S { char p[24]; R1 a; M8 m; u32 x, y; ROV d; u32 z; R12 b, c; };
extern "C" void fn_000c5d98(S* s) { s->a.rel(); s->m.z(); s->x = 0; s->y = 0; s->b.rel(); s->c.rel(); s->d.rel(); }
