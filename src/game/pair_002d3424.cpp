#include "wkc2.h"
extern "C" { void fn_00bc3750(void*); void fn_000f3500(int, void*, unsigned int); void* fn_00bc2ee0(void*, const void*, unsigned int); }
struct Hb { void* h; Hb() : h(0) {} ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
static inline void rdc(volatile int* n) { --*n; } static inline void rin(volatile int* n) { ++*n; } static inline int rgt(volatile int* n) { return *n; }
struct Rc0 { ~Rc0() {} };
struct Rn { int n; void add() { rin(&n); rgt(&n); } int dec() { rdc(&n); return rgt(&n); } };
struct Se { u32 a; Hb h; };
struct C20 : Rc0 { int n; Se e[2]; void add() { rin(&n); rgt(&n); } int dec() { rdc(&n); return rgt(&n); } void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
struct C12 : Rc0 { int n; Se e[1]; void add() { rin(&n); rgt(&n); } int dec() { rdc(&n); return rgt(&n); } void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
template<class T> struct RP { T* p; RP() : p(0) {} RP(T* q) : p(q) { if (p) p->add(); } RP(const RP& o) { p = o.p; if (p) p->add(); } void rel() { if (p) { if (p->dec() == 0) delete p; p = 0; } } ~RP() { rel(); } RP& operator=(const RP& o) { if (this != &o) { rel(); p = o.p; if (p) p->add(); } return *this; } };
typedef RP<C20> R20; typedef RP<C12> R12;
struct OV { virtual void v0(); virtual void del(); Rn n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
extern "C" { void* fn_00c1b140(void*); void fn_00c1b0a8(void*, void*); void* fn_00c1b200(void*); void fn_00c1b010(void*, void*); }
struct Al { char a[16]; char f[4656]; char h[4656]; void* get() { return fn_00c1b140(f); } void put(void* p) { fn_00c1b0a8(f, p); } void* get2() { return fn_00c1b200(h); } void put2(void* p) { fn_00c1b010(h, p); } }; Al g_014ef410;
struct NN {}; inline void* operator new(__SIZE_TYPE__ n, void* p, NN) throw() { return p; }
struct N { u32 k; R20 r; N* nx;  }; struct L { u32 a; N* h; };
extern "C" void fn_002d3424(L* l, u32 k, R20& o) { N* n = new (g_014ef410.get(), NN()) N; n->k = k; n->r = o; n->nx = l->h; l->h = n; }
