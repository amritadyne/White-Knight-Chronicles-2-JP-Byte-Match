#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { union { void* p; char u950490_0; }; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { u32 k; RAr a; };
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
    Rf() { p = 0; }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); }
    bool operator==(const Rf& o) const { return p == o.p; } u8 operator!=(const Rf& o) const { return p != o.p; }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); if (p) p->addref(); p = o.p; }
        return *this;
    }
};

typedef Rf<2> R20; typedef Rf<1> R12;
struct Rn { union { int n; }; void add() { ref_get(&n); ref_inc(&n); } int dec() { return --*(volatile int*)&n; } };
struct OV { virtual void v0(); virtual void del(); Rn n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); stc_(p, 0); } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00bc3740(void*); void fn_00032f00(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); stc_(p, 0); } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { R20 c; union { int z; }; ROV a, b; ~T4() {} };
extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; u8 ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { stc_(p, 0); } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); stc_(p, 0); } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { stc_(h, 0); } Hb(void* q) { stc_(h, q); } ~Hb() { if (h) { fn_00bc3750(h); stc_(h, 0); } } };
extern "C" void fn_00bc3c80(void*);

struct EE { R12 a; Rh b; }; struct TT { u32 k; Rh h; }; struct W;
extern "C" { u8 stub_001b16cc(W*, u32, const EE*, Rh, bool) __attribute__((noinline)); u8 stub_001ba424(W*, const EE*, u32, R20, u8) __attribute__((noinline)); }
u8 stub_001b16cc(W* p0, u32 p1, const EE* p2, Rh p3, bool p4) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(&p3), "r"(p4)); fn_00032e9c(0); return r; }
u8 stub_001ba424(W* p0, const EE* p1, u32 p2, R20 p3, u8 p4) { u8 r; fn_00032e9c(0); __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(&p3), "r"(p4)); return r; }
extern "C" int fn_001bb138(W* w, u32 id, const EE* e, const TT* t, const R20& v, char a, bool b) { Rh h; u32 k; if (t) { h = t->h; k = t->k; } else k = 0; if (!stub_001b16cc(w, id, e, h, b)) return 0; return stub_001ba424(w, e, k, v, a); }
