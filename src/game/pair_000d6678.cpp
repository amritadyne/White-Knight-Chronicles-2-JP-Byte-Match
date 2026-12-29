#include "wkc2.h"
#include "wkc2_ref.h"
struct RBs { ~RBs() {} int x_() { return 0; } };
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
    int addref() { return ++*(volatile int*)&n; }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); } bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    Rf() : p(0) {}
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); RBk<N>* z = o.p; p = z; if (z) z->addref(); }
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
struct Rz { void* p; Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
extern "C" __attribute__((noinline)) void stub_000d2184(void* a0, u16 a1, float a2, float a3, float a4) { __asm__ __volatile__("" : : "r"(a0), "r"(a1), "f"(a2), "f"(a3), "f"(a4)); }
extern "C" __attribute__((noinline)) void stub_000d2280(void* a0, u16 a1, float a2, float a3) { __asm__ __volatile__("" : : "r"(a0), "r"(a1), "f"(a2), "f"(a3)); }
extern "C" __attribute__((noinline)) void stub_000d21f8(void* a0, float a1) { __asm__ __volatile__("" : : "r"(a0), "f"(a1)); }
extern "C" __attribute__((noinline)) void stub_000d22ec(void* a0, float a1, float a2, float a3, float a4) { __asm__ __volatile__("" : : "r"(a0), "f"(a1), "f"(a2), "f"(a3), "f"(a4)); }
extern "C" __attribute__((noinline)) void stub_000d22a0(void* a0, float a1, float a2, float a3, float a4) { __asm__ __volatile__("" : : "r"(a0), "f"(a1), "f"(a2), "f"(a3), "f"(a4)); }
extern "C" __attribute__((noinline)) void stub_000d2378(void* a0, int a1, int a2, int a3, int a4) { __asm__ __volatile__("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4)); }
extern "C" __attribute__((noinline)) void stub_000d240c(void* a0, u32 a1) { __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" __attribute__((noinline)) void stub_000d2414(void* a0, u32 a1) { __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" __attribute__((noinline)) void stub_000d2424(void* a0, u32 a1) { __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" __attribute__((noinline)) void stub_000d61a4(void* a0) { __asm__ __volatile__("" : : "r"(a0)); }
struct S { char p[160]; float k160, k164; char q[8]; Rz a, b; char r[16]; u32 k200; R20 c; u32 k208, k212, k216; R20 d; u32 k224, k228; u32 f1 : 1, f2 : 1, f3 : 1, f4 : 1, f5 : 1, fb : 27; };
extern "C" void fn_000d6678(S* s) { for (int i = 0; i < 4; i++) stub_000d2184(s, i, 0, 0, 0); for (int i = 0; i < 4; i++) stub_000d2280(s, i, 0, 0); stub_000d21f8(s, 0); stub_000d22ec(s, 0, 0, 0, 0); stub_000d22a0(s, 0, 0, 0, 0); s->k164 = 0; s->k160 = 0; stub_000d2378(s, 0, 0, 0, 0);
 s->a = Rz(); s->b = Rz(); stub_000d240c(s, 1); stub_000d2414(s, 0); stub_000d2424(s, 0); s->k200 = 0; s->c = R20(); s->k208 = 0; s->k212 = 0; s->k216 = 0; s->d = R20(); s->k224 = 0; s->k228 = 0; s->f1 = 0; s->f2 = 0; s->f3 = 0; s->f4 = 0; s->f5 = 0; stub_000d2378(s, -1000, -1000, -1000, -1000); stub_000d61a4(s); }
