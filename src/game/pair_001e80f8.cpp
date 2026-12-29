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

extern "C" { u32 fn_00bc5ab0(void*); u8 fn_00be8974(void*); u32 fn_000769b4(const void*, const char*, int, int, int, int); }
struct DD { u32 b; u32* o; }; static inline void* d0(void* e) { return e; }
struct Fl { u8 f7:7, on:1; void s() { on = 1; } }; struct E44 { char p[31]; Fl fl; char p2[12]; };
struct MO { char p[20]; char* k20; char p1[6]; u16 of; u32 cnt() { return fn_00bc5ab0(k20 ? (void*)(((DD*)(k20 + 4))->b + *((DD*)(k20 + 4))->o) : 0); } E44* at() { return (E44*)((char*)this + of); } };
extern "C" MO* fn_00bed118(void*);
struct EE { R12 a; Rh b; };
struct RS { u32 k0; u16 h4, h6; char p[9208-8]; u32 k9208; EE x; char p1[9732-9220]; u8 c[16]; EE pp[1]; };
struct GG { char p[60]; RS* k60; }; extern "C" GG* g_014dc254; extern "C" const char g_011aff30[];
extern "C" void fn_001e80f8(const char* n, EE* e, u8 c, int m) {
  RS* s = g_014dc254->k60; if (!s) return;
  if (m == 0) { if (e->a.ok()) s->x.a = e->a; if (fn_00be8974(&e->b)) s->x.b = e->b; s->k9208 = fn_000769b4(g_011aff30, n, 0, -1, 0, 0); }
  else { if (fn_00be8974(&e->b)) { MO* o = fn_00bed118(&e->b); Fl* f = &o->at()->fl; for (u32 i = 0; i < o->cnt(); i++) { f->on = 1; f += 44; } }
    s->pp[s->h6] = *e; s->c[s->h6++] = c; }
}
