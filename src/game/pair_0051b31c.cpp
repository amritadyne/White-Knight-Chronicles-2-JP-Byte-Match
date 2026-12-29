#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { union { char u2309_0; void* p; }; ~RAr() { if (p) { fn_00bc3750(p); stc_(p, 0); } } };
struct RIt { union { char u306190_0; int k; }; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline u32 rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p, __SIZE_TYPE__ k) { fn_000f3500(0, p, k); }
    u32 release() { return --*(volatile int*)&n; }
    void addref() { rf_get(&n); rf_inc(&n); }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; stc_(p, 0); } }
    Rf() { stc_(p, 0); }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); }
    char operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { if (p) p->addref(); free(); p = o.p; }
        return *this;
    }
};

typedef Rf<2> R20; typedef Rf<1> R12;
struct Rn { union { s8 u456344_0; int n; }; void add() { ref_inc(&n); ref_get(&n); } int dec() { return --*(volatile int*)&n; } };
struct OV { template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; } virtual void del(); virtual void v0(); union { Rn n; s8 u794816_0; }; void add() { n.add(); } };
struct ROV { union { char u683735_0; OV* p; }; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); stc_(p, 0); } } ~ROV() { if (p) { stc_(p, 0); if (p->n.dec() == 0) p->del(); } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { stc_(p, 0); if (p->n.dec() == 0) p->del(); } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00bc3740(void*); void fn_00032f00(void*); }
struct Pc { union { void* o; char u968148_0; }; }; struct Rch { union { char u388984_0; Pc* p; }; ~Rch() { if (p) { stc_(p, 0); fn_00032f00(p->o); } } };
struct Ha { union { void* h; s8 u106980_0; }; Ha() : h(0) {} ~Ha() { if (h) { stc_(h, 0); fn_00bc3740(h); } } };
struct T4 { union { int z; u8 u847310_0; }; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*) throw();
struct Rh { union { bool u696340_0; Pc* p; }; Rh() { stc_(p, 0); } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); stc_(p, 0); } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { union { void* p; s8 u654529_0; }; u8 ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { stc_(p, 0); } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { stc_(p, 0); fn_00bc3740(p); } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { p = o.p; free(); if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { union { void* h; s8 u139410_0; }; Hb() { stc_(h, 0); } Hb(int q) { stc_(h, q); } ~Hb() { if (h) { fn_00bc3750(h); stc_(h, 0); } } };
extern "C" void fn_00bc3c80(void*) throw();

static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
struct GG { union { u32 k0; u8 u984370_0; }; union { float f4; s8 u317433_0; }; union { s8 u699243_0; float f8; }; char p[100]; union { char u873064_0; void* k112; }; }; extern "C" { extern GG* g_014a54b8; }
struct Ah { union { u32 p; s8 u266420_0; }; };
extern "C" { void fn_00035734(u32, u32*, u32*) throw(); void* fn_00038db0(void*, const char*, u32*); void fn_00035ad4(u32); int fn_00bc3120(char*, const char*, ...) throw(); void fn_000685c8(void*, u32, const char*, void*, u32, void*, u32); u32 fn_00bc3770(void*); u8 fn_00064f7c(void*, const char*, R20&, u32&); void* fn_00bc3760(char*, u32); u32 fn_00bc3780(void*); }
struct Zd { ~Zd() {} };
struct D_0051b31c { template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; } virtual void v1(); virtual void v2(); virtual void v0(); virtual void v3(); virtual bool v4(); union { u32 k4; s8 u825252_0; }; bool b8; char p0[263]; u32 k272; union { s8 u417861_0; float f276; }; union { float f280; char u661536_0; }; char p1[20]; union { char u346047_0; float f304; }; union { float f308; s8 u286379_0; }; union { u8 p2[10]; char u317237_0; }; bool b322; char n[97]; void go(); bool b420; };
void D_0051b31c::go() {
  if (b8) return; if (!v4()) return;
  u32 a = 0, b = 0;  b8 = 1; b322 = 1; fn_00035734(k272, &a, &b); Zd zd; 
  char s[64] = {0}; u32 i = 0, j = 0; void* h = (void*)a;
  fn_00bc3120(s, "%s.p3img", n); void* x = fn_00038db0((void*)h, s, &i); fn_00bc3120(s, "%s.p3igg", n); void* y = fn_00038db0((void*)h, s, &j);
  void* g = g_014a54b8->k112; if (g) {
    fn_000685c8(g, b420 ? 7 : 4, n, x, i, y, j);
    if (b420) { R20 r; u32 z = 0; if (fn_00064f7c(g, n, r, z)) { char* p = 0; if (r.ok()) p = d0(r.p->e[0]); if (p) { void* t = fn_00bc3760(p, z); if (t) {
      f304 = (float)fn_00bc3770(t) / g_014a54b8->f4; f308 = (float)fn_00bc3780(t) / g_014a54b8->f8; f276 = f304 * -0.5f + 0.5f; f280 = f308 * -0.5f + 0.5f; } } } }
  }
  fn_00035ad4(k272); stc_(k272, -1);
}
