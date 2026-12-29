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
    void st(RBk<N>* q) { p = q; if (p) p->addref(); } void set2(RBk<N>*& q) { free(); p = q; if (p) p->addref(); } void set3(const Rf& o) { free(); p = o.p; if (p) p->addref(); }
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
struct mem_pool { u32 a, b, c; mem_pool(int id); }; extern "C" { void fn_0002b48c(void*, int); void fn_0002b8ec(mem_pool, void*, u32); void* fn_0002baf8(u32, mem_pool); } inline mem_pool::mem_pool(int id) { fn_0002b48c(this, id); }
struct Ob { u32 k0, k4; u16 h8, h10; };
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
extern "C" { u32 fn_00bc5b10(char*); }
template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
extern "C" __attribute__((noinline)) void stub_001b5eb0(void* a0, void* a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" __attribute__((noinline)) u8 stub_001ab4a8(void* a0, const Rh& a1, char* a2) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(&a1), "r"(a2)); u8 r; __asm__("" : "=r"(r)); return r; }
enum HH { h0 = -64, h1 = 63 }; struct S { char p[704]; s64 z:11; HH heap:7; u64 z2:46; }; extern "C" { int fn_0016496c(int); void* fn_001c80cc(int, int, u32); void fn_0003305c(void*); int fn_000f16fc(void*, R20*); extern u32 g_01356e98[], g_01356e78[]; }
struct Rq : Rh { Rq(Pc* q) { p = q; fn_00032e9c(p->o); } };
static inline void rs(R20* a, R20* b) { if (b != a) { a->free(); a->p = b->p; if (a->p) a->p->addref(); } }
struct NN {}; inline void* operator new(unsigned int, void* p, NN) { return p; }
struct M0 { M0() __asm__("fn_0003305c"); virtual ~M0(); Pc* k4; u32 z[5]; }; struct M : M0 { Rh gt() { return Rq(k4); } void g2(Rh& r) { r.p = k4; fn_00032e9c(r.p->o); } M() {} virtual ~M(); }; struct N0 { virtual ~N0() {} u32 a, b, c; N0() : a(0), b(0), c(0) {} }; struct N : N0 { virtual ~N(); R20 d; N() {} };
struct X { R20 r; float f4; Rh k8; char* k12; };
extern "C" int fn_001b8d00(S* s, X* x, R20* rp) { if (!x || !rp->ok()) return 0; stub_001b5eb0(s, x); int h = s->heap; char* d = d0(rp->p->e[0]); if (!fn_00bc5b10(d)) return 0; void* mm = fn_001c80cc(28, fn_0016496c(s->heap), fn_00bc5b10(d)); if (!mm) return 0; { Rh& kk = x->k8; M* m = new (mm, NN()) M; { Rh t; m->g2(t); kk = t; } } if (!stub_001ab4a8(s, Rh(x->k8), d)) return 0;
N* n = (N*)fn_0002baf8(20, mem_pool(h)); N* k = n ? new (n, NN()) N : (N*)n; x->k12 = (char*)k;  if (!n) return 0; if (fn_000f16fc(n, rp) < 0) return 0; { R20& a = x->r; if (rp != &a) { a.free(); a.p = rp->p; if (a.p) a.p->addref(); } } x->f4 = 1.0f; return 1; }
