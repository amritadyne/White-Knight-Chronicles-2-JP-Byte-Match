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
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); } bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    Rf() { p = 0; }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    ~Rf() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};
typedef Rf<2> R20; typedef Rf<1> R12;
static inline void ia(int* q) { ++*(volatile int*)q; *(volatile int*)q; }
static inline int da(int* q) { --*(volatile int*)q; return *(volatile int*)q; }
struct OV { virtual void v0(); virtual void del(); int n; void add() { ia(&n); } int dec() { return da((int*)((char*)this + 4)); } };
struct ROV { OV* p; ROV(const ROV& q) { p = q.p; if (p) p->add(); } bool ok() const { return p != 0; } ~ROV() { if (p) { if (p->dec() == 0) p->del(); p = 0; } } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);

extern "C" { const char* fn_00041bd0(void*); u32 fn_00bc37b0(const char*); u32 fn_00bc3850(void*); void fn_00038db0(void*, const char*, u32*); R20 fn_000f1ee4(OV*, u32); }
struct Sv { u32 t, v; };
struct DD { u32 b; u32* o; }; 
struct RS { char p0[10]; u16 h10; char p[9476-12]; R20 r[32]; u32 x[32]; };
struct GG { char p[20]; ROV k20; char p1[24]; void** k48; char p2[8]; RS* k60; }; extern "C" GG* g_014dc254;
static inline void* fl(const R20& r) { if (r.ok()) return (void*)(((DD*)r.p->e)->b + *((DD*)r.p->e)->o); else return 0; }
extern "C" int fn_001e84d8(Sv* a, int n) {
  if (n < 0) return 1; const char* s = fn_00041bd0(a); GG* g = g_014dc254; ROV o = g->k20;
  if (o.ok()) { R20 h = fn_000f1ee4(o.p, fn_00bc37b0(s)); if (h.ok()) { RS* s = g->k60; s->r[s->h10] = h; const char* z = fn_00041bd0(a + 1); fn_00038db0(*g->k48, z, &s->x[s->h10]); s->x[s->h10] += fn_00bc3850(fl(h)); int i = s->h10++; s->x[i] = ((s->x[i] + 15) & ~15) + 16; } }
  return 0;
}
