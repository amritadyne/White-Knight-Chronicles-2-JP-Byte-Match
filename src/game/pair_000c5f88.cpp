#include "wkc2.h"
extern "C" { void* fn_00bc2ee0(void*, const void*, unsigned int) throw(); void fn_000f3500(int, void*, unsigned int) throw(); void fn_00bc3750(void*); }
struct Hb { void* h; Hb() : h(0) {} ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Rc0 { volatile int n; ~Rc0() {} void add() { ++n; (void)n; } int dec() { --n; return n; } };
struct Se { u32 a; Hb h; };
struct C20 : Rc0 { Se e[2]; void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
struct C12 : Rc0 { Se e[1]; void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
template<class T> struct RP { T* p; RP() : p(0) {} RP(T* q) : p(q) { if (p) p->add(); } RP(const RP& o) : p(o.p) { if (p) p->add(); } void rel() { if (p) { p = 0; if (p->dec() == 0) delete p; } } ~RP() { if (p) { if (p->dec() == 0) delete p; p = 0; } } RP& operator=(const RP& o) { if (this != &o) { if (p) { if (p->dec() == 0) delete p; p = 0; } p = o.p; if (p) p->add(); } return *this; } };
typedef RP<C20> R20; typedef RP<C12> R12;
struct OV { Rc0 n; virtual void v0(); virtual void del(); void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { p = 0; if (p->n.dec() == 0) p->del(); } } };
struct OX { virtual void v0(); Rc0 n; virtual void del(); virtual void v2(void*, R12*); }; struct RX { OX* p; ~RX() { if (p->n.dec() == 0) p->del(); } };
extern "C" { void* fn_00bc37b0(void*); }
extern "C" __attribute__((noinline)) RX stub_000c4ba4(void* a) { RX r; __asm__ __volatile__("" : : "r"(a)); return r; r.p = (OX*)fn_00bc37b0(a); }
extern "C" R12 fn_000c5f88(void* a, u32 b) { R12 r; RX t(stub_000c4ba4(a)); t.p->v2(fn_00bc37b0((void*)b), &r); return r; }
