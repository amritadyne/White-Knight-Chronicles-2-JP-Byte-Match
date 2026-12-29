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
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
struct D_001e13a4 { char q0[16]; T4 t; char q1[20]; Rch a, b; ~D_001e13a4(); };
D_001e13a4::~D_001e13a4() {  }
