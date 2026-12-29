#include "wkc2.h"
#include "wkc2_ref.h"
struct RBs { int n; ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { int k; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    RIt e[N];
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { rf_dec(&n); return rf_get(&n); }
    void addref() { ++*(volatile int*)&n; }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p != 0) { if (p->release() == 0) { delete p; } p = 0; } }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); } bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    Rf() { p = 0; }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this == &o) return *this; free(); p = o.p; if (p) p->addref();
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
extern "C" { u32 fn_00bc5ab0(void*); void fn_00032ff0(void*); }
static inline char* d0(RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
extern "C" char g_01356f28[]; static inline bool mt(u32 a, u32 b) { return a > b; } static inline bool lt(u32 a, u32 b) { return a < b; } static inline bool lt3(const u32& a, const u32& b) { return a < b; }
struct Bs { virtual ~Bs() __asm__("fn_00032ff0"); u32 z[3]; }; struct E44 { R12 h; u32 z[10]; };
extern "C" void fn_01056574(void*);
struct D_001c6f14 : Bs { void operator delete(void* p) { fn_01056574(p); } R12 a; R20 b; R12 c; u16 u, of; E44* base() { return (E44*)((char*)this + of); } E44* at(u32 i) { return (E44*)((u32)this + of) + i; } bool lt2(u32 i) { return i < fn_00bc5ab0(b.p ? d0(b.p->e[0]) : 0); } u32 cnt() { return fn_00bc5ab0(b.p ? d0(b.p->e[0]) : 0); } void fr() { if (b.ok()) { E44* e = at(0); for (u32 i = 0; i < cnt(); i++) { e->h.free(); e++; } } a.free(); b.free(); c.free(); } virtual ~D_001c6f14(); };
D_001c6f14::~D_001c6f14() { fr(); }
