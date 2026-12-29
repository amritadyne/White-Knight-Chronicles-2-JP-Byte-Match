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
struct Ob { u32 k0, k4; u16 h8, h10; };
static inline bool ok(void* o) { return o != 0; }
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
extern "C" __attribute__((noinline)) u8 stub_00064f7c(void* a0, const char* a1, R20& a2, u32& a3) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1), "r"(&a2), "r"(&a3)); u8 r; __asm__("" : "=r"(r)); return r; }
static inline char* d3(const RIt& i) { if (!i.a.p) return 0; return d0(i); } static inline char* d1(const RIt& i) { return i.a.p ? d0(i) : 0; } static inline char* d2(const RIt& i) { char* v = 0; if (i.a.p) v = d0(i); return v; }
static inline char* d4(const RIt& i) { if (ok(i.a.p)) return d0(i); else return 0; } static inline char* d5(const RIt& i) { if (ok(i.a.p)) return d0(i); return 0; }
struct St { u32 a, b, k8, c; u32 z[8]; }; struct S { char p[296]; void* k296; };
extern "C" { void fn_00bc37c0(char*, u32, u32, St*); void* fn_00bc37d0(char*, St*, u32*); void* fn_00bc2ee0(void*, const void*, u32); }
static inline u32 fl(const RIt& i) { Ob* o = (Ob*)i.a.p; if (ok(o)) return (-(int)o->h10 & 0x80000000) | (i.k + o->k4); else return 0; }
struct mem_pool { u32 a, b, c; };
struct Ob4 { u32 z[4]; Ob4() __asm__("fn_000dcf58"); ~Ob4() __asm__("fn_000dcf60"); };
extern "C" { int fn_000dcf64(mem_pool); int fn_000dd4f8(Ob4*); int fn_000dd3b4(Ob4*, void*, int); int fn_000dd0e0(Ob4*, void*); int fn_000dd0b0(Ob4*); int fn_000dd084(Ob4*); }
extern "C" int fn_00066714(S* s, mem_pool pl, const char* n, void* in, int m) {
  if (!n) return -1; if (!in) return -2; R20 r; u32 x = 0; if (!stub_00064f7c(s, n, r, x)) return -3;
  char* p = d0(r.p->e[0]); St st; u32 off; fn_00bc37c0(p, x, fl(r.p->e[1]), &st); if (!fn_00bc37d0(p, &st, &off)) return -4;
  Ob4 o; mem_pool q = pl; if (fn_000dcf64(q)) return -5; if (fn_000dd4f8(&o)) return -6; if (fn_000dd3b4(&o, in, m)) return -7;
  if (fn_000dd0e0(&o, d1(r.p->e[1]) + off)) { fn_000dd0b0(&o); fn_000dd084(&o); return -8; }
  if (fn_000dd0b0(&o)) return -9; return fn_000dd084(&o) ? -10 : 0;
}
