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
struct Rh { Pc* p; Rh() { p = 0; } Rh(int) {} Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);

static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }

struct EE { R12 a; Rh b; };
struct Sv { u32 t, v; };
extern "C" Rh fn_001f3ec0(void*, const char*);
struct RS { u16 h0, h2, h4, h6; char p[60]; Rh k68; char p1[9212-72]; EE x; Rh hh[1]; };
struct GG; struct Wn { u32 k0; char p[224]; EE k228; }; struct Vq { u32 k0; void* k4; }; struct Vn { Vq* q; char p[28]; u16 h32; };
struct K { char p[16]; u32 k16, k20; }; struct Fh { u32 k0; }; struct F20 { char p[20]; u32 k20; };
extern "C" { u8 fn_001bb138(Wn*, u32, const EE&, void*, R20, int, int); int fn_00171be4(void*); u32 fn_000769b4(const char*, const char*, int, int, int, int); extern const char g_011aff30[]; const char* fn_00bc34b0(const char*, const char*);
 u8 fn_001e0c4c(GG*, void*, const char*); u8 fn_00be83ec(Rh*); K* fn_00038cfc(void*, const char*); F20* fn_00038268(void*) throw(); void fn_001df8e8(GG*, int, const char*, void*, u32); }
struct GG { u32 k0; char p0[28]; Wn* k32; void* k36; Vn* k40; int k44; Fh* k48; char p2[8]; RS* k60; }; extern "C" GG* g_014dc254;
extern "C" { const char* fn_00041bd0(void*); EE stub_001e9378(Fh*, const char*, const char*, const char*, const char*, char*) __attribute__((noinline)); void stub_001e80f8(const char*, EE, u8, int) __attribute__((noinline)); u8 fn_00be8428(void*) throw(); void* fn_00bc2f30(void*, int, u32); }
EE stub_001e9378(Fh* p0, const char* p1, const char* p2, const char* p3, const char* p4, char* p5) { EE e; __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(&e)); fn_00041bd0(0); return e; }
void stub_001e80f8(const char* p0, EE p1, u8 p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(&p1), "r"(p2), "r"(p3)); fn_00041bd0(0); }

static inline void p80(const char* b, EE e, u32 i, int m) { stub_001e80f8(b, e, i, m); }
static inline void qh(GG* g, Rh h) { if (fn_00be83ec(&h)) { RS* r = g->k60; r->hh[r->h4] = h; r->h4++; } else g->k0 = 9;   }
static inline void pc(GG* g, EE& e, const char* s) { Wn* w = g_014dc254->k32; if (w) { EE x = w->k228; x.a = e.a; x.b = e.b; if (!fn_001bb138(w, fn_000769b4(g_011aff30, s, 0, -1, 0, 0), x, 0, R20(), 1, 0)) { g->k0 = 3; Vn* v = g->k40; if (v && v->q && !(v->h32 & 0x80)) fn_00171be4(v->q->k4); } }
  }
static inline void pb(GG* g, const char* s, const char* s0, const char* s1, const char* s2) { char b[64]; fn_00bc2f30(b, 0, 64);
  EE e = stub_001e9378(g_014dc254->k48, s, s0, s1, s2, b); stub_001e80f8(b, e, 0, 0); if (!e.a.ok() || fn_00be8428(&e.b)) g->k0 = 3;
  pc(g, e, s); }
extern "C" int fn_001ebca0(Sv* a, int n) { if (n != 1 && n != 4) return 1;
  const char* s = fn_00041bd0(a); GG* g = g_014dc254;
  if (fn_00bc34b0(s, ".hpk")) { Vn* v = g->k40; Wn* w = g->k32; g->k40 = 0; g->k32 = 0; if (!fn_001e0c4c(g, 0, s)) { Fh* d = g->k48; K* k = fn_00038cfc((void*)d->k0, s); if (k) { u32 o = d->k0; fn_001df8e8(g, 17, s, (void*)(o + fn_00038268((void*)o)->k20 + k->k16), k->k20); } g_014dc254 = g; }
  g->k40 = v; g->k32 = w; qh(g, fn_001f3ec0(g->k36, s)); return 0; }
  a++; const char* s0 = fn_00041bd0(a++); const char* s1 = fn_00041bd0(a++); const char* s2 = fn_00041bd0(a++); pb(g, s, s0, s1, s2); return 0; }
