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
struct ROV { OV* p; ROV() : p(0) {} void rel(int h) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } p = o.p; if (p) p->n.add(); } return *this; } };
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
extern "C" __attribute__((noinline)) void stub_001adf24(void* a0, Rh* a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" __attribute__((noinline)) void stub_001b3aa0(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" __attribute__((noinline)) void stub_001b6490(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
struct PP { R12 a; Rh b; }; struct V12 { u32 a; void* p; u32 n; void rel(int h) { if (p) fn_0002b8ec(mem_pool(h), p, 0); p = 0; n = 0; } };
extern "C" { void fn_00bebcbc(void*); void fn_00bebc14(void*, mem_pool, void*); u8 fn_00be838c(void*); void fn_001c3a4c(void*); void fn_00bebd08(void*); }
struct S { s64 gh() const { return heap; }  char p[8]; void** k8; char p1[52]; void* k64; Rh b[2]; Rh c[19]; Rh d[19]; PP pp; R20 r; char p2[4]; void* k244; char x248[4]; void* k252; char p3[52]; V12 v[2]; char p4[704-332]; enum HH { h0 = -64, h1 = 63 }; s64 z:11; HH heap:7; u64 z2:46; char p5[944-712]; u32 k944; void rl(u64 i) { v[i].rel(heap); } HH gg() const { return heap; } };
static inline void rv(int h, V12& v) { v.rel(h); }
static inline void rw(S* s, int i) { s->v[i].rel(s->heap); }

extern "C" void fn_001b64dc(S* s) { { PP t; stub_001adf24(s, &s->b[0]); stub_001adf24(s, &s->b[1]); s->pp = t; s->r.free(); { Rh* c = s->c; Rh* d = s->d; for (int i = 0; i != 19; i++, c++, d++) { stub_001adf24(s, c); stub_001adf24(s, d); } } }
if (s->k64) { fn_0002b8ec(mem_pool(s->heap), s->k64, 0); s->k64 = 0; }
for (u32 i = 0; i < 2; i++) if (s->v[i].p) s->v[i].rel(s->heap);
fn_00bebcbc(s->x248); if (s->k244) { fn_00bebc14(s->k244, mem_pool(s->heap), s->k244); s->k244 = 0; } if (s->k252) { fn_0002b8ec(mem_pool(s->heap), s->k252, 100); s->k252 = 0; }
{ void*** q = &s->k8; if (fn_00be838c(q)) { fn_001c3a4c(**q); fn_00bebd08(q); } } stub_001b3aa0(s); s->k944 = 0; stub_001b6490(s); }
