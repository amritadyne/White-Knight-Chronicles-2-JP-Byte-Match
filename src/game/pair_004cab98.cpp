#include "wkc2.h"
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { int k; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p, __SIZE_TYPE__ k) { fn_000f3500(0, p, k); }
    int release() { return --*(volatile int*)&n; }
    void addref() { rf_inc(&n); rf_get(&n); }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    Rf() { p = 0; }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); }
    bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};

typedef Rf<2> R20; typedef Rf<1> R12;
struct Rn { int n; void add() { ref_inc(&n); ref_get(&n); } int dec() { return --*(volatile int*)&n; } };
struct OV { virtual void v0(); virtual void del(); Rn n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);
extern "C" { void fn_00bc47c0(void*); void fn_00bc47d0(void*); void fn_00bc4620(void*, float, float, float, float); void fn_00bc4630(void*, int); void fn_00bc4640(void*, int, void*); void fn_00bc4920(void*); void fn_00bc4660(void*, int, int); void fn_00bc4740(void*, void*, int, int, void*); void fn_00bc4750(void*, int, int, int); void fn_00bc46a0(void*, int, int); void fn_00bc46b0(void*, int, void*); void fn_00bc46c0(void*, int, int, int, int, int); void fn_00bc4670(void*, int, int, int, int, int, int); void fn_00bc4bb0(void*, int, float, float, float, float); }
struct Vq { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(void*); }; struct A8 { u32 a, b; Rz k8; }; struct A6 { char q[80]; A8* k80; }; extern A6* g_014a54b8; struct W { char q[56]; Vq* k56; }; extern W* g_014fae3c; struct S { char q[72]; void* k72; };
struct Rq { void* p; Rq(const Rz& o) : p(o.p) { if (p) fn_00bc37a0(p); } ~Rq() { if (p) fn_00bc3740(p); } };
extern "C" { void fn_004c6360(void*, void*); }
static inline void set(void* g, int u, void* t) { fn_00bc46b0(g, u, t); fn_00bc46c0(g, u, 0, 1, 1, 1); fn_00bc4670(g, u, 5, 5, 5, 0, 7); }
extern "C" void fn_004cab98(S* s, void* g) { A8* a = g_014a54b8->k80; fn_00bc46a0(g, 6, 1); { Rq t(a->k8); fn_00bc46b0(g, 6, t.p); } fn_00bc46c0(g, 6, 0, 1, 1, 1); fn_00bc4670(g, 6, 5, 5, 5, 0, 7); void** p = &s->k72; if (*p) { fn_00bc46a0(g, 7, 1); set(g, 7, *p); } fn_00bc4660(g, 9, 1); fn_00bc4660(g, 25, 770); fn_00bc4660(g, 26, 771); fn_00bc4660(g, 27, 0); fn_00bc4660(g, 28, 0); fn_00bc4670(g, 4, 5, 5, 5, 0, 7); fn_00bc4bb0(g, 4, 0.0f, 0.0f, 0.0f, 0.0f); g_014fae3c->k56->v6(g); fn_004c6360(s, g); }