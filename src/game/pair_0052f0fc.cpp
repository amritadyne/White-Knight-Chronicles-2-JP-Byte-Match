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

struct Hx; struct X;
extern "C" { void fn_001660f4(Hx*, int, u32) throw(); void fn_00166090(Hx*, int, u32) throw(); void fn_00bc3800(X*, Hx*, int, int); u32 fn_00bc3850(char*); R20 fn_000ee2cc(R20, X*, const void*, u32); R12 fn_000ee5a8(X*, const void*, u32); }
struct Hy { void* h; ~Hy() { if (h) { fn_00bc3750(h); h = 0; } } }; struct Hx : Hy { Hx(int w, u32 n) { fn_001660f4(this, w, n); } bool ok() const { return h != 0; } };
struct X { char q[16]; void* h; char r[4]; bool ok() const { return h != 0; } X(const Hx& o) { fn_00bc3800(this, (Hx*)&o, 0, 0); } ~X() { ((Hy*)&h)->~Hy(); } };
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }

struct S { R12 r; u32 k4; };
extern "C" __attribute__((noinline)) void stub_0052f048(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" __attribute__((noinline)) void stub_0052ed34(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

extern "C" void fn_0052f0fc(S* s, const void* d, u32 n) { if (s->r.ok()) stub_0052f048(s); X x(Hx(11, n + ((n & 15) ? 16 - (n & 15) : 16))); s->r = fn_000ee5a8(&x, d, n); s->k4 = 0; stub_0052ed34(s); }
