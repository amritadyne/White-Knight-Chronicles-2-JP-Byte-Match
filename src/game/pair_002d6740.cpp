#include "wkc2.h"
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p != 0) { fn_00bc3750(p); p = 0; } } };
struct RIt { int k; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    ~RBk() {}
    int release() { volatile int* q = &n; return --*q; }
    int addref() { return ++*(volatile int*)&n; }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p != 0) { if (p->release() == 0) { delete p; } p = 0; } }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); } bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    Rf() : p(0) {}
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { if (p != 0) { if (p->release() == 0) { delete p; } p = 0; } p = o.p; if (p) p->addref(); }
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

static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
struct A4 { R20 v[4]; R20& operator[](int i) { return v[i]; } R20* at(int i) { return &v[i]; } }; struct W { u32 a, b; R20 v[4]; void* k24; R20& g(int i) { return v[i]; } bool has(int i) { return v[i].ok(); } char* gd(int i) { return d0(v[i].p->e[0]); } };
extern "C" { int fn_00bc5b00(char*, void*); int fn_00bc4c20(char*); u8 fn_002d358c(void*, void*, R20*, u16*); }
extern "C" int fn_002d6740(W* w, void* a, R20& o, u16* ix) {
  for (u32 i = 0; i < 4; i++) if (w->v[i].ok()) { int n = fn_00bc5b00(d0(w->v[i].p->e[0]), a); if (n != fn_00bc4c20(d0(w->v[i].p->e[0]))) { o = w->v[i]; *ix = n; return 1; } }
  if (w->k24) { R20 h; u16 x; if (fn_002d358c(w->k24, a, &h, &x)) { o = h; *ix = x; return 1; } } return 0;
}
