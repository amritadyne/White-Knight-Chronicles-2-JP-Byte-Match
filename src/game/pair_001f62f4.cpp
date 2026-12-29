#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { int k; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline u32 rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p, __SIZE_TYPE__ k) { fn_000f3500(0, p, k); }
    u32 release() { return --*(volatile int*)&n; }
    void addref() { rf_inc(&n); rf_get(&n); }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    Rf() { stc_(p, 0); }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    s8 operator==(const Rf& o) const { return p == o.p; } u8 operator!=(const Rf& o) const { return p != o.p; }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};

typedef Rf<2> R20; typedef Rf<1> R12;
struct Rn { int n; void add() { ref_inc(&n); ref_get(&n); } u32 dec() { return --*(volatile int*)&n; } };
struct OV { virtual void del(); virtual void v0(); Rn n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { p = 0; if (p->n.dec() == 0) p->del(); } } ~ROV() { if (p) { p = 0; if (p->n.dec() == 0) p->del(); } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { p = 0; if (p->n.dec() == 0) p->del(); } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { void* z; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*) throw();
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { if (p) fn_00032e9c(p->o); p = o.p; } void free() { if (p) { p = 0; fn_00032f00(p->o); } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { p = o.p; free(); if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { p = 0; fn_00bc3740(p); } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { p = o.p; free(); if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);
struct Hy; struct X; struct Hx;
extern "C" { void fn_001660f4(Hx*, void*, u32) throw(); }
struct Hy { void* h; ~Hy() { if (h) { fn_00bc3750(h); h = 0; } } }; struct Hx : Hy { Hx(void* w, u32 n) { fn_001660f4(this, w, n); } bool ok() const { return h != 0; } };
extern "C" { void fn_00bc3800(X*, Hx*, int, int) throw(); R20 fn_000ee1ec(X*, void*, u32); }
struct Hz : Hy { ~Hz() {} }; struct X { s8 q[16]; Hz y; char r[4]; u8 ok() const { return y.h != 0; } X(Hx& o) { fn_00bc3800(this, &o, 0, 0); } ~X() {} };
extern "C" R20 fn_001f62f4(void* w, void* d, u32 n) { Hx h(w, (((n + 15) & ~15) + 16) & ~15); if (!h.ok()) return R20(); X x(h); if (!x.ok()) return R20(); R20 t(fn_000ee1ec(&x, d, n)); return t; }
